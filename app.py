
import streamlit as st

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰"
)

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.title("💰 My Expense Tracker")
st.success("Welcome to your personal finance dashboard!")
st.write("Manage your daily expenses easily!")

st.subheader("Add New Expense")

with st.form("expense_form"):

    name = st.text_input("Expense Name")

    amount = st.number_input(
        "Amount (Rs.)",
        min_value=0.0,
        step=10.0
    )

    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Shopping", "Education", "Others"]
    )

    submit = st.form_submit_button("Add Expense")

    if submit:
        if name.strip() and amount > 0:
            st.session_state.expenses.append({
                "name": name,
                "amount": amount,
                "category": category
            })
            st.success("Expense added successfully!")
        else:
            st.warning("Enter expense name and amount.")

st.divider()

st.subheader("My Expense List")

total = 0

if st.session_state.expenses:

    for i, expense in enumerate(st.session_state.expenses):

        col1, col2, col3 = st.columns([3, 2, 1])

        with col1:
            st.write(expense["name"])

        with col2:
            st.write("Rs.", expense["amount"])

        with col3:
            if st.button("Delete", key=f"delete_{i}"):
                st.session_state.expenses.pop(i)
                st.rerun()

        total += expense["amount"]

    st.divider()

    st.metric("Total Expenses", f"Rs. {total:.2f}")
    st.metric(
    "Number of Expenses",
    len(st.session_state.expenses)
)

else:
    st.info("No expenses added yet.")
