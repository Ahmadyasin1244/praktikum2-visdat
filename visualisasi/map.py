import streamlit as st
import pandas as pd
import numpy as np

st.title("Map")

st.write("KELOMPOK 31")
st.markdown("""
- AHMAD YASIN - 0110222094
- MUHAMMAD LUTFI ALFIAN - 0110222078
- FARHAN IJAYANSYAH - 0110222089
""")

df = pd.DataFrame(
    np.random.randn(50,2)/[10,10] + [15.4589, 75.0078],
    columns=["latitude", "longitude"]
)

st.map(df)