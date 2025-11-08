import pytest
from datetime import datetime, timedelta
from task.util.date_util import DateUtil

def test_get_next_week_date():
    current_date = datetime(2024, 6, 1)
    result = DateUtil.get_next_week_date(current_date)
    expected = current_date + timedelta(days=7)
    assert result == expected

def test_is_date_greater_true():
    date = datetime(2024, 6, 1)
    end_date = datetime(2024, 6, 10)
    assert DateUtil.is_date_greater(date, end_date) is True

def test_is_date_greater_false():
    date = datetime(2024, 6, 15)
    end_date = datetime(2024, 6, 10)
    assert DateUtil.is_date_greater(date, end_date) is False

def test_is_date_greater_equal():
    date = datetime(2024, 6, 10)
    end_date = datetime(2024, 6, 10)
    assert DateUtil.is_date_greater(date, end_date) is False

def test_week_list_single_week():
    initial_date = datetime(2024, 6, 1)
    end_date = datetime(2024, 6, 7)
    result = DateUtil.week_list(initial_date, end_date)
    assert result == [(initial_date, end_date)]

def test_week_list_multiple_weeks():
    initial_date = datetime(2024, 6, 1)
    end_date = datetime(2024, 6, 20)
    result = DateUtil.week_list(initial_date, end_date)
    expected = [
        (datetime(2024, 6, 1), datetime(2024, 6, 7)),
        (datetime(2024, 6, 8), datetime(2024, 6, 14)),
        (datetime(2024, 6, 15), datetime(2024, 6, 20)),
    ]
    assert result == expected

def test_week_list_initial_after_end():
    initial_date = datetime(2024, 6, 15)
    end_date = datetime(2024, 6, 10)
    result = DateUtil.week_list(initial_date, end_date)
    assert result == []