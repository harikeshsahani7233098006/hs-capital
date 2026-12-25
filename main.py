from datetime import datetime, timezone
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="HS CAPITAL API",
    version="0.1.0",
    description="Public informational API. Sample values are not live market data."
)

origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in origins],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

class WatchlistRequest(BaseModel):
    symbols: list[str]

# Explicitly marked demo data. Replace only with licensed vendor feeds.
MARKETS = [
    {"symbol": "NIFTY 50", "name": "Nifty 50", "market": "India", "value": None, "change_pct": None, "status": "Demo feed not connected"},
    {"symbol": "SENSEX", "name": "BSE Sensex", "market": "India", "value": None, "change_pct": None, "status": "Demo feed not connected"},
    {"symbol": "SPX", "name": "S&P 500", "market": "USA", "value": None, "change_pct": None, "status": "Demo feed not connected"},
    {"symbol": "NASDAQ", "name": "Nasdaq Composite", "market": "USA", "value": None, "change_pct": None, "status": "Demo feed not connected"},
]

IPOS = [
    {"id": "sample-ipo-1", "company": "Sample Technologies Ltd.", "exchange": "India", "status": "Example only", "price_band": "Not available", "opens": None, "closes": None, "source": None, "is_sample": True},
    {"id": "sample-ipo-2", "company": "Example Global Inc.", "exchange": "USA", "status": "Example only", "price_band": "Not available", "opens": None, "closes": None, "source": None, "is_sample": True},
]

@app.get("/")
def root():
    return {"name": "HS CAPITAL", "brand": "Harikesh Sahani", "version": "0.1.0", "docs": "/docs"}

@app.get("/api/health")
def health():
    return {"ok": True, "service": "HS CAPITAL API", "time": datetime.now(timezone.utc).isoformat()}

@app.get("/api/markets")
def markets():
    return {
        "disclaimer": "Live market data is not connected. Values are intentionally blank.",
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "items": MARKETS,
    }

@app.get("/api/ipos")
def ipos():
    return {
        "disclaimer": "Sample records only. Verify dates and allotment with official exchange/registrar sources.",
        "items": IPOS,
    }

@app.get("/api/watchlist")
def watchlist():
    return {"symbols": ["RELIANCE", "TCS", "HDFCBANK", "AAPL", "MSFT"], "storage": "demo"}

@app.get("/api/disclaimer")
def disclaimer():
    return {
        "message": "HS CAPITAL is an informational product, not an investment adviser or broker. "
                   "Information is not a recommendation. Verify facts with official sources."
    }
