from typing import Literal

import uvicorn
from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud, schemas

app = FastAPI(
    title="Crypto Scraper API",
    description="API для чтения данных из БД криптовалют.",
)


@app.get("/", tags=["meta"])
def check_work():
    return {"status": "ok"}


# --- Эндпоинты для получения данных ---

@app.get("/api/coins/by_symbol", response_model=list[schemas.CoinOut],
         tags=["coins"],
         summary="Получить указанное количество записей (1...100) по символу",
         description="""Возвращает записи по символу криптовалюты
                        отсортированные по дате добавления""")
def coins_by_symbol(
    symbol: str = Query(..., min_length=1, description="Напр., BTC"),
    limit: int = Query(100, description="Макс. кол-во записей"),
    db: Session = Depends(get_db),
):
    return crud.get_by_symbol(db, symbol=symbol, limit=limit)


@app.get("/api/coins/last", response_model=list[schemas.CoinOut],
         tags=["coins"],
         summary="Получить указанное количество последних записей (1...100)",
         description="""Возвращает указанное количество последних записей
                        (1...100) отсортированных по дате добавления""")
def last_coins(
    limit: int = Query(100, ge=1, le=100,
                       description="Максимальное кол-во записей"),
    db: Session = Depends(get_db),
):
    return crud.get_last(db, limit=limit)


@app.get("/api/coins/sort/volume",
         response_model=list[schemas.CoinOut],
         tags=["coins"],
         summary="Получить записи отсортированые по объёму торгов",
         description="""Возвращает указанное количество последних записей
                        (1...100) отсортированных по объёму торгов""")
def coins_sort_by_volume(
    limit: int = Query(10, ge=1, le=100,
                       description="Максимальное кол-во записей"),
    db: Session = Depends(get_db),
):
    return crud.filter_by_volume(db, limit=limit)


@app.get("/api/coins/sort/marketcap",
         response_model=list[schemas.CoinOut],
         tags=["coins"],
         summary="Получить записи отсортированые по капитализации",
         description="""Возвращает указанное количество последних записей
                        (1...100) отсортированных по капитализации""")
def coins_sort_by_marketcap(
    limit: int = Query(100, ge=1, le=100,
                       description="Максимальное кол-во записей"),
    db: Session = Depends(get_db),
):
    return crud.filter_by_market_cap(db, limit=limit)


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
