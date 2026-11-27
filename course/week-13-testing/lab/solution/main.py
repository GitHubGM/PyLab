def charge(units):
    from billing import invoice

    return invoice(units)


def test_vectors():
    return [[0, 0], [1, 7], [10, 25], [11, 26], [50, 65]]


if __name__ == "__main__":
    import pytest

    raise SystemExit(pytest.main(["-q", "--disable-warnings", "test_billing.py"]))
