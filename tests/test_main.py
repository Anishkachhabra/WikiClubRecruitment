import pytest
from stock.main import process_stock


def test_normal_products():
    products = [
        ("p001", 100.0, 2),
        ("p002", 50.0, 4),
    ]
    total, out_of_stock = process_stock(products)
    assert total == 100.0 * 2 + 50.0 * 4
    assert out_of_stock == []


def test_out_of_stock_items():
    products = [
        ("p001", 120.0, 0),
        ("p002", 80.0, 0),
    ]
    total, out_of_stock = process_stock(products)
    assert total == 0.0
    assert set(out_of_stock) == {"p001", "p002"}


def test_string_price():
    products = [
        ("p001", "99.99", 3),
    ]
    total, out_of_stock = process_stock(products)
    assert pytest.approx(total, 0.01) == 299.97  # float conversion worked
    assert out_of_stock == []


def test_negative_stock():
    products = [
        ("p001", 75.0, -5),   # treated as 0
    ]
    total, out_of_stock = process_stock(products)
    assert total == 0.0
    assert out_of_stock == ["p001"]


def test_invalid_price_type():
    products = [
        ("p001", None, 2),  # invalid price → treated as 0
    ]
    total, out_of_stock = process_stock(products)
    assert total == 0.0
    assert out_of_stock == []
