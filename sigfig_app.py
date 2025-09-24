import streamlit as st
from decimal import Decimal

# Helper function: count sig figs
def count_sig_figs(number: str) -> int:
    num = number.strip()
    if '.' in num:
        num = num.rstrip('0').rstrip('.')
    else:
        num = num.rstrip('0')
    num = num.lstrip('0')
    return len(num.replace('.', '')) if num else 0

# Sig fig formatting
def format_sig_figs(value, sig_figs):
    return f"{Decimal(str(value)):.{sig_figs}g}"

# Streamlit app
st.title("⚗️ Significant Figures Calculator")

num1 = st.text_input("Enter first number:")
num2 = st.text_input("Enter second number:")

operation = st.selectbox("Choose operation:", ["Add", "Subtract", "Multiply", "Divide"])

if st.button("Calculate"):
    try:
        x = float(num1)
        y = float(num2)
        if operation == "Add":
            result = x + y
        elif operation == "Subtract":
            result = x - y
        elif operation == "Multiply":
            result = x * y
        elif operation == "Divide":
            result = x / y

        sigs = min(count_sig_figs(num1), count_sig_figs(num2))
        st.success(f"Result: {format_sig_figs(result, sigs)} (with {sigs} sig figs)")
    except:
        st.error("❌ Please enter valid numbers")
