import pytest
from unittest.mock import patch, MagicMock
from backend import db_helper

@pytest.fixture
def mock_db_cursor():
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value =[]
    mock_connection = MagicMock()
    mock_connection.cursor.return_value = mock_cursor
    with patch('backend.db_helper.mysql.connector.connect', return_value=mock_connection):
     yield mock_cursor

def test_fetch_expenses_for_date(mock_db_cursor):
    mock_db_cursor.fetchall.return_value = [
        {'expense_date': '2024-08-15', 'amount': 50.0, 'category': 'Food', 'notes': 'Lunch'},
        {'expense_date': '2024-08-15', 'amount': 20.0, 'category': 'Transport', 'notes': 'Bus fare'}
    ]
    expenses = db_helper.fetch_expenses_for_date('2024-08-15')
    assert len(expenses) == 2
    assert expenses[0]['amount'] == 50.0
    assert expenses[1]['category'] == 'Transport'

def test_insert_expense(mock_db_cursor):
    db_helper.insert_expense('2024-08-15', 100.0, 'Rent', 'Monthly rent')
    mock_db_cursor.execute.assert_called_with(
        "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
        ('2024-08-15', 100.0, 'Rent', 'Monthly rent')
    )

def test_delete_expenses_for_date(mock_db_cursor):
    db_helper.delete_expenses_for_date('2024-08-15')
    mock_db_cursor.execute.assert_called_with(
        "DELETE FROM expenses WHERE expense_date = %s", ('2024-08-15',)
    )

def test_fetch_expense_summary(mock_db_cursor):
    mock_db_cursor.fetchall.return_value = [
        {'category': 'Food', 'total': 150.0},
        {'category': 'Transport', 'total': 50.0}
    ]
    summary = db_helper.fetch_expense_summary('2024-08-01', '2024-08-31')
    assert len(summary) == 2
    assert summary[0]['category'] == 'Food'
    assert summary[1]['total'] == 50.0

def test_fetch_monthly_expense_summary(mock_db_cursor):
    mock_db_cursor.fetchall.return_value = [
        {'month': '2024-08', 'total': 200.0},
        {'month': '2024-09', 'total': 300.0}
    ]
    monthly_summary = db_helper.fetch_monthly_expense_summary()
    assert len(monthly_summary) == 2
    assert monthly_summary[0]['month'] == '2024-08'
    assert monthly_summary[1]['total'] == 300.0