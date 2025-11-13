import streamlit as st
import graphviz as graphviz

st.title("Graphviz Chart")
st.write("KELOMPOK 31")
st.markdown("""
- AHMAD YASIN - 0110222094
- MUHAMMAD LUTFI ALFIAN - 0110222078
- FARHAN IJAYANSYAH - 0110222089
""")

st.graphviz_chart("""
    digraph {
        "Training Data" -> "ML Algorithm"
        "ML Algorithm" -> "Model"
        "Model" -> "Results Forecasting"
        "New Data" -> "Model"
    }
""")