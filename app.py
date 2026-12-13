import os
import sqlite3
import time
import json
import hmac
import hashlib
import threading
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
import psycopg2
from psycopg2 import pool
from flask import Flask, render_template, request, jsonify

app = Flask(__name__, template_folder='templates')
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'gym_secret_key_2026')

DATABASE_URL = os.environ.get('DATABASE_URL')
BOT_TOKEN = os.environ.get('BOT_TOKEN', '').strip()
RENDER_URL = os.environ.get('RENDER_EXTERNAL_URL', '').strip()
INITIAL_ADMIN_IDS = [
    x.strip() for x in os.environ.get('ADMIN_TG_IDS', '').split(',') if x.strip()
]

GYM_ADDRESS = os.environ.get('GYM_ADDRESS', 'г. Харьков, пр-т Героев Харькова, 120 (2 этаж)')
GYM_SCHEDULE = os.environ.get('GYM_SCHEDULE', 'Пн–Пт: 07:00 – 22:00\nСб–Вс: 09:00 – 20:00')
TOTAL_LOCKERS = int(os.environ.get('TOTAL_LOCKERS', '18'))
LOCKER_HISTORY_LIMIT = 5

PLANS = {
    '10_visits': {
        'id': '10_visits',
        'name': '10 посещений / мес (Основной зал)',
        'visits': 10,
        'days': 30,
        'base_price': 750,
        'can_add_treadmill': True,
        'treadmill_addon': 100
    },
    '15_visits': {
        'id': '15_visits',
        'name': '15 посещений / мес (Основной зал)',
        'visits': 15,
        'days': 30,
        'base_price': 900,
        'can_add_treadmill': True,
        'treadmill_addon': 100
    },
    'unlimited': {
        'id': 'unlimited',
        'name': 'Безлимит / мес (Основной зал)',
        'visits': -1,
        'days': 30,
        'base_price': 1000,
        'can_add_treadmill': True,
        'treadmill_addon': 100
    },
    'treadmill_only': {
        'id': 'treadmill_only',
        'name': 'Беговая дорожка (за 1 мес)',
        'visits': -1,
        'days': 30,
        'base_price': 300,
        'can_add_treadmill': False,
        'treadmill_addon': 0
    }
}

# ================= БАЗА ДАННЫХ =================

_pg_pool = None


class PooledConnWrapper:
    def __init__(self, conn, pg_pool):
        self._conn = conn
        self._pool = pg_pool
        self._closed = False

    def cursor(self):
        return self._conn.cursor()

    def commit(self):
        return self._conn.commit()

    def rollback(self):
        return self._conn.rollback()

    def close(self):
        if not self._closed:
            self._closed = True
            try:
                if not self._conn.closed:
                    self._conn.rollback()
                    self._pool.putconn(self._conn)
                else:
                    self._pool.putconn(self._conn, close=True)
            except Exception:
                pass


def _clean_pg_url(raw_url):
    url = raw_url.replace("postgres://", "postgresql://", 1)
    parsed = urllib.parse.urlparse(url)
    qs = urllib.parse.parse_qs(parsed.query)
    qs.pop('channel_binding', None)
    if 'sslmode' not in qs:
        qs['sslmode'] = ['require']
    new_query = urllib.parse.urlencode(qs, doseq=True)
    return urllib.parse.urlunparse(parsed._replace(query=new_query))


def _init_pg_pool():
    global _pg_pool
    if _pg_pool is None and DATABASE_URL:
        clean_url = _clean_pg_url(DATABASE_URL)
        _pg_pool = pool.ThreadedConnectionPool(1, 10, dsn=clean_url, connect_timeout=10)
    return _pg_pool


def get_db():
    if DATABASE_URL:
        pg_pool = _init_pg_pool()
        conn = pg_pool.getconn()
        try:
            with conn.cursor() as c:
                c.execute("SELECT 1")
            conn.commit()
        except Exception:
            try:
                pg_pool.putconn(conn, close=True)
            except Exception:
                pass
            conn = pg_pool.getconn()
        return PooledConnWrapper(conn, pg_pool), 'postgres'
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        db_path = os.path.join(base_dir, "gym_database.db")
        conn = sqlite3.connect(db_path, timeout=10)
        return conn, 'sqlite'


