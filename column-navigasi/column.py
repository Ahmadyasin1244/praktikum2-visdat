import streamlit as st

st.title("Columns")

st.write("KELOMPOK 31")
st.markdown("""
- AHMAD YASIN - 0110222094
- MUHAMMAD LUTFI ALFIAN - 0110222078
- FARHAN IJAYANSYAH - 0110222089
""")

col1, col2 = st.columns(2)

col1.write("Ini adalah kolom pertama")
col1.image("../../Praktikum1/assets/panda.jpg")
col2.write("Ini adalah kolom kedua")
col2.image("../../Praktikum1/assets/zebra.jpg")