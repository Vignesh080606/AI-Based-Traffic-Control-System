import streamlit as st
import random

st.title("AI Based Traffic Control System")

density = random.choice(["Low","Medium","High"])

st.metric("Traffic Density", density)

if density == "High":
    st.success("Green Signal Time: 90 seconds")
elif density == "Medium":
    st.info("Green Signal Time: 60 seconds")
else:
    st.warning("Green Signal Time: 30 seconds")
