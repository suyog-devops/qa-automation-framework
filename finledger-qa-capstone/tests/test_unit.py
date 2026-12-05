import pytest

@pytest.mark.smoke
def test_currency_rounding():
    assert round(10.556, 2) == 10.56
