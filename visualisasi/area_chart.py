import streamlit as st
import pandas as pd
import numpy as np

st.title("Area Chart")

st.write("KELOMPOK 31")
st.markdown("""
- AHMAD YASIN - 0110222094
- MUHAMMAD LUTFI ALFIAN - 0110222078
- FARHAN IJAYANSYAH - 0110222089
""")

df = pd.DataFrame(
    np.random.randn(40,4),
    columns=["C1", "C2", "C3", "C4"]
)

st.area_chart(df)