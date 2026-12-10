# Nocturne Residence v3

Отдельная чистая версия темы Shikimori. Визуальная основа — только два утверждённых изображения:
- `assets/background/residence-wallpaper.webp` — общий фон сайта.
- `assets/avatar/maid-portrait.webp` — изображение внутри существующего аватара профиля.

## Установка
1. Отключи предыдущие CSS-темы Nocturne, чтобы правила не конфликтовали.
2. Открой `dist/nocturne-residence.shikimori.css` и скопируй весь файл в поле пользовательского CSS Shikimori.
3. Обнови страницу без кеша.

## Важно
CSS ориентирован на DOM профиля из предоставленного HTML-снимка: `#profiles_show .profile-head`, `.c-history`, `.c-brief`, `.c-info`, `.c-mobile-actions`. Реальный рендер в Shikimori ещё нужно проверить на живой странице; если сайт изменит DOM или перепишет пользовательский CSS, потребуется корректировка.
