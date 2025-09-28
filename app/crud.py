# app/crud.py
from typing import List, Optional
from sqlalchemy.orm import Session, aliased
from sqlalchemy import select, func, desc, asc
from .models import CryptoCoin

# --- Чтобы не отдавать большой массив ---
MAX_LIMIT = 100


def cap_limit(limit: Optional[int], default: int) -> int:
    """Если limit не передан — default, иначе 1 или MAX_LIMIT."""
    if limit is None:
        return default
    return min(max(limit, 1), MAX_LIMIT)


def get_by_symbol(db: Session, symbol: str,
                  limit: Optional[int] = 100) -> List[CryptoCoin]:
    """ Вернёт записи по символу криптовалюты, отсортированные по дате.
    limit: количество записей (по умолчанию 100)"""
    limit = cap_limit(limit, default=100)
    # --- Запрос к БД ---
    coins = (select(CryptoCoin).where(CryptoCoin.symbol == symbol.upper())
             .order_by(desc(CryptoCoin.date_added))).limit(limit)
    return list(db.execute(coins).scalars().all())


def get_last(db: Session, limit: Optional[int] = 100) -> List[CryptoCoin]:
    """Вернёт последние N записей по времени добавления"""
    limit = cap_limit(limit, default=100)
    coins = select(CryptoCoin).order_by(desc(CryptoCoin.date_added)).limit(
        limit)
    return list(db.execute(coins).scalars().all())


def filter_by_volume(db: Session,
                     limit: Optional[int] = 100) -> List[CryptoCoin]:
    """Фильтр по объёму торгов (trading_volume). Возвращает не более limit
    записей, отсортированных по убыванию"""
    limit = cap_limit(limit, default=100)
    
    # подзапрос для получения последних 100 записей
    coins_last_100 = (
        select(CryptoCoin)
        .order_by(desc(CryptoCoin.date_added))
        .limit(100)
        .subquery()
    )
    
    # алиас, чтобы обращаться к подзапросу
    coins_alias = aliased(CryptoCoin, coins_last_100)
    
    # Cортировка по trading_volume
    coins = (
        select(coins_alias).order_by(desc(coins_alias.trading_volume))).limit(
        limit)
    
    return list(db.execute(coins).scalars().all())


def filter_by_market_cap(db: Session, order: str = "desc",
                         limit: Optional[int] = 100) -> List[CryptoCoin]:
    """Фильтр по капитализацмм (market_cap). Возвращает не более limit
    записей, отсортированных по убыванию"""
    limit = cap_limit(limit, default=100)
    # подзапрос для получения последних 100 записей
    coins_last_100 = (
        select(CryptoCoin)
        .order_by(desc(CryptoCoin.date_added))
        .limit(100)
        .subquery()
    )
    
    # алиас, чтобы обращаться к подзапросу
    coins_alias = aliased(CryptoCoin, coins_last_100)
    
    # Cортировка по market_cap
    coins = (
        select(coins_alias).order_by(desc(coins_alias.market_cap))).limit(
        limit)
    
    return list(db.execute(coins).scalars().all())
