"""Ishga tushirish: uvicorn m01_uy_narxi.api:app --reload   Sinash: http://127.0.0.1:8000/docs"""
from fastapi import FastAPI
from pydantic import BaseModel, Field, model_validator

from m01_uy_narxi.bashorat import narx_top

app = FastAPI(title="Toshkent uy narxi API")


class Uy(BaseModel):
    rooms: int = Field(ge=1, le=10, examples=[2])
    size: float = Field(ge=15, le=400, examples=[52])
    level: int = Field(ge=1, le=25, examples=[3])
    max_levels: int = Field(ge=1, le=25, examples=[5])
    lat: float = Field(ge=41.15, le=41.45, examples=[41.2857])
    lng: float = Field(ge=69.10, le=69.60, examples=[69.2040])

    @model_validator(mode="after")
    def qavat(self):
        if self.level > self.max_levels:
            raise ValueError("Uy qavati bino qavatidan baland")
        return self


@app.post("/predict")
def predict(uy: Uy):
    return narx_top(**uy.model_dump())
