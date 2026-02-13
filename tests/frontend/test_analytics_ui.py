import pytest
from unittest.mock import patch, MagicMock
from datetime import date

from frontend import analytics_ui

@patch("frontend.analytics_ui.requests.post")
@patch("frontend.analytics_ui.st")

def test_analytics_tab(mock_st, mock_post):

    # ------------------------
    # Mock streamlit inputs
    # ------------------------
    col1, col2 = MagicMock(), MagicMock()
    mock_st.columns.return_value = (col1, col2)

    col1.date_input.return_value = date(2024, 8, 1)
    col2.date_input.return_value = date(2024, 9, 30)

    mock_st.button.return_value = True

    # ------------------------
    # Mock API response
    # ------------------------
    fake_api_response = {
        "Food": {"total": 500, "percentage": 50},
        "Rent": {"total": 300, "percentage": 30},
        "Shopping": {"total": 200, "percentage": 20},
    }

    mock_post.return_value.json.return_value = fake_api_response

    # ------------------------
    # Execute UI function
    # ------------------------
    analytics_ui.analytics_tab()

    # ------------------------
    # Assertions
    # ------------------------

    mock_post.assert_called_once_with(
        "http://localhost:8000/analytics/",
        json={
            "start_date": "2024-08-01",
            "end_date": "2024-09-30",
        }
    )

    mock_st.bar_chart.assert_called_once()
    mock_st.table.assert_called_once()
    mock_st.title.assert_called_once_with("Expenses Analytics")




