from forecasting.metrics import mae

def test_mae_perfect_forecast():
    assert mae([1, 2, 3], [1, 2, 3]) == 0.0

def test_mae_simple():
    assert mae([0, 0], [1, 3]) == 2.0