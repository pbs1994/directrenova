# DirectRenova — сайт

Статический сайт (HTML/CSS/JS) + `contact.php` для формы заявки. Хостинг: OVH (мутуализированный).

## Структура

- `templates/` — шаблоны Jinja2 (общий каркас `base.html`, страницы, блоки `_*.html`)
- `content.py` — все тексты и данные (услуги, коммуны с индексами и координатами, отзывы, FAQ)
- `build.py` — сборка в `public/` (в т.ч. SVG-карта зон, schema.org)
- `assets/` — CSS, JS, шрифт Poppins 300–600 (self-hosted), логотип SVG, фото объектов (WebP 800/1600)
- `static/` — `.htaccess` (HTTPS/www, 301 со старых адресов Wix), `.ovhconfig` (PHP 8.3), `contact.php`, robots, favicons
- `public/` — **готовый сайт**, его содержимое загружается в папку `www/` на OVH

## Сборка и просмотр

```bash
pip3 install jinja2
python3 build.py
cd public && python3 -m http.server 8765   # http://localhost:8765
```

## Выгрузка на OVH

Загрузить содержимое `public/` (включая скрытые `.htaccess` и `.ovhconfig`) в `www/` по FTP/SFTP.

Форма: `contact.php` отправляет письмо через `mail()` на directrenova@hotmail.com; до 6 фото во вложениях (сжимаются в браузере до 1600 px).
- Адрес отправителя `site@directrenova.com` должен существовать на OVH (ящик или алиас), иначе письма могут попадать в спам.
- Подозрительные заявки не отклоняются, а помечаются `[Spam probable]` в теме письма.
- Cloudflare Turnstile (опционально): создать `www/contact-config.php` с `<?php return ['turnstile' => 'SECRET'];` и добавить виджет в форму.
- Если письмо не ушло, заявка дописывается в `../devis-non-envoyes.log` (вне `www/`).

## Фото

- `assets/img/chantiers/` — реальные фото объектов (исходники с Wix, `tools/tools_images.py`). Только они идут в «Réalisations», галереи услуг и карусель.
- `assets/img/ambiance/` (префикс `st-`) — стоковые фото Unsplash (лицензия Unsplash, коммерческое использование без атрибуции) для главного экрана, карточек и баннеров услуг. Источники — в `CREDITS.txt`. Привязка к услугам — `PHOTOS` в `content.py`.

## Карта зон

`data/idf.json` — контуры департаментов Иль-де-Франс (france-geojson, упрощённая версия), сгенерированы `tools/tools_map.py`. Подсвечены 77, 91 и 94; Cesson и Paris отмечены.

## Фото

`tools/tools_images.py` слегка высветляет тёмные снимки (гамма по средним тонам, света не трогает) при конвертации в WebP.
