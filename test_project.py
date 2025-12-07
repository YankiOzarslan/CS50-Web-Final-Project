# test_project.py
from project import kg_to_lb, lb_to_kg

# Test 1: Pozitif KG değerlerini test eder
def test_kg_to_lb_positive():
    """Tests conversion for standard positive KG inputs."""
    # 10 kg -> 22.05 lb
    assert kg_to_lb(10) == 22.05
    # 1 kg -> 2.20 lb
    assert kg_to_lb(1) == 2.20
    # Floating point test
    assert kg_to_lb(5.5) == 12.13

# Test 2: Sıfır ve Negatif KG değerlerini test eder (Uç Durum)
def test_kg_to_lb_zero_or_negative():
    """Tests edge cases: zero and negative inputs should return 0.0."""
    assert kg_to_lb(0) == 0.0
    assert kg_to_lb(-5) == 0.0

# Test 3: Pozitif LB değerlerini test eder
def test_lb_to_kg_positive():
    """Tests conversion for standard positive LB inputs."""
    # 10 lb -> 4.54 kg
    assert lb_to_kg(10) == 4.54
    # 50 lb -> 22.68 kg
    assert lb_to_kg(50) == 22.68
    # Zero test included for completeness
    assert lb_to_kg(0) == 0.0
