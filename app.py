import streamlit as st

from Example.calculator2 import calculate

st.set_page_config(page_title="Calculator", page_icon="🧮", layout="centered")

OPERATIONS = {
    "+": "Addition",
    "-": "Subtraction",
    "*": "Multiplication",
    "/": "Division",
}

if "history" not in st.session_state:
    st.session_state.history = []

st.title("🧮 Calculator")
st.caption("Pick two numbers, choose an operation, and hit Calculate.")

with st.container(border=True):
    col1, col_op, col2 = st.columns([3, 2, 3])
    with col1:
        num1 = st.number_input("First number", value=0.0, format="%g")
    with col_op:
        operation = st.selectbox(
            "Operation",
            options=list(OPERATIONS),
            format_func=lambda op: f"{op}  {OPERATIONS[op]}",
        )
    with col2:
        num2 = st.number_input("Second number", value=0.0, format="%g")

    clicked = st.button("Calculate", type="primary", use_container_width=True)

if clicked:
    result = calculate(operation, num1, num2)

    # calculate() returns a string: "The result is: ..." on success,
    # or "Error: ..." / "Invalid operation" on failure.
    if isinstance(result, str) and not result.startswith("The result is"):
        st.error(result)
    else:
        message = result if isinstance(result, str) else f"The result is: {result}"
        value = message.split(":", 1)[1].strip()
        st.metric("Result", value)
        expression = f"{num1:g} {operation} {num2:g} = {value}"
        st.caption(expression)
        st.session_state.history.insert(0, expression)

if st.session_state.history:
    st.divider()
    header, clear = st.columns([4, 1])
    header.subheader("History")
    if clear.button("Clear", use_container_width=True):
        st.session_state.history = []
        st.rerun()
    for item in st.session_state.history[:10]:
        st.code(item, language=None)