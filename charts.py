import matplotlib.pyplot as plt
import streamlit as st

def show_chart(data):
    fig, ax = plt.subplots()
    data.plot(kind='bar', ax=ax)
    st.pyplot(fig)
