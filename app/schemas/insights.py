from pydantic import BaseModel

class Insight(BaseModel): 
    type: str
    message: str 

class InsightResponse(BaseModel): 
    ticker: str
    insights: list[Insight]