"""Download dos candles diários do BTC/USDT (API pública da Binance) com cache local."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import requests

URL = "https://data-api.binance.vision/api/v3/klines"
CACHE = Path(__file__).resolve().parent / "data" / "btc_daily.csv"


def baixar(symbol: str = "BTCUSDT") -> pd.DataFrame:
    rows, start = [], 0
    with requests.Session() as s:
        while True:
            r = s.get(URL, params={"symbol": symbol, "interval": "1d", "limit": 1000, "startTime": start}, timeout=20)
            r.raise_for_status()
            batch = r.json()
            if not batch:
                break
            rows.extend(batch)
            start = batch[-1][0] + 1
            if len(batch) < 1000:
                break
    df = pd.DataFrame([x[:6] for x in rows], columns=["date", "open", "high", "low", "close", "volume"])
    df["date"] = pd.to_datetime(df["date"], unit="ms")
    df[["open", "high", "low", "close", "volume"]] = df[["open", "high", "low", "close", "volume"]].astype(float)
    return df.iloc[:-1]  # remove o candle de hoje, ainda aberto


def carregar(atualizar: bool = False) -> pd.DataFrame:
    """Série diária do BTC indexada por data (baixa na primeira vez e guarda em data/)."""
    if atualizar or not CACHE.exists():
        CACHE.parent.mkdir(exist_ok=True)
        baixar().to_csv(CACHE, index=False)
    return pd.read_csv(CACHE, parse_dates=["date"]).set_index("date").asfreq("D")
