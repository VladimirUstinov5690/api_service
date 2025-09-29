# Crypto Scraper API

API на FastAPI для чтения данных из SQLite-базы `crypto.db`, собранной скраппером.

## Быстрый старт

```bash
git clone https://github.com/VladimirUstinov5690/api_service.git
cd crypto_api
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```
## Запуск

```bash
1. Консоль: uvicorn app.main:app --reload
2. Запустить файл: main.py
```

## Откройте

```bash
1. Документация Swagger: http://127.0.0.1:8000/docs
2. ReDoc: http://127.0.0.1:8000/redoc
3. Check-work: http://127.0.0.1:8000/check-work
```

## Эндпоинты (примеры)

```bash
1. Вернет страницу записей для указанного symbol
   GET http://127.0.0.1:8000/api/coins/by-symbol?symbol=BTC&limit=50
   
2. Вернет gоследние limit 1...100 записей по дате добавления.
   GET http://127.0.0.1:8000/api/coins/last?limit=100
   
3. Вернёт указанное limit 1...100 записей отсортированных по объёму торгов
   GET http://127.0.0.1:8000/api/coins/sort/volume?limit=100

3. Вернёт указанное limit 1...100 записей отсортированных по капитализации
   GET http://127.0.0.1:8000/api/coins/sort/marketcap?limit=100
```

