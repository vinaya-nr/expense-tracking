from fastapi.testclient import TestClient
from unittest.mock import patch
from backend import server
from datetime import date

client = TestClient(server.app)
@patch('backend.db_helper.fetch_expenses_for_date')

def test_get_expenses_success(mock_fetch):
    mock_fetch.return_value = [
        {'amount': 50.0, 'category': 'Food', 'notes': 'Lunch'},
        {'amount': 20.0, 'category': 'Transport', 'notes': 'Bus fare'}
    ]
    response = client.get("/expenses/2024-08-15")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]['amount'] == 50.0
    assert data[1]['category'] == 'Transport'
@patch('backend.db_helper.fetch_expenses_for_date')

def test_get_expenses_failure(mock_fetch):
    mock_fetch.return_value = None
    response = client.get("/expenses/2024-08-15")
    assert response.status_code == 500
    assert response.json() == {"detail": "Failed to retrieve expenses from the database."}
@patch('backend.db_helper.delete_expenses_for_date')
@patch('backend.db_helper.insert_expense')

def test_add_or_update_expense(mock_insert, mock_delete):
    expenses = [
        {'amount': 50.0, 'category': 'Food', 'notes': 'Lunch'},
        {'amount': 20.0, 'category': 'Transport', 'notes': 'Bus fare'}
    ]
    response = client.post("/expenses/2024-08-15", json=expenses)
    assert response.status_code == 200
    assert response.json() == {"message": "Expenses updated successfully"}
    mock_delete.assert_called_once_with(date(2024, 8, 15))
    assert mock_insert.call_count == 2
@patch('backend.db_helper.fetch_expense_summary')

def test_get_analytics_success(mock_fetch):
    mock_fetch.return_value = [
        {'category': 'Food', 'total': 150.0},
        {'category': 'Transport', 'total': 50.0}
    ]
    response = client.post("/analytics/", json={"start_date": "2024-08-01", "end_date": "2024-08-31"})
    assert response.status_code == 200
    data = response.json()
    assert data['Food']['total'] == 150.0
    assert data['Food']['percentage'] == 75.0
    assert data['Transport']['total'] == 50.0
    assert data['Transport']['percentage'] == 25.0
@patch('backend.db_helper.fetch_expense_summary')

def test_get_analytics_failure(mock_fetch):
    mock_fetch.return_value = None
    response = client.post("/analytics/", json={"start_date": "2024-08-01", "end_date": "2024-08-31"})
    assert response.status_code == 500
    assert response.json() == {"detail": "Failed to retrieve expense summary from the database."}
@patch('backend.db_helper.fetch_monthly_expense_summary')

def test_get_monthly_summary_success(mock_fetch):
    mock_fetch.return_value = [
        {'expense_month': 8, 'month_name': 'August', 'total': 200.0},
        {'expense_month': 9, 'month_name': 'September', 'total': 300.0}
    ]
    response = client.get("/monthly_summary/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]['month_name'] == 'August'
    assert data[1]['total'] == 300.0
@patch('backend.db_helper.fetch_monthly_expense_summary')

def test_get_monthly_summary_failure(mock_fetch):
    mock_fetch.return_value = None
    response = client.get("/monthly_summary/")
    assert response.status_code == 500
    assert response.json() == {"detail": "Failed to retrieve monthly expense summary from the database."}