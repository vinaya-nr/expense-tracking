from unittest.mock import patch, MagicMock
from datetime import date
from frontend import add_update_ui

@patch("frontend.add_update_ui.requests.get")
@patch("frontend.add_update_ui.requests.post")
@patch("frontend.add_update_ui.st")
def test_add_update_tab(mock_st, mock_post, mock_get):

    # ---- Mock date input ----
    mock_st.date_input.return_value = date(2024, 8, 15)

    # ---- Mock API ----
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [
        {"amount": 50.0, "category": "Food", "notes": "Lunch"},
        {"amount": 20.0, "category": "Shopping", "notes": "Bus fare"},
    ]

    mock_post.return_value.status_code = 200

    # ---- Create column mocks ----
    col1 = MagicMock()
    col2 = MagicMock()
    col3 = MagicMock()

    mock_st.columns.return_value = (col1, col2, col3)

    # ---- Mock form context ----
    mock_form = MagicMock()
    mock_form.__enter__.return_value = None
    mock_form.__exit__.return_value = None
    mock_st.form.return_value = mock_form

    # ---- Mock column inputs (THIS IS THE KEY FIX) ----
    col1.number_input.side_effect = [50.0, 20.0, 0, 0, 0]
    col2.selectbox.side_effect = ["Food", "Shopping", "Other", "Other", "Other"]
    col3.text_input.side_effect = ["Lunch", "Bus fare", "", "", ""]

    # ---- Mock submit ----
    mock_st.form_submit_button.return_value = True

    # ---- Execute ----
    add_update_ui.add_update_tab()

    # ---- Assertions ----
    mock_get.assert_called_once_with(
        "http://localhost:8000/expenses/2024-08-15"
    )

    mock_post.assert_called_once()