from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.stock import router as stock_router
from app.api.auth import router as auth_router
from app.api.watchlist import router as watchlist_router
from app.api.insights import router as insights_router
from app.api.score import router as score_router
from app.api.overview import router as overview_router
from app.api.macro_stats import router as macro_stats_router

from app.db.database import get_db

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

app.include_router(stock_router)
app.include_router(auth_router)
app.include_router(watchlist_router)
app.include_router(insights_router)
app.include_router(score_router)
app.include_router(overview_router)
app.include_router(macro_stats_router)


@app.get("/")
def root():
    return {"message": "EquityLens API running"}
