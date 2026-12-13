<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>GYM Pass Mini App</title>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
    <style>
        :root {
            --bg: #0e1621;
            --card: #17212b;
            --elevated: #242f3d;
            --border: #22303f;
            --text: #f5f5f5;
            --muted: #8699ad;
            --accent: #3e99e8;
            --green: #4dcd5e;
            --red: #e53935;
            --pink: #ec407a;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
        body {
            background: var(--bg);
            color: var(--text);
            padding: 14px 14px 86px 14px;
            min-height: 100vh;
            overflow-x: hidden;
        }

        .app-shell {
            width: 100%;
            max-width: 680px;
            margin: 0 auto;
        }

        .card {
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 16px;
            margin-bottom: 14px;
        }
        h2 { font-size: 17px; margin-bottom: 10px; color: var(--accent); font-weight: 700; }
        h3 { font-size: 15px; margin-bottom: 8px; font-weight: 700; }
        .muted { color: var(--muted); font-size: 13px; }
        .section-note { font-size: 12px; color: var(--muted); margin-bottom: 10px; line-height: 1.35; }

        .qr-wrap { background: #fff; padding: 16px; border-radius: 16px; display: inline-flex; justify-content: center; align-items: center; margin: 12px 0; }
        .badge { display: inline-block; padding: 4px 10px; border-radius: 10px; font-size: 12px; font-weight: 700; white-space: nowrap; }
        .badge-green { background: rgba(77, 205, 94, 0.2); color: var(--green); }
        .badge-red { background: rgba(229, 57, 53, 0.2); color: var(--red); }
        .badge-blue { background: rgba(62, 153, 232, 0.2); color: var(--accent); }

        button {
            width: 100%;
            padding: 11px 14px;
            border: none;
            border-radius: 12px;
            background: var(--accent);
            color: #fff;
            font-weight: 600;
            font-size: 14px;
            cursor: pointer;
            margin-top: 8px;
            transition: opacity 0.15s ease, transform 0.1s ease;
        }
        button:hover { opacity: 0.94; }
        button:active { transform: scale(0.99); opacity: 0.85; }
        button.btn-green { background: #2e7d32; }
        button.btn-red { background: var(--red); }
        button.btn-warn { background: #c64718; }
        button.btn-sec { background: var(--elevated); color: var(--text); border: 1px solid var(--border); }

        input, select, textarea {
            width: 100%;
            padding: 10px 12px;
            border-radius: 11px;
            border: 1px solid var(--border);
            background: var(--elevated);
            color: var(--text);
            font-size: 14px;
            margin-top: 4px;
            outline: none;
        }
        input:focus, textarea:focus, select:focus { border-color: var(--accent); }

        /* НАВИГАЦИЯ (НИЖНЯЯ НА МОБИЛЬНЫХ, ВЕРХНЯЯ НА ПК) */
        .nav-bar {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background: var(--card);
            border-top: 1px solid var(--border);
            display: flex;
            justify-content: space-around;
            padding: 8px 6px;
            z-index: 100;
        }
        .nav-item {
            background: transparent;
            border: none;
            color: var(--muted);
            font-size: 11px;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 3px;
            width: auto;
            margin: 0;
            padding: 5px 10px;
            border-radius: 10px;
        }
        .nav-item.active { color: var(--accent); font-weight: 700; background: rgba(62, 153, 232, 0.12); }
        .nav-icon { font-size: 18px; }

        .tab-page { display: none; }
        .tab-page.active { display: block; }

        .plan-card { background: var(--elevated); border-radius: 12px; padding: 12px; margin-bottom: 8px; border: 1px solid var(--border); }
        .client-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
            padding: 10px 12px;
            background: var(--elevated);
            border-radius: 11px;
            margin-top: 6px;
            cursor: pointer;
            border: 1px solid transparent;
        }
        .client-row:hover { border-color: var(--accent); background: #293646; }
        .client-list-scroll { max-height: 290px; overflow-y: auto; padding-right: 2px; }

        .row-between { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; }
        .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 8px; }

        /* СВОРАЧИВАЕМЫЕ СЕКЦИИ ДЛЯ ЧИСТОТЫ ИНТЕРФЕЙСА */
        details.clean-details {
            margin-top: 12px;
            padding-top: 10px;
            border-top: 1px solid var(--border);
        }
        details.clean-details > summary {
            list-style: none;
            cursor: pointer;
            font-size: 13px;
            font-weight: 700;
            color: var(--muted);
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 4px 0;
            user-select: none;
        }
        details.clean-details > summary::-webkit-details-marker { display: none; }
        details.clean-details > summary:hover { color: var(--text); }
        details.clean-details[open] > summary { color: var(--accent); margin-bottom: 6px; }

        /* СТАТИСТИКА ЗАЛА */
        .stats-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 6px; }
        .stat-box { background: var(--elevated); border: 1px solid var(--border); border-radius: 12px; padding: 12px 14px; }
        .stat-num { font-size: 26px; font-weight: 800; line-height: 1.15; margin-top: 4px; }
        .stat-sub { font-size: 12px; color: var(--muted); margin-top: 4px; }

        /* ПЕРЕКЛЮЧАТЕЛЬ КОМНАТ */
        .room-switcher { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 8px; }
        .room-tab {
            padding: 10px 8px;
            border-radius: 11px;
            background: var(--elevated);
            border: 1.5px solid var(--border);
            color: var(--muted);
            font-size: 13px;
            font-weight: 700;
            text-align: center;
            cursor: pointer;
            margin: 0;
        }
        .room-tab.active-male { border-color: var(--accent); background: rgba(62, 153, 232, 0.18); color: #fff; }
        .room-tab.active-female { border-color: var(--pink); background: rgba(236, 64, 122, 0.2); color: #fff; }

        /* СХЕМА РАЗДЕВАЛКИ */
        .locker-room-box {
            background: #101923;
            border: 2px solid #2b3c4e;
            border-radius: 14px;
            padding: 12px;
            margin-top: 10px;
        }
        .locker-room-box.female-mode { border-color: #6d2c48; }
        .locker-row { display: grid; grid-template-columns: repeat(9, 1fr); gap: 6px; }
        .locker-aisle {
            height: 32px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: var(--muted);
            font-size: 11px;
            letter-spacing: 2px;
            text-transform: uppercase;
            border-top: 1px dashed #243342;
            border-bottom: 1px dashed #243342;
            margin: 8px 0;
        }
        .locker-cell {
            min-height: 46px;
            border-radius: 8px;
            border: 1.5px solid #2e7d32;
            background: rgba(77, 205, 94, 0.14);
            color: #a5d6a7;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            padding: 3px 2px;
            text-align: center;
            user-select: none;
            transition: transform 0.1s ease, border-color 0.15s ease;
        }
        .locker-cell:hover { border-color: #66bb6a; }
        .locker-cell:active { transform: scale(0.95); }
        .locker-cell.occupied { border-color: #e53935; background: rgba(229, 57, 53, 0.22); color: #ffcdd2; }
        .locker-cell.occupied:hover { border-color: #ef5350; }
        .locker-cell.selected { box-shadow: 0 0 0 2px var(--accent); }
        .locker-num { font-size: 13px; font-weight: 800; line-height: 1.1; }
        .locker-owner { font-size: 9px; line-height: 1.15; max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; margin-top: 2px; opacity: 0.92; }

        .locker-inspector {
            margin-top: 12px;
            background: var(--elevated);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 12px;
            display: none;
        }
        .hist-item {
            display: flex;
            justify-content: space-between;
            gap: 8px;
            font-size: 12px;
            padding: 6px 0;
            border-bottom: 1px solid rgba(255,255,255,0.06);
        }
        .hist-item:last-child { border-bottom: none; }

        .toast-banner {
            position: fixed;
            top: 14px;
            left: 50%;
            transform: translateX(-50%);
            width: calc(100% - 28px);
            max-width: 520px;
            padding: 12px 16px;
            border-radius: 12px;
            font-size: 14px;
            font-weight: 600;
            z-index: 9999;
            display: none;
            box-shadow: 0 8px 24px rgba(0,0,0,0.55);
            text-align: center;
        }
        .toast-ok { background: #1b5e20; color: #fff; border: 1px solid #4caf50; }
        .toast-err { background: #b71c1c; color: #fff; border: 1px solid #ef5350; }

        /* АДАПТАЦИЯ ПОД ПЛАНШЕТЫ И КОМПЬЮТЕРЫ */
        @media (min-width: 900px) {
            body {
                padding: 20px 24px 36px 24px;
            }
            .app-shell {
                max-width: 1380px;
            }
            .nav-bar {
                position: static;
                border: 1px solid var(--border);
                border-radius: 16px;
                justify-content: flex-start;
                gap: 8px;
                padding: 10px 14px;
                margin-bottom: 16px;
            }
            .nav-item {
                flex-direction: row;
                font-size: 14px;
                gap: 8px;
                padding: 9px 16px;
            }
            .nav-icon { font-size: 16px; }

            .admin-layout {
                display: grid;
                grid-template-columns: minmax(420px, 1.15fr) minmax(360px, 0.85fr);
                gap: 16px;
                align-items: start;
            }
            .locker-cell {
                min-height: 54px;
            }
            .locker-num { font-size: 14px; }
            .locker-owner { font-size: 10px; }
            .client-list-scroll { max-height: 360px; }
        }
    </style>
</head>
<body>

    <div id="toast-box" class="toast-banner"></div>

    <div class="app-shell">
        <!-- НАВИГАЦИЯ -->
        <div class="nav-bar">
            <button type="button" class="nav-item active" onclick="switchTab('pass', this)"><span class="nav-icon">📲</span>Пропуск</button>
            <button type="button" class="nav-item" onclick="switchTab('plans', this)"><span class="nav-icon">💳</span>Тарифы</button>
            <button type="button" class="nav-item" onclick="switchTab('info', this)"><span class="nav-icon">📍</span>О зале</button>
            <button type="button" id="nav-admin-btn" class="nav-item" style="display:none;" onclick="switchTab('admin', this)"><span class="nav-icon">🛡️</span>Админ-пульт</button>
        </div>

        <!-- ВКЛАДКА 1: ПРОПУСК -->
        <div id="tab-pass" class="tab-page active">
            <div class="card" style="text-align:center;">
                <div class="row-between">
                    <span id="client-name" style="font-weight:700; font-size:16px;">Загрузка...</span>
                    <span id="active-locker-badge" class="badge badge-green" style="display:none;">🔑 Кабинка №0</span>
                </div>

                <div class="qr-wrap">
                    <div id="qrcode"></div>
                </div>
                <div class="muted" style="font-size:12px;">Покажите этот QR-код администратору на входе.<br>Код обновляется автоматически каждые 60 сек.</div>
                <button type="button" class="btn-sec" onclick="refreshQR()" style="max-width:260px; margin:10px auto 0 auto; padding:9px; font-size:13px;">🔄 Обновить QR-код</button>
            </div>

            <div class="card">
                <h3>🎫 Ваш текущий абонемент</h3>
                <div id="current-plan-box" class="muted">Проверка данных...</div>
            </div>
        </div>

        <!-- ВКЛАДКА 2: ТАРИФЫ -->
        <div id="tab-plans" class="tab-page">
            <div class="card">
                <h2>💳 Абонементы зала</h2>
                <p class="section-note">
                    🎓 <b>Скидка 10%</b> на все залы для студентов и детей до 18 лет.<br>
                    🏃 В любой абонемент основного зала можно добавить беговую дорожку за <b>+100 грн / мес</b>.
                </p>
                <div id="plans-list-container"></div>
            </div>
        </div>

        <!-- ВКЛАДКА 3: О ЗАЛЕ -->
        <div id="tab-info" class="tab-page">
            <div class="card">
                <h2>📍 Адрес и график работы</h2>
                <div style="margin-bottom:12px;">
                    <div class="muted">Адрес зала:</div>
                    <div id="gym-address" style="font-weight:600; margin-top:3px;">...</div>
                </div>
                <div>
                    <div class="muted">График работы:</div>
                    <pre id="gym-schedule" style="font-family:inherit; font-weight:600; margin-top:3px; white-space:pre-wrap;">...</pre>
                </div>
            </div>
        </div>

        <!-- ВКЛАДКА 4: ПАНЕЛЬ АДМИНИСТРАТОРА -->
        <div id="tab-admin" class="tab-page">
            <div class="admin-layout">
                <!-- ЛЕВАЯ КОЛОНКА: ЗАЛ, СТАТИСТИКА И РАЗДЕВАЛКИ -->
                <div>
                    <div class="card">
                        <h2 style="margin-bottom:4px;">📊 Посещаемость зала</h2>
                        <div class="stats-grid">
                            <div class="stat-box">
                                <div class="muted" style="font-size:12px;">Сейчас в зале</div>
                                <div id="stat-now-in-gym" class="stat-num" style="color:var(--green);">0</div>
                                <div id="stat-rooms-split" class="stat-sub">👨 0 • 👩 0</div>
                            </div>
                            <div class="stat-box">
                                <div class="muted" style="font-size:12px;">Всего посещений</div>
                                <div id="stat-total-visits" class="stat-num" style="color:var(--accent);">0</div>
                                <div class="stat-sub">за всё время</div>
                            </div>
                        </div>
                    </div>

                    <div class="card">
                        <div class="row-between">
                            <h2 style="margin:0;">🚪 Раздевалки</h2>
                            <span id="locker-counter-badge" class="badge badge-blue">0 / 18 занято</span>
                        </div>
                        <p class="section-note" style="margin-top:6px;">Нажмите на шкафчик, чтобы выдать ключ, освободить его или посмотреть последние 5 посещений.</p>

                        <div class="room-switcher">
                            <button type="button" id="btn-room-male" class="room-tab active-male" onclick="switchRoom('male')">👨 Мужская (<span id="cnt-male">0</span>/18)</button>
                            <button type="button" id="btn-room-female" class="room-tab" onclick="switchRoom('female')">👩 Женская (<span id="cnt-female">0</span>/18)</button>
                        </div>

                        <div id="locker-room-container" class="locker-room-box">
                            <div id="locker-row-top" class="locker-row"></div>
                            <div id="locker-aisle-label" class="locker-aisle">Мужская • Проход</div>
                            <div id="locker-row-bottom" class="locker-row"></div>
                        </div>

                        <div id="locker-inspector" class="locker-inspector">
                            <div class="row-between">
                                <b id="li-title" style="font-size:15px;">Кабинка №1</b>
                                <span id="li-status" class="badge">Свободна</span>
                            </div>
                            <div id="li-current-info" class="muted" style="margin-top:6px;"></div>
                            <div id="li-actions" style="margin-top:6px;"></div>

                            <div style="margin-top:10px; padding-top:8px; border-top:1px solid var(--border);">
                                <div class="muted" style="font-size:12px; font-weight:600; margin-bottom:4px;">🕒 Последние 5 посещений:</div>
                                <div id="li-history-list" class="muted" style="font-size:12px;">Загрузка...</div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- ПРАВАЯ КОЛОНКА: КЛИЕНТ, АБОНЕМЕНТ, БАЗА И РАССЫЛКА -->
                <div>
                    <div class="card">
                        <h2>👤 Вход и клиент</h2>
                        <button type="button" onclick="openTgScanner()">📷 Сканировать QR-код</button>
                        <input type="text" id="manual-qr-input" placeholder="Поиск по ID, @username или имени...">
                        <button type="button" class="btn-sec" onclick="manualLookup()" style="padding:9px; font-size:13px;">🔍 Найти клиента</button>

                        <div id="scanned-client-card" style="display:none; margin-top:12px; background:var(--elevated); padding:14px; border-radius:12px; border:1px solid var(--accent);">
                            <div class="row-between">
                                <b id="sc-name" style="font-size:15px;">Имя</b>
                                <span id="sc-status-badge" class="badge">Статус</span>
                            </div>
                            <div id="sc-details" class="muted" style="margin:8px 0; line-height:1.45;"></div>

                            <!-- ШАГ 1: ВХОД В ЗАЛ -->
                            <div id="sc-checkin-box" style="margin-top:10px; padding-top:10px; border-top:1px solid var(--border);">
                                <label id="checkin-room-hint" class="muted" style="font-size:12px;">Номер кабинки для входа:</label>
                                <input type="number" id="checkin-locker-num" placeholder="1 – 18" min="1" max="18">
                                <button type="button" class="btn-green" onclick="confirmCheckin()">✅ Отметить вход и выдать ключ</button>
                            </div>

                            <!-- ШАГ 2: ВЫДАЧА АБОНЕМЕНТА ПО ОПЛАТЕ -->
                            <details class="clean-details">
                                <summary>💳 Оформить / продлить абонемент <span>▾</span></summary>
                                <div style="margin-top:8px;">
                                    <label class="muted" style="font-size:12px;">Тариф:</label>
                                    <select id="assign-plan-select" onchange="recalcPlanDefaults()"></select>

                                    <div class="grid-2">
                                        <div>
                                            <label class="muted" style="font-size:12px;">Срок оплаты:</label>
                                            <select id="assign-months" onchange="recalcPlanDefaults()">
                                                <option value="1">1 мес (30 дн)</option>
                                                <option value="2">2 мес (60 дн)</option>
                                                <option value="3">3 мес (90 дн)</option>
                                                <option value="4">4 мес (120 дн)</option>
                                                <option value="5">5 мес (150 дн)</option>
                                                <option value="6">6 мес (180 дн)</option>
                                                <option value="7">7 мес (210 дн)</option>
                                                <option value="8">8 мес (240 дн)</option>
                                                <option value="9">9 мес (270 дн)</option>
                                                <option value="10">10 мес (300 дн)</option>
                                                <option value="11">11 мес (330 дн)</option>
                                                <option value="12">12 мес (360 дн)</option>
                                            </select>
                                        </div>
                                        <div>
                                            <label class="muted" style="font-size:12px;">Посещений (-1 = безлимит):</label>
                                            <input type="number" id="assign-visits-override" value="10" min="-1">
                                        </div>
                                    </div>

                                    <label style="display:flex; align-items:center; gap:8px; margin-top:8px; font-size:13px; cursor:pointer;">
                                        <input type="checkbox" id="assign-treadmill" style="width:auto; margin:0;" onchange="recalcPlanDefaults()"> + Беговая дорожка (+100 грн / мес)
                                    </label>
                                    <label style="display:flex; align-items:center; gap:8px; margin-top:6px; font-size:13px; cursor:pointer;">
                                        <input type="checkbox" id="assign-student" style="width:auto; margin:0;" onchange="recalcPlanDefaults()"> Льгота: студент / до 18 лет (-10%)
                                    </label>

                                    <div style="margin-top:8px;">
                                        <label class="muted" style="font-size:12px;">Оплачено клиентом (грн):</label>
                                        <input type="number" id="assign-paid-amount" min="0" placeholder="Сумма в грн">
                                    </div>

                                    <button type="button" onclick="assignPlanToClient()" style="margin-top:10px;">💾 Активировать абонемент</button>
                                </div>
                            </details>

                            <!-- ДОПОЛНИТЕЛЬНЫЕ НАСТРОЙКИ И ОПАСНЫЕ ДЕЙСТВИЯ -->
                            <details class="clean-details">
                                <summary>⚙️ Раздевалка и управление профилем <span>▾</span></summary>
                                <div style="margin-top:8px;">
                                    <label class="muted" style="font-size:12px;">Раздевалка по умолчанию:</label>
                                    <div class="room-switcher" style="margin-top:5px;">
                                        <button type="button" id="sc-gender-male" class="room-tab" style="padding:8px; font-size:12px;" onclick="setClientGender('male')">👨 Мужская</button>
                                        <button type="button" id="sc-gender-female" class="room-tab" style="padding:8px; font-size:12px;" onclick="setClientGender('female')">👩 Женская</button>
                                    </div>

                                    <div class="grid-2" style="margin-top:10px;">
                                        <button type="button" id="btn-revoke-plan" class="btn-warn" style="margin:0; padding:9px 6px; font-size:12px;" onclick="handleRevokeClick()">🚫 Снять абонемент</button>
                                        <button type="button" id="btn-delete-client" class="btn-red" style="margin:0; padding:9px 6px; font-size:12px;" onclick="handleDeleteClick()">🗑 Удалить клиента</button>
                                    </div>
                                </div>
                            </details>
                        </div>
                    </div>

                    <div class="card">
                        <h3>👥 База клиентов</h3>
                        <p class="section-note">Нажмите на клиента, чтобы открыть его карточку справа.</p>
                        <div id="admin-clients-list" class="muted client-list-scroll">Загрузка списка...</div>
                    </div>

                    <div class="card">
                        <details class="clean-details" style="margin-top:0; padding-top:0; border-top:none;">
                            <summary style="font-size:15px; color:var(--text);">📢 Рассылка всем клиентам <span>▾</span></summary>
                            <div style="margin-top:8px;">
                                <textarea id="broadcast-text" rows="2" placeholder="Например: Завтра зал работает с 10:00..."></textarea>
                                <button type="button" class="btn-sec" onclick="sendBroadcast()">📨 Отправить в Telegram</button>
                            </div>
                        </details>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;
        if (tg) {
            tg.ready();
            tg.expand();
        }

        const initData = tg ? tg.initData : '';
        const urlParams = new URLSearchParams(window.location.search);
        const devId = urlParams.get('dev_id') || '1001';

        let currentClient = null;
        let allPlans = [];
        let scannedTargetId = null;
        let scannedTargetGender = 'male';
        let activeRoom = 'male';
        let activeVisitsByRoom = { male: {}, female: {} };
        let totalLockersCount = 18;
        let selectedLockerNum = null;
        let toastTimer = null;

        let confirmRevokeStep = false;
        let confirmDeleteStep = false;

        function notify(msg, isError = false) {
            const box = document.getElementById('toast-box');
            box.innerText = msg;
            box.className = 'toast-banner ' + (isError ? 'toast-err' : 'toast-ok');
            box.style.display = 'block';
            clearTimeout(toastTimer);
            toastTimer = setTimeout(() => {
                box.style.display = 'none';
            }, 3500);
        }

        async function apiPost(url, body = {}) {
            try {
                const resp = await fetch(url, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ initData, dev_id: devId, ...body })
                });
                return await resp.json();
            } catch (e) {
                return { status: 'error', message: 'Ошибка сети' };
            }
        }

        function renderQR(text) {
            const box = document.getElementById('qrcode');
            box.innerHTML = '';
            new QRCode(box, {
                text: text,
                width: 190,
                height: 190,
                colorDark: "#000000",
                colorLight: "#ffffff",
                correctLevel: QRCode.CorrectLevel.M
            });
        }

        async function refreshQR() {
            const res = await apiPost('/api/refresh_qr');
            if (res.status === 'ok') {
                renderQR(res.qr_token);
                notify('QR-код обновлён');
            }
        }

        function formatDate(ts) {
            if (!ts) return '—';
            return new Date(ts * 1000).toLocaleDateString('ru-RU');
        }

        function formatDateTime(ts) {
            if (!ts) return 'сейчас в зале';
            const d = new Date(ts * 1000);
            return d.toLocaleDateString('ru-RU', { day: '2-digit', month: '2-digit' }) + ' ' +
                   d.toLocaleTimeString('ru-RU', { hour: '2-digit', minute: '2-digit' });
        }

        function recalcPlanDefaults() {
            const planId = document.getElementById('assign-plan-select').value;
            const months = parseInt(document.getElementById('assign-months').value || '1');
            const addTm = document.getElementById('assign-treadmill').checked;
            const isStud = document.getElementById('assign-student').checked;

            const plan = allPlans.find(p => p.id === planId);
            if (!plan) return;

            let monthly = plan.base_price + ((addTm && plan.can_add_treadmill) ? plan.treadmill_addon : 0);
            let totalPrice = monthly * months;
            if (isStud) totalPrice = Math.round(totalPrice * 0.90);

            document.getElementById('assign-paid-amount').value = totalPrice;

            const visitsInput = document.getElementById('assign-visits-override');
            if (plan.visits === -1) {
                visitsInput.value = -1;
            } else {
                visitsInput.value = plan.visits * months;
            }
        }

        async function initApp() {
            const res = await apiPost('/api/init');
            if (res.status !== 'ok') {
                document.getElementById('client-name').innerText = res.message || 'Ошибка доступа';
                return;
            }

            currentClient = res.client;
            allPlans = res.plans || [];
            totalLockersCount = res.gym_info.total_lockers || 18;

            document.getElementById('client-name').innerText = currentClient.full_name || ('ID: ' + currentClient.tg_id);
            renderQR(res.qr_token);
            setInterval(refreshQR, 55000);

            if (currentClient.active_visit) {
                const b = document.getElementById('active-locker-badge');
                const rShort = currentClient.active_visit.room === 'female' ? '👩 Жен.' : '👨 Муж.';
                b.innerText = `${rShort} • №${currentClient.active_visit.locker_num}`;
                b.style.display = 'inline-block';
            }

            const planBox = document.getElementById('current-plan-box');
            const nowSec = Math.floor(Date.now() / 1000);
            if (!currentClient.plan_id) {
                planBox.innerHTML = `<span class="badge badge-red">Нет активного абонемента</span><div style="margin-top:6px;">Оформить абонемент можно у администратора на ресепшене.</div>`;
            } else {
                const isExp = currentClient.expires_at > 0 && currentClient.expires_at < nowSec;
                const visitsTxt = currentClient.visits_left === -1 ? 'Безлимит' : `${currentClient.visits_left} посещений`;
                planBox.innerHTML = `
                    <div style="font-size:15px; font-weight:700; color:var(--text); margin-bottom:4px;">${currentClient.plan_name}</div>
                    <div>Статус: ${isExp ? '<span class="badge badge-red">Истёк</span>' : '<span class="badge badge-green">Активен</span>'}</div>
                    <div style="margin-top:6px;">Остаток: <b>${visitsTxt}</b></div>
                    <div>Действует до: <b>${formatDate(currentClient.expires_at)}</b></div>
                `;
            }

            const plansContainer = document.getElementById('plans-list-container');
            const assignSelect = document.getElementById('assign-plan-select');
            plansContainer.innerHTML = '';
            assignSelect.innerHTML = '';

            allPlans.forEach(p => {
                const studentPrice = Math.round(p.base_price * 0.9);
                const card = document.createElement('div');
                card.className = 'plan-card';
                card.innerHTML = `
                    <div class="row-between">
                        <b>${p.name}</b>
                        <span class="badge badge-blue">${p.base_price} грн</span>
                    </div>
                    <div class="muted" style="margin-top:4px;">
                        Срок: ${p.days} дней • Студентам / до 18 лет: <b>${studentPrice} грн</b>
                        ${p.can_add_treadmill ? `<br>+ Беговая дорожка: <b>${p.base_price + p.treadmill_addon} грн</b> (льготный: ${Math.round((p.base_price + p.treadmill_addon)*0.9)} грн)` : ''}
                    </div>
                `;
                plansContainer.appendChild(card);

                const opt = document.createElement('option');
                opt.value = p.id;
                opt.innerText = `${p.name} — ${p.base_price} грн`;
                assignSelect.appendChild(opt);
            });

            recalcPlanDefaults();

            document.getElementById('gym-address').innerText = res.gym_info.address;
            document.getElementById('gym-schedule').innerText = res.gym_info.schedule;

            if (currentClient.role === 'admin') {
                document.getElementById('nav-admin-btn').style.display = 'flex';
                loadAdminDashboard();
            }
        }

        function switchTab(tabId, btn) {
            document.querySelectorAll('.tab-page').forEach(p => p.classList.remove('active'));
            document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
            document.getElementById('tab-' + tabId).classList.add('active');
            btn.classList.add('active');
            if (tabId === 'admin') loadAdminDashboard();
        }

        // ================= РАЗДЕВАЛКИ (МУЖСКАЯ / ЖЕНСКАЯ) =================

        function switchRoom(room, keepInspector = false) {
            activeRoom = room;
            const btnM = document.getElementById('btn-room-male');
            const btnF = document.getElementById('btn-room-female');
            const box = document.getElementById('locker-room-container');
            const aisle = document.getElementById('locker-aisle-label');
            const hint = document.getElementById('checkin-room-hint');

            if (room === 'female') {
                btnM.className = 'room-tab';
                btnF.className = 'room-tab active-female';
                box.className = 'locker-room-box female-mode';
                aisle.innerText = '👩 Женская • Проход';
                if (hint) hint.innerText = 'Кабинка в 👩 женской раздевалке:';
            } else {
                btnM.className = 'room-tab active-male';
                btnF.className = 'room-tab';
                box.className = 'locker-room-box';
                aisle.innerText = '👨 Мужская • Проход';
                if (hint) hint.innerText = 'Кабинка в 👨 мужской раздевалке:';
            }

            if (!keepInspector) {
                selectedLockerNum = null;
                document.getElementById('locker-inspector').style.display = 'none';
            }
            renderLockerRoom();
        }

        function renderLockerRoom() {
            const topRow = document.getElementById('locker-row-top');
            const bottomRow = document.getElementById('locker-row-bottom');
            topRow.innerHTML = '';
            bottomRow.innerHTML = '';

            const roomMap = activeVisitsByRoom[activeRoom] || {};
            const half = Math.ceil(totalLockersCount / 2);
            topRow.style.gridTemplateColumns = `repeat(${half}, 1fr)`;
            bottomRow.style.gridTemplateColumns = `repeat(${totalLockersCount - half}, 1fr)`;

            for (let i = 1; i <= totalLockersCount; i++) {
                const occ = roomMap[i];
                const cell = document.createElement('div');
                cell.className = 'locker-cell' + (occ ? ' occupied' : '') + (selectedLockerNum === i ? ' selected' : '');
                const shortName = occ ? (occ.client_name.split(' ')[0] || 'Занято') : 'своб.';
                cell.innerHTML = `
                    <span class="locker-num">${i}</span>
                    <span class="locker-owner">${shortName}</span>
                `;
                cell.onclick = () => inspectLocker(i);

                if (i <= half) topRow.appendChild(cell);
                else bottomRow.appendChild(cell);
            }

            const maleBusy = Object.keys(activeVisitsByRoom.male || {}).length;
            const femaleBusy = Object.keys(activeVisitsByRoom.female || {}).length;
            document.getElementById('cnt-male').innerText = maleBusy;
            document.getElementById('cnt-female').innerText = femaleBusy;

            const currentBusy = activeRoom === 'female' ? femaleBusy : maleBusy;
            document.getElementById('locker-counter-badge').innerText = `${currentBusy} / ${totalLockersCount} занято`;
        }

        async function inspectLocker(num) {
            selectedLockerNum = num;
            renderLockerRoom();

            const box = document.getElementById('locker-inspector');
            box.style.display = 'block';
            const roomPrefix = activeRoom === 'female' ? '👩 Женская' : '👨 Мужская';
            document.getElementById('li-title').innerText = `${roomPrefix} • Кабинка №${num}`;

            const roomMap = activeVisitsByRoom[activeRoom] || {};
            const occ = roomMap[num];
            const statusBadge = document.getElementById('li-status');
            const infoBox = document.getElementById('li-current-info');
            const actionsBox = document.getElementById('li-actions');

            if (occ) {
                statusBadge.className = 'badge badge-red';
                statusBadge.innerText = 'Занята';
                infoBox.innerHTML = `Клиент: <b style="color:var(--text);">${occ.client_name}</b> • Вход: <b>${formatDateTime(occ.check_in)}</b>`;
                actionsBox.innerHTML = `<button type="button" class="btn-red" style="padding:9px; font-size:13px;" onclick="confirmCheckout(${num})">🔓 Освободить кабинку №${num}</button>`;
            } else {
                statusBadge.className = 'badge badge-green';
                statusBadge.innerText = 'Свободна';
                infoBox.innerHTML = 'Шкафчик свободен и готов к выдаче.';

                const checkinInput = document.getElementById('checkin-locker-num');
                if (checkinInput) checkinInput.value = num;

                if (scannedTargetId) {
                    actionsBox.innerHTML = `<button type="button" class="btn-green" style="padding:9px; font-size:13px;" onclick="confirmCheckin(${num})">🔑 Выдать №${num} (${roomPrefix})</button>`;
                } else {
                    actionsBox.innerHTML = `<span class="muted" style="font-size:12px;">Выберите клиента справа, чтобы выдать этот ключ.</span>`;
                }
            }

            const histList = document.getElementById('li-history-list');
            histList.innerHTML = 'Загрузка истории...';
            const res = await apiPost('/api/admin/locker_history', { room: activeRoom, locker_num: num });
            if (res.status !== 'ok' || !res.history.length) {
                histList.innerHTML = 'История этой кабинки пока пуста.';
                return;
            }
            histList.innerHTML = res.history.slice(0, 5).map(h => `
                <div class="hist-item">
                    <span><b>${h.client_name}</b></span>
                    <span>${formatDateTime(h.check_in)} → ${h.status === 'active' ? '<b style="color:var(--green);">в зале</b>' : formatDateTime(h.check_out)}</span>
                </div>
            `).join('');
        }

        // ================= КАРТОЧКА КЛИЕНТА И ДЕЙСТВИЯ =================

        function resetDangerButtons() {
            confirmRevokeStep = false;
            confirmDeleteStep = false;
            const bRev = document.getElementById('btn-revoke-plan');
            const bDel = document.getElementById('btn-delete-client');
            if (bRev) bRev.innerText = '🚫 Снять абонемент';
            if (bDel) bDel.innerText = '🗑 Удалить клиента';
        }

        function updateClientGenderButtons(gender) {
            scannedTargetGender = gender;
            const bm = document.getElementById('sc-gender-male');
            const bf = document.getElementById('sc-gender-female');
            bm.className = 'room-tab' + (gender === 'male' ? ' active-male' : '');
            bf.className = 'room-tab' + (gender === 'female' ? ' active-female' : '');
        }

        async function setClientGender(gender) {
            if (!scannedTargetId) return;
            const res = await apiPost('/api/admin/set_gender', {
                target_tg_id: scannedTargetId,
                gender: gender
            });
            notify(res.message, res.status !== 'ok');
            if (res.status === 'ok') {
                updateClientGenderButtons(gender);
                switchRoom(gender, false);
                loadAdminDashboard();
            }
        }

        function openTgScanner() {
            if (tg && tg.showScanQrPopup) {
                tg.showScanQrPopup({ text: 'Наведите камеру на QR-код клиента' }, (qrText) => {
                    tg.closeScanQrPopup();
                    processScannedCode(qrText);
                    return true;
                });
            } else {
                notify('Камера доступна на мобильном устройстве. Введите ID или имя ниже.', true);
            }
        }

        function manualLookup() {
            const val = document.getElementById('manual-qr-input').value.trim();
            if (!val) {
                notify('Введите ID, @username или QR-код', true);
                return;
            }
            processScannedCode(val);
        }

        async function processScannedCode(qrText) {
            const res = await apiPost('/api/admin/scan', { qr_text: qrText });
            if (res.status !== 'ok') {
                notify(res.message || 'Клиент не найден', true);
                return;
            }
            const t = res.target;
            scannedTargetId = t.tg_id;
            resetDangerButtons();

            const clientGender = t.gender === 'female' ? 'female' : 'male';
            updateClientGenderButtons(clientGender);
            switchRoom(clientGender, true);

            document.getElementById('scanned-client-card').style.display = 'block';
            document.getElementById('sc-name').innerText = `${t.full_name || 'Клиент'} (ID: ${t.tg_id})`;

            const badge = document.getElementById('sc-status-badge');
            if (res.is_valid) {
                badge.className = 'badge badge-green';
                badge.innerText = 'Доступ разрешён';
            } else {
                badge.className = 'badge badge-red';
                badge.innerText = 'Нет абонемента / Истёк';
            }

            const vLeft = t.visits_left === -1 ? 'Безлимит' : `${t.visits_left} пос.`;
            const activeRoomLabel = t.active_visit ? (t.active_visit.room === 'female' ? '👩 Женская' : '👨 Мужская') : '';
            document.getElementById('sc-details').innerHTML = `
                Тариф: <b>${t.plan_name || 'Не оформлен'}</b><br>
                Остаток: <b>${vLeft}</b> • До: <b>${formatDate(t.expires_at)}</b>
                ${t.active_visit ? `<br><span style="color:var(--green);">Сейчас в зале: ${activeRoomLabel}, Кабинка №${t.active_visit.locker_num}</span>` : ''}
            `;
            document.getElementById('assign-student').checked = Boolean(t.is_student);
            recalcPlanDefaults();

            if (selectedLockerNum && !(activeVisitsByRoom[activeRoom] || {})[selectedLockerNum]) {
                inspectLocker(selectedLockerNum);
            }
            notify(`Выбран клиент: ${t.full_name || t.tg_id}`);
        }

        async function confirmCheckin(lockerOverride = null) {
            const lockerNum = lockerOverride || parseInt(document.getElementById('checkin-locker-num').value);
            if (!scannedTargetId || !lockerNum) {
                notify('Выберите клиента и номер кабинки!', true);
                return;
            }
            const res = await apiPost('/api/admin/checkin', {
                target_tg_id: scannedTargetId,
                room: activeRoom,
                locker_num: lockerNum
            });
            notify(res.message, res.status !== 'ok');
            if (res.status === 'ok') {
                document.getElementById('checkin-locker-num').value = '';
                document.getElementById('scanned-client-card').style.display = 'none';
                scannedTargetId = null;
                await loadAdminDashboard();
                inspectLocker(lockerNum);
            }
        }

        async function confirmCheckout(lockerNum) {
            if (!lockerNum) return;
            const res = await apiPost('/api/admin/checkout', { room: activeRoom, locker_num: lockerNum });
            notify(res.message, res.status !== 'ok');
            if (res.status === 'ok') {
                await loadAdminDashboard();
                inspectLocker(lockerNum);
            }
        }

        async function assignPlanToClient() {
            if (!scannedTargetId) return;
            const planId = document.getElementById('assign-plan-select').value;
            const months = parseInt(document.getElementById('assign-months').value || '1');
            const visitsOverride = document.getElementById('assign-visits-override').value;
            const paidAmount = document.getElementById('assign-paid-amount').value;
            const addTm = document.getElementById('assign-treadmill').checked;
            const isStud = document.getElementById('assign-student').checked;

            const res = await apiPost('/api/admin/assign_plan', {
                target_tg_id: scannedTargetId,
                plan_id: planId,
                months: months,
                visits_override: visitsOverride,
                paid_amount: paidAmount,
                add_treadmill: addTm,
                is_student: isStud
            });
            notify(res.message, res.status !== 'ok');
            if (res.status === 'ok') {
                processScannedCode(scannedTargetId);
                loadAdminDashboard();
            }
        }

        async function handleRevokeClick() {
            if (!scannedTargetId) return;
            const btn = document.getElementById('btn-revoke-plan');
            if (!confirmRevokeStep) {
                confirmRevokeStep = true;
                btn.innerText = '⚠️ Точно снять?';
                setTimeout(() => {
                    if (confirmRevokeStep) resetDangerButtons();
                }, 4000);
                return;
            }
            resetDangerButtons();
            const res = await apiPost('/api/admin/revoke_plan', { target_tg_id: scannedTargetId });
            notify(res.message, res.status !== 'ok');
            if (res.status === 'ok') {
                processScannedCode(scannedTargetId);
                loadAdminDashboard();
            }
        }

        async function handleDeleteClick() {
            if (!scannedTargetId) return;
            const btn = document.getElementById('btn-delete-client');
            if (!confirmDeleteStep) {
                confirmDeleteStep = true;
                btn.innerText = '⚠️ Точно удалить?';
                setTimeout(() => {
                    if (confirmDeleteStep) resetDangerButtons();
                }, 4000);
                return;
            }
            resetDangerButtons();
            const res = await apiPost('/api/admin/delete_client', { target_tg_id: scannedTargetId });
            notify(res.message, res.status !== 'ok');
            if (res.status === 'ok') {
                document.getElementById('scanned-client-card').style.display = 'none';
                scannedTargetId = null;
                loadAdminDashboard();
            }
        }

        async function loadAdminDashboard() {
            const res = await apiPost('/api/admin/dashboard');
            if (res.status !== 'ok') return;

            totalLockersCount = res.total_lockers || 18;
            activeVisitsByRoom = { male: {}, female: {} };
            (res.active_visits || []).forEach(v => {
                const r = v.room === 'female' ? 'female' : 'male';
                activeVisitsByRoom[r][v.locker_num] = v;
            });

            const maleBusy = Object.keys(activeVisitsByRoom.male || {}).length;
            const femaleBusy = Object.keys(activeVisitsByRoom.female || {}).length;
            const stats = res.stats || {};
            document.getElementById('stat-now-in-gym').innerText = stats.currently_in_gym ?? (maleBusy + femaleBusy);
            document.getElementById('stat-rooms-split').innerText = `👨 ${maleBusy} • 👩 ${femaleBusy}`;
            document.getElementById('stat-total-visits').innerText = stats.total_visits ?? 0;

            renderLockerRoom();

            const cList = document.getElementById('admin-clients-list');
            if (!res.clients || !res.clients.length) {
                cList.innerHTML = '<span class="muted">Пока нет клиентов</span>';
            } else {
                cList.innerHTML = res.clients.map(c => {
                    const vInfo = !c.plan_name ? 'Нет абонемента' : (c.visits_left === -1 ? 'Безлимит' : `${c.visits_left} пос.`);
                    const gIcon = c.gender === 'female' ? '👩' : '👨';
                    return `
                        <div class="client-row" onclick="processScannedCode('${c.tg_id}')">
                            <div>
                                <div style="font-weight:600; color:var(--text);">${gIcon} ${c.full_name || 'Без имени'} <span class="muted">(${c.tg_id})</span></div>
                                <div class="muted" style="font-size:12px;">${c.plan_name || 'Без тарифа'}</div>
                            </div>
                            <span class="badge ${c.plan_name ? 'badge-blue' : 'badge-red'}">${vInfo}</span>
                        </div>
                    `;
                }).join('');
            }
        }

        async function sendBroadcast() {
            const txt = document.getElementById('broadcast-text').value.trim();
            if (!txt) {
                notify('Введите текст рассылки', true);
                return;
            }
            const res = await apiPost('/api/admin/broadcast', { text: txt });
            notify(res.message, res.status !== 'ok');
            if (res.status === 'ok') document.getElementById('broadcast-text').value = '';
        }

        initApp();
    </script>
</body>
</html>
