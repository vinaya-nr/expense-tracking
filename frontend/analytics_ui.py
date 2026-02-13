import  streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://localhost:8000"

def analytics_tab():
    col1,col2 = st.columns(2)
    start_date = col1.date_input("start Date", datetime(2024,8,1))
    end_date = col2.date_input("start Date", datetime(2024, 9, 30))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d"),
        }

        response = requests.post(f"{API_URL}/analytics/", json=payload)
        response = response.json()

        data = {
            "Category": list(response.keys()),
            "Total":[response[category]["total"] for category in response],
            "Percentage":[response[category]["percentage"] for category in response],
        }
        df = pd.DataFrame(data)
        df_sorted = df.sort_values("Percentage", ascending=True)
        st.title("Expenses Analytics")
        st.bar_chart(data=df_sorted.set_index("Category")['Percentage'])

        df_sorted["Total"] = df_sorted["Total"].map("{:,.2f}".format)
        df_sorted["Percentage"] = df_sorted["Percentage"].map("{:,.2f}".format)
        st.table(df_sorted)