def init_db():
    conn, db_type = get_db()
    cur = conn.cursor()
    if db_type == 'postgres':
        cur.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                tg_id VARCHAR(64) PRIMARY KEY,
                full_name VARCHAR(255) DEFAULT '',
                username VARCHAR(255) DEFAULT '',
                phone VARCHAR(64) DEFAULT '',
                role VARCHAR(32) DEFAULT 'client',
                gender VARCHAR(16) DEFAULT 'male',
                is_student INT DEFAULT 0,
                plan_id VARCHAR(64) DEFAULT '',
                plan_name VARCHAR(255) DEFAULT '',
                has_treadmill INT DEFAULT 0,
                visits_left INT DEFAULT 0,
                expires_at BIGINT DEFAULT 0,
                notified_low INT DEFAULT 0,
                created_at BIGINT DEFAULT 0
            );
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id SERIAL PRIMARY KEY,
                tg_id VARCHAR(64) NOT NULL,
                client_name VARCHAR(255) DEFAULT '',
                room VARCHAR(16) DEFAULT 'male',
                locker_num INT NOT NULL,
                check_in BIGINT NOT NULL,
                check_out BIGINT DEFAULT 0,
                status VARCHAR(32) DEFAULT 'active'
            );
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS gym_stats (
                id INT PRIMARY KEY,
                total_visits INT DEFAULT 0
            );
        """)
        cur.execute("INSERT INTO gym_stats (id, total_visits) VALUES (1, 0) ON CONFLICT (id) DO NOTHING;")
        cur.execute("ALTER TABLE clients ADD COLUMN IF NOT EXISTS gender VARCHAR(16) DEFAULT 'male';")
        cur.execute("ALTER TABLE visits ADD COLUMN IF NOT EXISTS room VARCHAR(16) DEFAULT 'male';")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_visits_status_room ON visits (status, room, locker_num);")
    else:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                tg_id TEXT PRIMARY KEY,
                full_name TEXT DEFAULT '',
                username TEXT DEFAULT '',
                phone TEXT DEFAULT '',
                role TEXT DEFAULT 'client',
                gender TEXT DEFAULT 'male',
                is_student INTEGER DEFAULT 0,
                plan_id TEXT DEFAULT '',
                plan_name TEXT DEFAULT '',
                has_treadmill INTEGER DEFAULT 0,
                visits_left INTEGER DEFAULT 0,
                expires_at INTEGER DEFAULT 0,
                notified_low INTEGER DEFAULT 0,
                created_at INTEGER DEFAULT 0
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tg_id TEXT NOT NULL,
                client_name TEXT DEFAULT '',
                room TEXT DEFAULT 'male',
                locker_num INTEGER NOT NULL,
                check_in INTEGER NOT NULL,
                check_out INTEGER DEFAULT 0,
                status TEXT DEFAULT 'active'
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS gym_stats (
                id INTEGER PRIMARY KEY,
                total_visits INTEGER DEFAULT 0
            )
        """)
        cur.execute("INSERT OR IGNORE INTO gym_stats (id, total_visits) VALUES (1, 0)")
        try:
            cur.execute("ALTER TABLE clients ADD COLUMN gender TEXT DEFAULT 'male'")
        except Exception:
            pass
        try:
            cur.execute("ALTER TABLE visits ADD COLUMN room TEXT DEFAULT 'male'")
        except Exception:
            pass
        cur.execute("CREATE INDEX IF NOT EXISTS idx_visits_status_room ON visits (status, room, locker_num)")
    conn.commit()
    conn.close()


init_db()


def _trim_locker_history(cur, db_type, room, locker_num, keep_n=LOCKER_HISTORY_LIMIT):
    if db_type == 'postgres':
        cur.execute("""
            DELETE FROM visits
            WHERE room = %s AND locker_num = %s
              AND id NOT IN (
                  SELECT id FROM visits
                  WHERE room = %s AND locker_num = %s
                  ORDER BY id DESC LIMIT %s
              )
        """, (room, locker_num, room, locker_num, keep_n))
    else:
        cur.execute("""
            DELETE FROM visits
            WHERE room = ? AND locker_num = ?
              AND id NOT IN (
                  SELECT id FROM visits
                  WHERE room = ? AND locker_num = ?
                  ORDER BY id DESC LIMIT ?
              )
        """, (room, locker_num, room, locker_num, keep_n))


def _increment_total_visits(cur, db_type):
    if db_type == 'postgres':
        cur.execute(
            "INSERT INTO gym_stats (id, total_visits) VALUES (1, 1) "
            "ON CONFLICT (id) DO UPDATE SET total_visits = gym_stats.total_visits + 1"
        )
    else:
        cur.execute("INSERT OR IGNORE INTO gym_stats (id, total_visits) VALUES (1, 0)")
        cur.execute("UPDATE gym_stats SET total_visits = total_visits + 1 WHERE id = 1")


# ================= TELEGRAM API =================

def tg_api_call(method, payload):
    if not BOT_TOKEN:
        return None
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/{method}"
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except Exception as e:
        print(f"TG API {method} error:", e)
        return None


def send_tg_message(chat_id, text, reply_markup=None):
    def _worker():
        payload = {
            'chat_id': chat_id,
            'text': text,
            'parse_mode': 'HTML'
        }
        if reply_markup:
            payload['reply_markup'] = reply_markup
        tg_api_call('sendMessage', payload)
    threading.Thread(target=_worker, daemon=True).start()


# ================= KEEP-ALIVE + АВТО-УВЕДОМЛЕНИЯ =================

