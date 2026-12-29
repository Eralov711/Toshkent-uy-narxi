"""Asosiy ilova: streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="Toshkent uy narxi", page_icon=":material/home:")
st.navigation([st.Page("m01_uy_narxi/sahifa.py", title="Toshkent uy narxi", icon=":material/home:", default=True)]).run()
