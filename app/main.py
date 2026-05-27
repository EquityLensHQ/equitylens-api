from fastapi import FastAPI #builds the API
from fastapi.middleware.cors import CORSMiddleware
from app.services.market_data import get_stock_data

app = FastAPI(title="EquityLens API")

# tells FastAPI which frontends are allowed to use this app
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://equitylens-web.vercel.app"
    ], # only allow EquityLens frontend call the API
    allow_credentials=True, 
    allow_methods=["*"], # allows all HTTP methods (GET, POST, PUT, DELETE, ect.)
    allow_headers=["*"], # allows any custom headers the frontend sends. 
)


@app.get("/")
def root():
    return {"message": "EquityLens API running"}

@app.get("/stock/{ticker}")
def stock_data(ticker: str):
    return get_stock_data(ticker)