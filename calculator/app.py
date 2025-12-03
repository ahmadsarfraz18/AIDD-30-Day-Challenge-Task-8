import streamlit as st

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b

st.title("Simple Streamlit Calculator")
st.write("Perform basic arithmetic operations.")

number1 = st.number_input("Enter first number", value=0.0)
number2 = st.number_input("Enter second number", value=0.0)

operation = st.selectbox("Select operation", ("Add", "Subtract", "Multiply", "Divide"))

calculate_button = st.button("Calculate")

result = None
if calculate_button:
    try:
        if operation == "Add":
            result = add(number1, number2)
        elif operation == "Subtract":
            result = subtract(number1, number2)
        elif operation == "Multiply":
            result = multiply(number1, number2)
        elif operation == "Divide":
            result = divide(number1, number2)
    except ValueError as e:
        st.error(f"Error: {e}")
        result = None

if result is not None:
    st.success(f"Result: {result}")
