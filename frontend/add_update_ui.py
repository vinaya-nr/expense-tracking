import  streamlit as st
from datetime import datetime
import requests

API_URL = "http://localhost:8000"

def filter_expenses(expenses):
    """Remove zero-amount expenses"""
    return [e for e in expenses if e["amount"] > 0]


def build_payload(expenses):
    """Prepare payload for backend API"""
    return [
        {
            "amount": e["amount"],
            "category": e["category"],
            "notes": e["notes"]
        }
        for e in expenses
    ]

def add_update_tab():
    selected_date = st.date_input("Enter Date", datetime(2024, 8, 15), label_visibility="collapsed")
    response = requests.get(f"{API_URL}/expenses/{selected_date}")

    if response.status_code == 200:
        existing_expenses = response.json()
    else:
        st.error("Failed to retrieve expenses")
        existing_expenses = []

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

    with st.form(key=f"expense_form_{selected_date}"):
        col1, col2, col3 = st.columns(3)
        col1.text("Amount")
        col2.text("Category")
        col3.text("Notes")

        expenses = []
        for i in range(5):
            if i < len(existing_expenses):
                amount = existing_expenses[i]['amount']
                category = existing_expenses[i]["category"]
                notes = existing_expenses[i]["notes"]
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            col1, col2, col3 = st.columns(3)
            amount_input = col1.number_input(label="Amount", min_value=0.0, step=1.0, value=amount,
                                             key=f"amt_{selected_date}_{i}",
                                             label_visibility="collapsed")
            category_input = col2.selectbox(label="Category", options=categories, index=categories.index(category),
                                            key=f"cat_{selected_date}_{i}", label_visibility="collapsed")
            notes_input = col3.text_input(label="Notes", value=notes, key=f"note_{selected_date}_{i}",
                                          label_visibility="collapsed")

            expenses.append({
                'amount': amount_input,
                'category': category_input,
                'notes': notes_input,
            })

        submit_button = st.form_submit_button()
        if submit_button:
            filtered_expenses = filter_expenses(expenses)
            payload = build_payload(filtered_expenses)

            response = requests.post(f"{API_URL}/expenses/{selected_date}", json=payload)

            if response.status_code == 200:
                st.success("Expense updated successfully")
            else:
                st.error("Failed to Update expenses.")