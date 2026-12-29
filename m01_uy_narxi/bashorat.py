"""Modelni ochish va narxni hisoblash. Sahifa ham, API ham shuni chaqiradi."""
import json
from functools import lru_cache
from pathlib import Path

import joblib
import pandas as pd

PAPKA = Path(__file__).parent


@lru_cache
def yukla():
    model = joblib.load(PAPKA / "model" / "uy_narxi.joblib")
    meta = json.loads((PAPKA / "model" / "meta.json").read_text(encoding="utf8"))
    return model, meta


def narx_top(rooms, size, level, max_levels, lat, lng):
    model, meta = yukla()
    uy = pd.DataFrame([dict(rooms=rooms, size=size, level=level, max_levels=max_levels, lat=lat, lng=lng)])
    m2 = float(model.predict(uy)[0])  # model 1 m2 narxini beradi
    narx = m2 * size
    return {"narx": round(narx), "past": round(narx * meta["past"]), "yuqori": round(narx * meta["yuqori"]), "m2_narx": round(m2)}