def _background_maintenance():
    tick = 0
    while True:
        time.sleep(30)
        tick += 1
        try:
            conn, db_type = get_db()
            cur = conn.cursor()
            cur.execute("SELECT 1")

            if tick % 10 == 0:
                now = int(time.time())
                three_days = now + (3 * 86400)
                if db_type == 'postgres':
                    cur.execute("""
                        SELECT tg_id, plan_name, expires_at FROM clients
                        WHERE expires_at > %s AND expires_at <= %s AND notified_low = 0
                    """, (now, three_days))
                else:
                    cur.execute("""
                        SELECT tg_id, plan_name, expires_at FROM clients
                        WHERE expires_at > ? AND expires_at <= ? AND notified_low = 0
                    """, (now, three_days))
                expiring = cur.fetchall()
                for row in expiring:
                    uid, pname, exp_ts = row[0], row[1], row[2]
                    dt_str = datetime.fromtimestamp(exp_ts).strftime('%d.%m.%Y')
                    send_tg_message(
                        uid,
                        f"⏳ <b>Напоминание от спортзала!</b>\n"
                        f"Ваш абонемент <b>«{pname}»</b> заканчивается <b>{dt_str}</b>.\n"
                        f"Продлить его можно на ресепшене!"
                    )
                    if db_type == 'postgres':
                        cur.execute("UPDATE clients SET notified_low = 1 WHERE tg_id = %s", (uid,))
                    else:
                        cur.execute("UPDATE clients SET notified_low = 1 WHERE tg_id = ?", (uid,))
            conn.commit()
            conn.close()
        except Exception as e:
            print("Maintenance loop error:", e)


_bg_started = False


def _start_bg_once():
    global _bg_started
    if not _bg_started:
        _bg_started = True
        threading.Thread(target=_background_maintenance, daemon=True).start()


_start_bg_once()


# ================= ПРОВЕРКА ПОДПИСИ И QR =================

