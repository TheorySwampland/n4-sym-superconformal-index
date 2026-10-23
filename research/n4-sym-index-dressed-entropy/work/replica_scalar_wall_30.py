"""Compute the inward scalar source for surplus r=1 using only stdlib."""
import math


def density(t: float, panels: int = 4000) -> float:
    """Composite Simpson integral of u/(exp(t*u)-1) on [0,1]."""
    def integrand(u: float) -> float:
        return 1.0 / t if u == 0 else u / math.expm1(t * u)

    total = integrand(0.0) + integrand(1.0)
    total += sum(
        (4 if k % 2 else 2) * integrand(k / panels)
        for k in range(1, panels)
    )
    return total / (3 * panels)


lo, hi = 0.01, 10.0
for _ in range(60):
    mid = (lo + hi) / 2
    if density(mid) > 1.0:
        lo = mid
    else:
        hi = mid
root = (lo + hi) / 2
print(f"t(1) = {root:.15f}")
print(f"r(t(1)) = {density(root):.15f}")

root_collar = root / 5
fermi_fugacity = math.expm1(root) ** 0.2
dilog = sum(math.exp(-root * k) / k**2 for k in range(1, 1001))
scalar_pressure = (math.pi**2 / 6 - dilog) / root
print(f"root collar c = {root_collar:.15f}")
print(f"Fermi fugacity = {fermi_fugacity:.15f}")
print(f"scalar vacuum rate = {scalar_pressure / 5 - root_collar / 2:.15f}")
