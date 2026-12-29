# Toshkent uy narxi

Toshkentdagi kvartira narxini joylashuv, xona soni, maydon va qavatga qarab bashorat qiluvchi machine learning modeli va Streamlit ilovasi.

| Testdagi natija | Model | Baseline (tuman medianasi) |
|---|---|---|
| MAE | $9 507 | $13 633 |
| Odatdagi xato | 10.4% | 16.2% |
| R² | 0.826 | 0.676 |

## Fayllar

- `01_uy_narxi.ipynb`: datani tozalashdan modelni saqlashgacha, izohlar bilan
- `app.py`: asosiy ilova
- `m01_uy_narxi/`: ilova sahifasi, API, saqlangan model va data
- `test_m01.py`: deploydan oldingi tekshiruvlar

## Kompyuterda ishga tushirish

```bash
pip install -r requirements-dev.txt
pytest -q                               # tekshirish
streamlit run app.py                    # ilova
uvicorn m01_uy_narxi.api:app --reload   # API, http://127.0.0.1:8000/docs
```

## Deploy: Streamlit Community Cloud

1. share.streamlit.io ga GitHub bilan kiring, **Create app** ni bosing.
2. Repozitoriy: `Toshkent-uy-narxi`, fayl: `app.py`. **Advanced settings** da Python 3.13 ni tanlang.
3. **Deploy** ni bosing. Keyingi har `git push` ilovani o'zi yangilaydi.

## Cheklovlar

- Narxlar 2021-yilgi e'lonlardan, bugungi bozor narxi emas.
- Ta'mir, bino yoshi va mebel datada yo'q.
- Data manbasi: [praktikum_datasets](https://github.com/anvarnarz/praktikum_datasets), litsenziyasi ko'rsatilmagan.
