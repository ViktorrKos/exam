import pytest
from app.months import days_in_month, MonthNotFoundError
from app.main import app


# Модульні тести
def test_31_days():
    assert days_in_month("січень") == 31

def test_30_days():
    assert days_in_month("квітень") == 30

def test_leap_february():
    assert days_in_month("лютий", 2024) == 29

def test_wrong_month_raises():
    with pytest.raises(MonthNotFoundError):
        days_in_month("абв")


# Функціональні тести (через HTTP)
def test_api_ok():
    r = app.test_client().get("/api/days?month=грудень")
    assert r.status_code == 200 and r.get_json()["days"] == 31

def test_api_wrong_month_404():
    r = app.test_client().get("/api/days?month=абв")
    assert r.status_code == 404