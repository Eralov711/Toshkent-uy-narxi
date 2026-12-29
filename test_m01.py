"""Deploydan oldin: pytest -q"""
from fastapi.testclient import TestClient
from streamlit.testing.v1 import AppTest

from m01_uy_narxi.api import app
from m01_uy_narxi.bashorat import narx_top

UY = dict(rooms=2, size=52, level=3, max_levels=5, lat=41.2857, lng=69.2040)


def test_katta_uy_qimmatroq():
    assert narx_top(**{**UY, "size": 80})["narx"] > narx_top(**UY)["narx"]


def test_markaz_qimmatroq():
    markaz = narx_top(**{**UY, "lat": 41.305, "lng": 69.275})
    chekka = narx_top(**{**UY, "lat": 41.215, "lng": 69.225})  # Sergeli
    assert markaz["m2_narx"] > chekka["m2_narx"] * 1.2


def test_oraliq():
    n = narx_top(**UY)
    assert n["past"] < n["narx"] < n["yuqori"]


def test_api():
    c = TestClient(app)
    assert c.post("/predict", json=UY).json() == narx_top(**UY)
    assert c.post("/predict", json={**UY, "level": 9}).status_code == 422
    assert c.post("/predict", json={**UY, "size": "abc"}).status_code == 422


def test_ilova_ochiladi_va_hisoblaydi():
    at = AppTest.from_file("m01_uy_narxi/sahifa.py", default_timeout=60).run()
    maydon = lambda nom: next(x for x in at.number_input if x.label == nom)
    assert not at.exception
    oldin = at.metric[0].value
    maydon("Maydon, m²").set_value(90).run()
    assert not at.exception and at.metric[0].value != oldin
    maydon("Uy nechanchi qavatda").set_value(20).run()  # 5 qavatli binoda 20-qavat yo'q
    assert at.error and not at.metric


def test_hamma_tuman_ishlaydi():
    at = AppTest.from_file("m01_uy_narxi/sahifa.py", default_timeout=60).run()
    for tuman in at.selectbox[0].options:
        at.selectbox[0].set_value(tuman).run()
        assert not at.exception and at.metric[0].value.startswith("$"), tuman


def test_app_ochiladi():
    at = AppTest.from_file("app.py", default_timeout=60).run()
    assert not at.exception and at.title[0].value == "Toshkent uy narxi"
