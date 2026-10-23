#!/usr/bin/env python3
"""Fixed-parameter finite-head refinement; no endpoint or parameter search."""
import importlib.util
import json
import resource
import time
from pathlib import Path

work = Path(__file__).parent
spec = importlib.util.spec_from_file_location("circle36", work / "whittaker-curved-circle-fredholm-36.py")
circle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(circle)
np = circle.np


def disk_supremum(q, s, r):
    A = q - s * s
    B = s * (q - 1)
    C = s * (1 - q)
    D = 1 - s * s * q
    denominator = abs(D) ** 2 - abs(C) ** 2 * r * r
    return (abs(B * D.conjugate() - A * C.conjugate() * r * r) + abs(A * D - B * C) * r) / denominator


def collar_diagnostic(kernel, a, h):
    """Explicit elementary collar bound, evaluated in float and not interval-certified."""
    b = h / (np.sqrt(1 + h * h) + 1)
    s = 1j * b
    # Start with a deliberately smaller collar than global disk separation allows.
    r = 1.00005
    qsup = disk_supremum(kernel.p, s, r)
    gap = 1 / r - qsup
    B = np.log(r) / a
    rho = B + np.sqrt(1 + B * B)
    A = (rho + 1 / rho) / 2
    denominator = 1 - b * b - 2 * abs(b) * np.cosh(a * B)
    derivative_bound = a * (1 + b * b) / denominator
    angular_height = abs(circle.chart(np.asarray([A]), a, h)[0][0].imag) + B * derivative_bound
    source_ratio = abs(kernel.t) * np.exp(angular_height)
    factor_bound = abs(1 - s * s) * gap / ((1 + abs(s) * qsup) * (r + abs(s)))
    # The same bound controls both ordered factors on the product collar.
    vector_bound = 2 * np.cosh(2 * angular_height) * kernel.P / ((1 - kernel.P) * factor_bound ** 2)
    regular_cot_bound = 1.0  # |a regcot(a(x-y))| < 1 for this small chart, by its convergent series.
    kernel_bound = regular_cot_bound + derivative_bound * vector_bound
    # This intentionally coarse universal Chebyshev estimate is a feasibility diagnostic.
    n = 128
    coefficient_tail_bound = 2 * kernel_bound * rho ** (-n) / (1 - 1 / rho)
    return {"status": "Elementary analytic bounds evaluated in ordinary floating point; no outward rounding.",
            "circle_annulus_radius": r, "nome_disk_supremum": float(qsup), "annulus_gap": float(gap),
            "bernstein_radius": float(rho), "angular_height_bound": float(angular_height),
            "source_ratio_bound": float(source_ratio), "ordered_vector_factor_lower_bound": float(factor_bound),
            "full_regular_kernel_upper_bound": float(kernel_bound),
            "unpreconditioned_Chebyshev_tail_after_degree_128": float(coefficient_tail_bound),
            "implication": "Positive analytic collar exists, but this conservative universal tail estimate cannot certify a finite Fredholm contraction."}


def main():
    started = time.monotonic()
    earlier = json.loads((work / "whittaker-curved-circle-pole-cleared-36.json").read_text())
    fixed = min(earlier["seeds"], key=lambda record: record["endpoint_residual"])
    a, h = fixed["a"], fixed["h"]
    kernel = circle.CompleteKernel()
    result = {"a": a, "h": h, "status": "Fixed-parameter refinement of a failed mass condition, not a root search.", "refinement": []}
    previous_density = None
    for size in (24, 40, 64):
        model = circle.CircleFredholm(kernel, size=size, projection_count=4 * size + 32, integration_count=160)
        endpoint, density, details, A = model.state(a, h)
        diagnostic = model.independent_diagnostic(a, h, density, integration_count=256, probe_count=4 * size + 65)
        record = {"size": size, "projection_count": model.projection_count,
                  "endpoint": circle.pair(endpoint), "endpoint_residual": float(abs(endpoint)),
                  "coefficient": list(map(circle.pair, density)), "independent_diagnostic": diagnostic, **details}
        if previous_density is not None:
            record["common_head_coefficient_l1_change"] = float(np.sum(abs(density[:len(previous_density)] - previous_density)))
        previous_density = density
        result["refinement"].append(record)
        print(json.dumps({k: v for k, v in record.items() if k not in ("coefficient", "tail")}), flush=True)
    result["analytic_collar"] = collar_diagnostic(kernel, a, h)
    result["elapsed_seconds"] = time.monotonic() - started
    result["max_rss_bytes_macos"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (work / "whittaker-curved-circle-refinement-36.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("analytic_collar", "elapsed_seconds", "max_rss_bytes_macos")}), flush=True)


if __name__ == "__main__":
    main()
