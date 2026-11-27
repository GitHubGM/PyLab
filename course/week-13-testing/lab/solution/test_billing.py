import pytest
from billing import invoice
from main import test_vectors as vectors


@pytest.mark.parametrize("units,expected", vectors())
def test_invoice(units, expected):
    assert invoice(units) == expected
