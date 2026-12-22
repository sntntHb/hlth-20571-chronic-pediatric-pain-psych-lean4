import random
from fractions import Fraction
rng = random.Random(20571)
for _ in range(5000):
    C = Fraction(rng.randint(100, 5000), 1); d1 = Fraction(rng.randint(2, 20), 1); d0 = d1 + Fraction(rng.randint(1, 25), 1)
    assert C * d0 - C * d1 == C * (d0 - d1) > 0
    B = Fraction(rng.randint(1000, 10000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 150), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(3000, 30) - Fraction(3000, 150) == 80
print("HLTH-20571 VERIFY_ALL_PASS (5000 trials)")