def verify_telegram_init_data(init_data_raw):
    if not init_data_raw or not BOT_TOKEN:
        return None
    try:
        parsed = dict(urllib.parse.parse_qsl(init_data_raw, keep_blank_values=True))
        received_hash = parsed.pop('hash', None)
        if not received_hash:
            return None
        data_check_string = '\n'.join(f"{k}={v}" for k, v in sorted(parsed.items()))
        secret_key = hmac.new(b"WebAppData", BOT_TOKEN.encode('utf-8'), hashlib.sha256).digest()
        calculated_hash = hmac.new(secret_key, data_check_string.encode('utf-8'), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(calculated_hash, received_hash):
            return None
        user_json = parsed.get('user')
        return json.loads(user_json) if user_json else None
    except Exception:
        return None


def make_qr_token(tg_id):
    ts_bucket = int(time.time() // 60)
    raw = f"{tg_id}:{ts_bucket}".encode('utf-8')
    sig = hmac.new(app.config['SECRET_KEY'].encode('utf-8'), raw, hashlib.sha256).hexdigest()[:12]
    return f"GYM:{tg_id}:{ts_bucket}:{sig}"


def verify_qr_token(qr_text):
    raw_input = qr_text.strip()
    if not raw_input:
        return None, "Введите код, ID или @username клиента"

    if raw_input.isdigit():
        return raw_input, None

    if not raw_input.startswith('GYM:'):
        clean_search = raw_input.lstrip('@').lower()
        conn, db_type = get_db()
        cur = conn.cursor()
        if db_type == 'postgres':
            cur.execute(
                "SELECT tg_id FROM clients WHERE LOWER(username) = %s OR LOWER(full_name) LIKE %s LIMIT 1",
                (clean_search, f"%{clean_search}%")
            )
        else:
            cur.execute(
                "SELECT tg_id FROM clients WHERE LOWER(username) = ? OR LOWER(full_name) LIKE ? LIMIT 1",
                (clean_search, f"%{clean_search}%")
            )
        row = cur.fetchone()
        conn.close()
        if row:
            return row[0], None
        return None, "Клиент с таким ID или именем не найден в базе"

    try:
        parts = raw_input.split(':')
        if len(parts) != 4:
            return None, "Неверный формат QR-кода"
        tg_id, ts_str, sig = parts[1], parts[2], parts[3]
        ts_bucket = int(ts_str)
        now_bucket = int(time.time() // 60)
        if abs(now_bucket - ts_bucket) > 3:
            return None, "QR-код устарел. Попросите клиента обновить экран."
        raw = f"{tg_id}:{ts_bucket}".encode('utf-8')
        expected = hmac.new(app.config['SECRET_KEY'].encode('utf-8'), raw, hashlib.sha256).hexdigest()[:12]
        if not hmac.compare_digest(sig, expected):
            return None, "Поддельный QR-код!"
        return tg_id, None
    except Exception:
        return None, "Ошибка чтения QR-кода"


def calculate_price(plan_id, months=1, add_treadmill=False, is_student=False):
    plan = PLANS.get(plan_id)
    if not plan:
        return 0
    m = max(1, min(12, int(months or 1)))
    monthly = plan['base_price'] + (plan['treadmill_addon'] if (add_treadmill and plan['can_add_treadmill']) else 0)
    total = monthly * m
    if is_student:
        total = int(round(total * 0.90))
    return total


def room_label(room):
    return "👩 Женская раздевалка" if room == 'female' else "👨 Мужская раздевалка"


def _format_months_word(m):
    if m == 1:
        return "1 месяц"
    if 2 <= m <= 4:
        return f"{m} месяца"
    return f"{m} месяцев"


# ================= ВЕБХУК БОТА =================

@app.route('/webhook', methods=['POST'])
def telegram_webhook():
    update = request.get_json(silent=True) or {}
    msg = update.get('message')
    if not msg:
        return jsonify({'ok': True})

    chat_id = msg['chat']['id']
    user = msg.get('from', {})
    tg_id = str(user.get('id', ''))
    full_name = f"{user.get('first_name', '')} {user.get('last_name', '')}".strip()
    username = user.get('username', '')
    text = (msg.get('text') or '').strip()

    conn, db_type = get_db()
    cur = conn.cursor()
    role = 'admin' if tg_id in INITIAL_ADMIN_IDS else 'client'
    now = int(time.time())
    if db_type == 'postgres':
        cur.execute("""
            INSERT INTO clients (tg_id, full_name, username, role, gender, created_at)
            VALUES (%s, %s, %s, %s, 'male', %s)
            ON CONFLICT (tg_id) DO UPDATE SET full_name = EXCLUDED.full_name, username = EXCLUDED.username
        """, (tg_id, full_name, username, role, now))
    else:
        cur.execute("SELECT tg_id FROM clients WHERE tg_id = ?", (tg_id,))
        if not cur.fetchone():
            cur.execute("""
                INSERT INTO clients (tg_id, full_name, username, role, gender, created_at)
                VALUES (?, ?, ?, ?, 'male', ?)
            """, (tg_id, full_name, username, role, now))
    conn.commit()
    conn.close()

    webapp_url = RENDER_URL or request.url_root.rstrip('/')
    kb = {
        'inline_keyboard': [[
            {'text': '🏋️ Открыть пропуск и абонементы', 'web_app': {'url': webapp_url}}
        ]]
    }

    if text.startswith('/start'):
        send_tg_message(
            chat_id,
            f"👋 Привет, <b>{full_name or 'спортсмен'}</b>!\n\n"
            f"Это бот нашего тренажёрного зала. Нажмите кнопку ниже, чтобы:\n"
            f"• Показать <b>QR-код</b> на ресепшене и получить ключ от кабинки\n"
            f"• Проверить остаток посещений и срок абонемента\n"
            f"• Посмотреть тарифы, адрес и график работы",
            reply_markup=kb
        )
    else:
        send_tg_message(chat_id, "Нажмите кнопку ниже, чтобы открыть приложение зала 👇", reply_markup=kb)

    return jsonify({'ok': True})


# ================= API ДЛЯ MINI APP =================

def _get_or_create_client(tg_user):
    tg_id = str(tg_user.get('id'))
    full_name = f"{tg_user.get('first_name', '')} {tg_user.get('last_name', '')}".strip()
    username = tg_user.get('username', '')
    conn, db_type = get_db()
    cur = conn.cursor()
    if db_type == 'postgres':
        cur.execute(
            "SELECT tg_id, full_name, username, phone, role, gender, is_student, plan_id, plan_name, has_treadmill, visits_left, expires_at "
            "FROM clients WHERE tg_id = %s",
            (tg_id,)
        )
    else:
        cur.execute(
            "SELECT tg_id, full_name, username, phone, role, gender, is_student, plan_id, plan_name, has_treadmill, visits_left, expires_at "
            "FROM clients WHERE tg_id = ?",
            (tg_id,)
        )
    row = cur.fetchone()

    if not row:
        role = 'admin' if tg_id in INITIAL_ADMIN_IDS else 'client'
        now = int(time.time())
        if db_type == 'postgres':
            cur.execute("""
                INSERT INTO clients (tg_id, full_name, username, role, gender, created_at)
                VALUES (%s, %s, %s, %s, 'male', %s)
            """, (tg_id, full_name, username, role, now))
        else:
            cur.execute("""
                INSERT INTO clients (tg_id, full_name, username, role, gender, created_at)
                VALUES (?, ?, ?, ?, 'male', ?)
            """, (tg_id, full_name, username, role, now))
        conn.commit()
        client_data = {
            'tg_id': tg_id, 'full_name': full_name, 'username': username,
            'phone': '', 'role': role, 'gender': 'male', 'is_student': 0,
            'plan_id': '', 'plan_name': '', 'has_treadmill': 0,
            'visits_left': 0, 'expires_at': 0
        }
    else:
        role = 'admin' if (row[4] == 'admin' or tg_id in INITIAL_ADMIN_IDS) else 'client'
        client_data = {
            'tg_id': row[0], 'full_name': row[1] or full_name, 'username': row[2] or username,
            'phone': row[3] or '', 'role': role, 'gender': row[5] or 'male', 'is_student': row[6] or 0,
            'plan_id': row[7] or '', 'plan_name': row[8] or '', 'has_treadmill': row[9] or 0,
            'visits_left': row[10] or 0, 'expires_at': row[11] or 0
        }

    if db_type == 'postgres':
        cur.execute(
            "SELECT id, room, locker_num, check_in FROM visits WHERE tg_id = %s AND status = 'active' ORDER BY id DESC LIMIT 1",
            (tg_id,)
        )
    else:
        cur.execute(
            "SELECT id, room, locker_num, check_in FROM visits WHERE tg_id = ? AND status = 'active' ORDER BY id DESC LIMIT 1",
            (tg_id,)
        )
    v_row = cur.fetchone()
    conn.close()

    client_data['active_visit'] = {
        'visit_id': v_row[0],
        'room': v_row[1] or 'male',
        'locker_num': v_row[2],
        'check_in': v_row[3]
    } if v_row else None

    return client_data


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/init', methods=['POST'])
def api_init():
    data = request.get_json(silent=True) or {}
    init_data = data.get('initData', '')
    tg_user = verify_telegram_init_data(init_data)

    if not tg_user and not BOT_TOKEN:
        tg_user = {'id': data.get('dev_id', '1001'), 'first_name': 'Тест', 'last_name': 'Клиент', 'username': 'test_user'}

    if not tg_user:
        return jsonify({'status': 'error', 'message': 'Откройте приложение через Telegram-бота!'}), 403

    client = _get_or_create_client(tg_user)
    qr_token = make_qr_token(client['tg_id'])

    return jsonify({
        'status': 'ok',
        'client': client,
        'qr_token': qr_token,
        'plans': list(PLANS.values()),
        'gym_info': {
            'address': GYM_ADDRESS,
            'schedule': GYM_SCHEDULE,
            'total_lockers': TOTAL_LOCKERS
        }
    })


@app.route('/api/refresh_qr', methods=['POST'])
def api_refresh_qr():
    data = request.get_json(silent=True) or {}
    tg_user = verify_telegram_init_data(data.get('initData', ''))
    if not tg_user and not BOT_TOKEN:
        tg_user = {'id': data.get('dev_id', '1001')}
    if not tg_user:
        return jsonify({'status': 'error'}), 403
    return jsonify({'status': 'ok', 'qr_token': make_qr_token(str(tg_user['id']))})


# --- АДМИН-МЕТОДЫ ---

def _check_admin(data):
    tg_user = verify_telegram_init_data(data.get('initData', ''))
    if not tg_user and not BOT_TOKEN:
        tg_user = {'id': data.get('dev_id', '1001')}
    if not tg_user:
        return None
    client = _get_or_create_client(tg_user)
    return client if client['role'] == 'admin' else None


@app.route('/api/admin/scan', methods=['POST'])
def api_admin_scan():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error', 'message': 'Нет прав администратора'}), 403

    qr_text = data.get('qr_text', '')
    target_tg_id, err = verify_qr_token(qr_text)
    if err:
        return jsonify({'status': 'error', 'message': err}), 400

    target_client = _get_or_create_client({'id': target_tg_id})
    now = int(time.time())
    is_expired = (target_client['expires_at'] > 0 and target_client['expires_at'] < now)
    has_visits = (target_client['visits_left'] == -1 or target_client['visits_left'] > 0)
    is_valid = bool(target_client['plan_id']) and not is_expired and has_visits

    return jsonify({
        'status': 'ok',
        'target': target_client,
        'is_valid': is_valid,
        'is_expired': is_expired
    })


@app.route('/api/admin/set_gender', methods=['POST'])
def api_admin_set_gender():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error', 'message': 'Нет прав администратора'}), 403

    target_id = str(data.get('target_tg_id', '')).strip()
    gender = data.get('gender', 'male')
    if gender not in ('male', 'female') or not target_id:
        return jsonify({'status': 'error', 'message': 'Некорректные данные'}), 400

    conn, db_type = get_db()
    cur = conn.cursor()
    if db_type == 'postgres':
        cur.execute("UPDATE clients SET gender = %s WHERE tg_id = %s", (gender, target_id))
    else:
        cur.execute("UPDATE clients SET gender = ? WHERE tg_id = ?", (gender, target_id))
    conn.commit()
    conn.close()

    return jsonify({'status': 'ok', 'message': f'Назначена: {room_label(gender)}', 'gender': gender})


@app.route('/api/admin/checkin', methods=['POST'])
def api_admin_checkin():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error', 'message': 'Нет прав администратора'}), 403

    target_id = str(data.get('target_tg_id', '')).strip()
    room = data.get('room', 'male')
    if room not in ('male', 'female'):
        room = 'male'
    locker_num = int(data.get('locker_num', 0) or 0)
    if not target_id or locker_num <= 0 or locker_num > TOTAL_LOCKERS:
        return jsonify({'status': 'error', 'message': f'Укажите номер кабинки от 1 до {TOTAL_LOCKERS}'}), 400

    conn, db_type = get_db()
    cur = conn.cursor()
    now = int(time.time())

    if db_type == 'postgres':
        cur.execute("SELECT client_name FROM visits WHERE room = %s AND locker_num = %s AND status = 'active'", (room, locker_num))
    else:
        cur.execute("SELECT client_name FROM visits WHERE room = ? AND locker_num = ? AND status = 'active'", (room, locker_num))
    busy = cur.fetchone()
    if busy:
        conn.close()
        return jsonify({'status': 'error', 'message': f'{room_label(room)}: кабинка №{locker_num} уже занята ({busy[0]})!'}), 400

    if db_type == 'postgres':
        cur.execute("SELECT full_name, plan_name, visits_left, expires_at FROM clients WHERE tg_id = %s", (target_id,))
    else:
        cur.execute("SELECT full_name, plan_name, visits_left, expires_at FROM clients WHERE tg_id = ?", (target_id,))
    c_row = cur.fetchone()
    if not c_row:
        conn.close()
        return jsonify({'status': 'error', 'message': 'Клиент не найден'}), 404

    cname, pname, v_left, exp_at = c_row[0], c_row[1], c_row[2], c_row[3]
    if not pname or (exp_at > 0 and exp_at < now) or (v_left != -1 and v_left <= 0):
        conn.close()
        return jsonify({'status': 'error', 'message': 'У клиента нет активного абонемента!'}), 400

    new_visits = v_left if v_left == -1 else (v_left - 1)
    notified_flag = 1 if new_visits == 1 else 0

    if db_type == 'postgres':
        cur.execute(
            "UPDATE clients SET visits_left = %s, gender = %s, notified_low = GREATEST(notified_low, %s) WHERE tg_id = %s",
            (new_visits, room, notified_flag, target_id)
        )
        cur.execute(
            "INSERT INTO visits (tg_id, client_name, room, locker_num, check_in, status) VALUES (%s, %s, %s, %s, %s, 'active')",
            (target_id, cname or f"ID {target_id}", room, locker_num, now)
        )
    else:
        cur.execute(
            "UPDATE clients SET visits_left = ?, gender = ?, notified_low = MAX(notified_low, ?) WHERE tg_id = ?",
            (new_visits, room, notified_flag, target_id)
        )
        cur.execute(
            "INSERT INTO visits (tg_id, client_name, room, locker_num, check_in, status) VALUES (?, ?, ?, ?, ?, 'active')",
            (target_id, cname or f"ID {target_id}", room, locker_num, now)
        )

    _increment_total_visits(cur, db_type)
    _trim_locker_history(cur, db_type, room, locker_num, LOCKER_HISTORY_LIMIT)

    conn.commit()
    conn.close()

    r_text = room_label(room)
    rem_text = "Безлимит" if new_visits == -1 else f"{new_visits} пос."
    extra_warn = "\n⚠️ <b>Осталось последнее посещение!</b>" if new_visits == 1 else ""
    send_tg_message(
        target_id,
        f"✅ <b>Добро пожаловать в зал!</b>\n"
        f"🚪 <b>{r_text}</b>\n"
        f"🔑 Ваша кабинка: <b>№{locker_num}</b>\n"
        f"🎫 Остаток по абонементу: <b>{rem_text}</b>{extra_warn}"
    )

    return jsonify({'status': 'ok', 'message': f'{r_text}: выдан ключ №{locker_num}'})


@app.route('/api/admin/checkout', methods=['POST'])
def api_admin_checkout():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error', 'message': 'Нет прав администратора'}), 403

    room = data.get('room', 'male')
    if room not in ('male', 'female'):
        room = 'male'
    locker_num = int(data.get('locker_num', 0) or 0)
    if locker_num <= 0:
        return jsonify({'status': 'error', 'message': 'Введите корректный номер кабинки'}), 400

    conn, db_type = get_db()
    cur = conn.cursor()
    now = int(time.time())

    if db_type == 'postgres':
        cur.execute(
            "SELECT id, tg_id, client_name, check_in FROM visits WHERE room = %s AND locker_num = %s AND status = 'active' ORDER BY id DESC LIMIT 1",
            (room, locker_num)
        )
    else:
        cur.execute(
            "SELECT id, tg_id, client_name, check_in FROM visits WHERE room = ? AND locker_num = ? AND status = 'active' ORDER BY id DESC LIMIT 1",
            (room, locker_num)
        )
    v_row = cur.fetchone()
    if not v_row:
        conn.close()
        return jsonify({'status': 'error', 'message': f'{room_label(room)}: кабинка №{locker_num} уже свободна'}), 404

    visit_id, client_tg_id, client_name, check_in_ts = v_row[0], v_row[1], v_row[2], v_row[3]
    duration_min = max(1, int((now - check_in_ts) // 60))

    if db_type == 'postgres':
        cur.execute("UPDATE visits SET status = 'closed', check_out = %s WHERE id = %s", (now, visit_id))
    else:
        cur.execute("UPDATE visits SET status = 'closed', check_out = ? WHERE id = ?", (now, visit_id))
    conn.commit()
    conn.close()

    r_text = room_label(room)
    send_tg_message(
        client_tg_id,
        f"👋 <b>Спасибо за тренировку!</b>\n"
        f"Ключ от кабинки <b>№{locker_num}</b> ({r_text}) сдан.\n"
        f"⏱ Время в зале: <b>{duration_min} мин.</b> Ждём вас снова!"
    )

    return jsonify({'status': 'ok', 'message': f'{r_text}: кабинка №{locker_num} освобождена ({client_name})'})


@app.route('/api/admin/locker_history', methods=['POST'])
def api_admin_locker_history():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error'}), 403

    room = data.get('room', 'male')
    if room not in ('male', 'female'):
        room = 'male'
    locker_num = int(data.get('locker_num', 0) or 0)

    conn, db_type = get_db()
    cur = conn.cursor()
    if db_type == 'postgres':
        cur.execute("""
            SELECT id, tg_id, client_name, check_in, check_out, status
            FROM visits WHERE room = %s AND locker_num = %s
            ORDER BY id DESC LIMIT %s
        """, (room, locker_num, LOCKER_HISTORY_LIMIT))
    else:
        cur.execute("""
            SELECT id, tg_id, client_name, check_in, check_out, status
            FROM visits WHERE room = ? AND locker_num = ?
            ORDER BY id DESC LIMIT ?
        """, (room, locker_num, LOCKER_HISTORY_LIMIT))
    rows = cur.fetchall()
    conn.close()

    history = [
        {
            'id': r[0],
            'tg_id': r[1],
            'client_name': r[2],
            'check_in': r[3],
            'check_out': r[4],
            'status': r[5]
        }
        for r in rows
    ]
    return jsonify({'status': 'ok', 'room': room, 'locker_num': locker_num, 'history': history})


@app.route('/api/admin/assign_plan', methods=['POST'])
def api_admin_assign_plan():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error', 'message': 'Нет прав администратора'}), 403

    target_id = str(data.get('target_tg_id', '')).strip()
    plan_id = data.get('plan_id', '')
    months = max(1, min(12, int(data.get('months', 1) or 1)))
    add_treadmill = bool(data.get('add_treadmill', False))
    is_student = bool(data.get('is_student', False))

    plan = PLANS.get(plan_id)
    if not target_id or not plan:
        return jsonify({'status': 'error', 'message': 'Некорректные данные тарифа'}), 400

    calc_price = calculate_price(plan_id, months, add_treadmill, is_student)
    raw_paid = data.get('paid_amount', None)
    if raw_paid is not None and str(raw_paid).strip() != '':
        try:
            final_price = max(0, int(round(float(raw_paid))))
        except Exception:
            final_price = calc_price
    else:
        final_price = calc_price

    has_tm = 1 if (add_treadmill and plan['can_add_treadmill']) or plan_id == 'treadmill_only' else 0
    months_str = _format_months_word(months)

    base_short = plan['name'].replace(' / мес', '').replace(' (за 1 мес)', '')
    full_plan_name = f"{base_short} ({months_str})"
    if add_treadmill and plan['can_add_treadmill']:
        full_plan_name += ' + Дорожка'
    if is_student:
        full_plan_name += ' (-10%)'

    total_days = plan['days'] * months
    expires_at = int((datetime.now() + timedelta(days=total_days)).timestamp())

    raw_visits = data.get('visits_override', None)
    if raw_visits is not None and str(raw_visits).strip() != '':
        try:
            visits_left = int(raw_visits)
            if visits_left < -1:
                visits_left = -1
        except Exception:
            visits_left = -1 if plan['visits'] == -1 else (plan['visits'] * months)
    else:
        visits_left = -1 if plan['visits'] == -1 else (plan['visits'] * months)

    conn, db_type = get_db()
    cur = conn.cursor()
    if db_type == 'postgres':
        cur.execute("""
            UPDATE clients
            SET plan_id = %s, plan_name = %s, has_treadmill = %s,
                is_student = %s, visits_left = %s, expires_at = %s, notified_low = 0
            WHERE tg_id = %s
        """, (plan_id, full_plan_name, has_tm, 1 if is_student else 0, visits_left, expires_at, target_id))
    else:
        cur.execute("""
            UPDATE clients
            SET plan_id = ?, plan_name = ?, has_treadmill = ?,
                is_student = ?, visits_left = ?, expires_at = ?, notified_low = 0
            WHERE tg_id = ?
        """, (plan_id, full_plan_name, has_tm, 1 if is_student else 0, visits_left, expires_at, target_id))
    conn.commit()
    conn.close()

    exp_str = datetime.fromtimestamp(expires_at).strftime('%d.%m.%Y')
    visits_msg = "Безлимит" if visits_left == -1 else f"{visits_left} пос."
    send_tg_message(
        target_id,
        f"🎉 <b>Вам активирован абонемент!</b>\n"
        f"📋 Тариф: <b>{full_plan_name}</b>\n"
        f"🎫 Посещений: <b>{visits_msg}</b>\n"
        f"💰 Оплачено: <b>{final_price} грн</b>\n"
        f"📅 Действует до: <b>{exp_str}</b>"
    )

    return jsonify({'status': 'ok', 'message': f'Активировано ({months_str}, {final_price} грн)', 'price': final_price})


@app.route('/api/admin/revoke_plan', methods=['POST'])
def api_admin_revoke_plan():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error', 'message': 'Нет прав администратора'}), 403

    target_id = str(data.get('target_tg_id', '')).strip()
    if not target_id:
        return jsonify({'status': 'error', 'message': 'Клиент не выбран'}), 400

    conn, db_type = get_db()
    cur = conn.cursor()
    if db_type == 'postgres':
        cur.execute("""
            UPDATE clients
            SET plan_id = '', plan_name = '', has_treadmill = 0,
                visits_left = 0, expires_at = 0, notified_low = 0
            WHERE tg_id = %s
        """, (target_id,))
    else:
        cur.execute("""
            UPDATE clients
            SET plan_id = '', plan_name = '', has_treadmill = 0,
                visits_left = 0, expires_at = 0, notified_low = 0
            WHERE tg_id = ?
        """, (target_id,))
    conn.commit()
    conn.close()

    send_tg_message(
        target_id,
        "⚠️ <b>Ваш абонемент был аннулирован администратором.</b>\n"
        "По всем вопросам обратитесь на ресепшен."
    )

    return jsonify({'status': 'ok', 'message': 'Абонемент клиента аннулирован'})


@app.route('/api/admin/delete_client', methods=['POST'])
def api_admin_delete_client():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error', 'message': 'Нет прав администратора'}), 403

    target_id = str(data.get('target_tg_id', '')).strip()
    if not target_id:
        return jsonify({'status': 'error', 'message': 'Клиент не выбран'}), 400
    if target_id == admin['tg_id']:
        return jsonify({'status': 'error', 'message': 'Нельзя удалить самого себя!'}), 400

    conn, db_type = get_db()
    cur = conn.cursor()
    now = int(time.time())
    if db_type == 'postgres':
        cur.execute("UPDATE visits SET status = 'closed', check_out = %s WHERE tg_id = %s AND status = 'active'", (now, target_id))
        cur.execute("DELETE FROM clients WHERE tg_id = %s", (target_id,))
    else:
        cur.execute("UPDATE visits SET status = 'closed', check_out = ? WHERE tg_id = ? AND status = 'active'", (now, target_id))
        cur.execute("DELETE FROM clients WHERE tg_id = ?", (target_id,))
    conn.commit()
    conn.close()

    return jsonify({'status': 'ok', 'message': 'Клиент удалён из базы, кабинка освобождена'})


@app.route('/api/admin/dashboard', methods=['POST'])
def api_admin_dashboard():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error'}), 403

    conn, db_type = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, tg_id, client_name, room, locker_num, check_in FROM visits WHERE status = 'active' ORDER BY locker_num ASC")
    active_visits = [
        {'id': r[0], 'tg_id': r[1], 'client_name': r[2], 'room': r[3] or 'male', 'locker_num': r[4], 'check_in': r[5]}
        for r in cur.fetchall()
    ]

    cur.execute("SELECT total_visits FROM gym_stats WHERE id = 1")
    st_row = cur.fetchone()
    recorded_total = st_row[0] if st_row else 0
    cur.execute("SELECT COUNT(*) FROM visits")
    rows_count = cur.fetchone()[0] or 0
    total_visits_count = max(recorded_total, rows_count)

    cur.execute("SELECT tg_id, full_name, username, gender, plan_name, visits_left, expires_at, is_student FROM clients ORDER BY created_at DESC LIMIT 100")
    clients = [
        {
            'tg_id': r[0], 'full_name': r[1], 'username': r[2], 'gender': r[3] or 'male',
            'plan_name': r[4], 'visits_left': r[5], 'expires_at': r[6], 'is_student': r[7]
        }
        for r in cur.fetchall()
    ]
    conn.close()
    return jsonify({
        'status': 'ok',
        'total_lockers': TOTAL_LOCKERS,
        'active_visits': active_visits,
        'stats': {
            'currently_in_gym': len(active_visits),
            'total_visits': total_visits_count
        },
        'clients': clients
    })


@app.route('/api/admin/broadcast', methods=['POST'])
def api_admin_broadcast():
    data = request.get_json(silent=True) or {}
    admin = _check_admin(data)
    if not admin:
        return jsonify({'status': 'error'}), 403
    text = (data.get('text') or '').strip()
    if not text:
        return jsonify({'status': 'error', 'message': 'Введите текст рассылки'}), 400

    conn, db_type = get_db()
    cur = conn.cursor()
    cur.execute("SELECT tg_id FROM clients")
    ids = [r[0] for r in cur.fetchall()]
    conn.close()

    for uid in ids:
        send_tg_message(uid, f"📢 <b>Сообщение от зала:</b>\n\n{text}")

    return jsonify({'status': 'ok', 'message': f'Рассылка запущена для {len(ids)} клиентов'})


if __name__ == '__main__':
    if BOT_TOKEN and RENDER_URL:
        tg_api_call('setWebhook', {'url': f"{RENDER_URL.rstrip('/')}/webhook"})
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
