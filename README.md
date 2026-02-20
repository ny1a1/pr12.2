# Практична робота №12.2
# Варіант 1: WoT Thing Description Generator

## TD Generation Algorithm
Короткий опис процесу:
- Скрипт td_generator.py читає список Items.
- Для кожного Item створює TD JSON:
    - properties -> status (boolean)
    - actions -> toggle
    - security -> nosec
    - HATEOAS links на TD Directory
- Генерує файл у html/td-<Item>.json.
- Можливість генерації через правило OpenHAB або вручну.

## API Documentation
- REST endpoints OpenHAB:
    - GET /rest/items/<Item> -> отримати стан Item
    - GET /static/html/td-<Item>.json -> отримати Thing Description
    - Optional: /static/html/td-directory.json -> TD Directory

## Files
- OpenHAB конфігурація: items/, rules/, sitemaps/
- TD генератор: td_generator.py
- JSON-LD context: в TD файлах вже присутній "@context": "https://www.w3.org/2019/wot/td/v1"