from app.engines.math_engine import solve_math

def test_arithmetic():
    answer, _, verified = solve_math("2 + 3 * 4")
    assert "14" in answer
    assert verified

def test_equation():
    answer, _, _ = solve_math("x + 3 = 7")
    assert "4" in answer
