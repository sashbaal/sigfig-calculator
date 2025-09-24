import streamlit as st

st.title("Sig Fig Calculator")

num1 = st.text_input("Number 1")
num2 = st.text_input("Number 2")
operation = st.selectbox("Operation", ["+", "-", "*", "/"])

def count_sig_figs(num_str):
    if "." in num_str:
        num_str = num_str.lstrip("0")
        return len(num_str.replace(".", ""))
    else:
        return len(num_str.rstrip("0"))

def round_sig_figs(num, sig_figs):
    return float(f"{num:.{sig_figs}g}")

if st.button("Calculate"):
    n1, n2 = float(num1), float(num2)
    if operation == "+":
        res = n1 + n2
        dec1 = len(num1.split(".")[1]) if "." in num1 else 0
        dec2 = len(num2.split(".")[1]) if "." in num2 else 0
        st.write(round(res, min(dec1, dec2)))
    elif operation == "-":
        res = n1 - n2
        dec1 = len(num1.split(".")[1]) if "." in num1 else 0
        dec2 = len(num2.split(".")[1]) if "." in num2 else 0
        st.write(round(res, min(dec1, dec2)))
    elif operation == "*":
        res = n1 * n2
        sig = min(count_sig_figs(num1), count_sig_figs(num2))
        st.write(round_sig_figs(res, sig))
    elif operation == "/":
        res = n1 / n2
        sig = min(count_sig_figs(num1), count_sig_figs(num2))
        st.write(round_sig_figs(res, sig))
