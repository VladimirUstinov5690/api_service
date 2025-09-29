from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime, text

Base = declarative_base()


class CryptoCoin(Base):
    __tablename__ = "cryptocurrency"

    id = Column(Integer, primary_key=True)
    name_coin = Column(String, index=True)
    symbol = Column(String, index=True)
    price = Column(Float)
    trading_volume = Column(Float)
    market_cap = Column(Float)
    date_added = Column(
        DateTime, server_default=text("CURRENT_TIMESTAMP"), nullable=False
    )
