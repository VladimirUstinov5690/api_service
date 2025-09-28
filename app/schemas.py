from pydantic import BaseModel
from datetime import datetime
from typing import List


class CoinOut(BaseModel):
    id: int
    name_coin: str
    symbol: str
    price: float
    trading_volume: float
    market_cap: float
    date_added: datetime
    
    class Config:
        from_attributes = True  # pydantic v2 (в v1: orm_mode = True)


class CoinsPage(BaseModel):
    items: List[CoinOut]
    total: int
    limit: int
    offset: int
