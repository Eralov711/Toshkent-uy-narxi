import pandas as pd
import streamlit as st

from m01_uy_narxi.bashorat import PAPKA, narx_top, yukla

_, meta = yukla()
tumanlar = {t["tuman"]: t for t in meta["tumanlar"]}


@st.cache_data
def elonlar():
    return pd.read_csv(PAPKA / "data" / "toza.csv")


def pul(x):
    return f"${x:,.0f}".replace(",", " ")


st.title("Toshkent uy narxi")
st.caption("2021-yilgi uybor.uz e'lonlarida o'qitilgan. Bu bugungi bozor narxi emas.")

nomlar = sorted(tumanlar)
tuman = st.selectbox("Tuman", nomlar, index=nomlar.index("Chilonzor"))
BILMAYMAN = "Bilmayman (tuman bo'yicha o'rtacha)"
joylar = {j["joy"]: j for j in meta["joylar"] if j["tuman"] == tuman}
joy = st.selectbox("Mavze yoki ko'cha", [BILMAYMAN, *joylar], help="Nomlar e'londagidek, ruscha yozilgan")

a, b = st.columns(2)
rooms = a.number_input("Xona soni", 1, 10, 2)
size = b.number_input("Maydon, m²", 15, 400, 52)
a, b = st.columns(2)  # telefonda ustunlar ustma-ust tushadi, shuning uchun har qator alohida
level = a.number_input("Uy nechanchi qavatda", 1, 25, 3)
max_levels = b.number_input("Binoda necha qavat", 1, 25, 5)

if level > max_levels:
    st.error("Uy qavati bino qavatidan baland bo'lishi mumkin emas.")
    st.stop()
if size / rooms < 10:
    st.error("Bir xonaga 10 m² dan kam to'g'ri kelyapti. Xona soni yoki maydonni tekshiring.")
    st.stop()

nuqta = tumanlar[tuman] if joy == BILMAYMAN else joylar[joy]
n = narx_top(rooms, size, level, max_levels, nuqta["lat"], nuqta["lng"])

with st.container(border=True):
    st.metric("Taxminiy narx", pul(n["narx"]))
    st.write(f"Ko'pincha **{pul(n['past'])}** dan **{pul(n['yuqori'])}** gacha. 1 m²: **{pul(n['m2_narx'])}**".replace("$", "\\$"))

st.subheader("O'xshash e'lonlar")
d = elonlar()
d = d[(d["tuman"] == tuman) & ((d["joy"] == joy) | (joy == BILMAYMAN))]
farq = (d["size"] - size).abs() / size + (d["rooms"] - rooms).abs() * 0.3 + (d["level"] - level).abs() * 0.02
st.dataframe(
    d.loc[farq.nsmallest(5).index, ["joy", "price", "rooms", "size", "level", "max_levels"]],
    hide_index=True,
    column_config={"joy": "Joy", "rooms": "Xona", "size": st.column_config.NumberColumn("m²", format="%d"), "level": "Qavat",
                   "max_levels": "Bino", "price": st.column_config.NumberColumn("Narx", format="$%d")},
)

t, bl = meta["test"], meta["baseline"]
with st.expander("Model qanchalik aniq?"):
    matn = (
        f"Model ko'rmagan {meta['test_soni']} ta uyda odatdagi xato **{t['Odatdagi xato, %']:.0f}%**, o'rtacha xato **{pul(t['MAE, $'])}**. "
        f"Tuman medianasi bilan hisoblansa, o'rtacha xato {pul(bl['MAE, $'])} bo'ladi. "
        "Ta'mir, bino yoshi va mebel hisobga olinmagan. 100 ming dollardan qimmat uylarda model ko'proq adashadi."
    )
    st.write(matn.replace("$", "\\$"))
