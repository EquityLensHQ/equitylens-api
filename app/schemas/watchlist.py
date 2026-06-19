from pydantic import BaseModel 

class WatchlistCreate(BaseModel):
    ticker: str


