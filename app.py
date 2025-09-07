import streamlit as st

st.title("Calculator")

a = st.number_input("Enter 1st number")
b = st.number_input("Enter 2nd number")

if st.button("Add"):
    st.success(f"Sum = {a+b}")

if st.button("Multiply"):
    st.success(f"Product = {a*b}")

if st.button("Divide"):
    if b != 0:
        st.success(f"Quotient = {a/b}")
    else:
        st.error("Division by zero not allowed")
