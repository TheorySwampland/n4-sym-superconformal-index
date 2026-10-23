# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify a full-kernel product contour through the saved critical-point boxes.

This performs no stationary solve. The existing local existence certificate
places each exact reflected critical point in the radius 1e-9 coordinate box.
The new calculation certifies a strict half-period contour clearance throughout
that box, by transporting the cyclic piecewise-linear interpolation of its
angular coordinates and radial heights.
"""

import json
from pathlib import Path

from flint import arb, ctx


def maximum(values):
    result = values[0]
    for value in values[1:]:
        result = result.max(value)
    return result


def minimum(values):
    result = values[0]
    for value in values[1:]:
        result = result.min(value)
    return result


def certify(record):
    rank = record["rank"]
    beta, gamma = arb.pi()/arb(15).sqrt(), arb.pi()/5
    period, delta, radius = 2*gamma, beta/rank**2, arb("1e-9")
    root = [(arb(x), arb(y)) for x, y in record["root"]]
    node = sorted(
        [(-gamma*x-beta*y, -beta*x+gamma*y) for x, y in root],
        key=lambda point: float(point[0].mid()),
    )
    angle, height = [p[0] for p in node], [p[1] for p in node]
    assert -gamma < angle[0]
    assert angle[-1] < gamma
    angle.append(angle[0]+period)
    height.append(height[0])
    gap = [angle[j+1]-angle[j] for j in range(rank)]
    assert all(g > 0 for g in gap)
    slope = [(height[j+1]-height[j])/gap[j] for j in range(rank)]
    lipschitz = maximum([abs(v) for v in slope]).upper()

    # The half-period difference is piecewise linear. Its breakpoints are
    # nodes and nodes-gamma; periodicity pairs their absolute values.
    difference, branch_record = [], []
    for i in range(rank):
        target = angle[i]+gamma
        wrapped = False
        if target > angle[-1]:
            target -= period
            wrapped = True
        else:
            assert target < angle[-1]
        candidates = [j for j in range(rank)
                      if angle[j] < target and target < angle[j+1]]
        assert len(candidates) == 1, "Undecided interpolation branch"
        j = candidates[0]
        shifted_height = height[j]+slope[j]*(target-angle[j])
        difference.append(abs(shifted_height-height[i]))
        branch_record.append({"node": i, "interval": j, "wrapped": wrapped})
    half_shift = maximum(difference).upper()

    angle_error = height_error = ((beta+gamma)*radius).upper()
    minimum_gap = minimum(gap).lower()
    assert minimum_gap > 2*angle_error
    graph_error = (height_error+lipschitz*angle_error).upper()
    robust_half_shift = (half_shift+2*graph_error).upper()
    permitted_half_shift = beta-delta/2
    clearance = (permitted_half_shift-robust_half_shift).lower()
    assert clearance > 0
    perturbed_lipschitz = maximum([
        (abs(height[j+1]-height[j])+2*height_error)/(gap[j]-2*angle_error)
        for j in range(rank)
    ]).upper()
    result = {
        "rank": rank,
        "precision_bits": ctx.prec,
        "critical_coordinate_radius": str(radius),
        "minimum_center_angular_gap_lower": str(minimum_gap),
        "angular_and_height_displacement_upper": str(angle_error),
        "center_lipschitz_upper": str(lipschitz),
        "perturbed_lipschitz_upper": str(perturbed_lipschitz),
        "center_half_period_difference_upper": str(half_shift),
        "uniform_graph_displacement_upper": str(graph_error),
        "robust_half_period_difference_upper": str(robust_half_shift),
        "permitted_half_period_difference": str(permitted_half_shift),
        "full_chiral_half_period_clearance_lower": str(clearance),
        "interpolation_branch": branch_record,
        "status": "Every reflected coordinate configuration in the stated box admits a fifth-periodic graph with a strict full-chiral half-period margin. In particular this applies to the already certified exact critical point.",
    }
    print(json.dumps({k: v for k, v in result.items()
                      if k != "interpolation_branch"}), flush=True)
    return result


def main():
    ctx.prec = 160
    base = Path(__file__).parent
    source_path = base/"finite_beta_triangular_stationary.json"
    source = json.loads(source_path.read_text(), parse_float=str)
    records = [certify(record) for record in source["record"]]
    output = {
        "scope": "Full-kernel product-contour clearance through existing critical-point enclosures at ranks 16, 32, and 64. No new critical-point solve, thimble coefficient, dominance estimate, or index lower bound.",
        "coordinate_source": source_path.name,
        "existence_source": "finite_beta_triangular_stationary_certificate.json",
        "record": records,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2)+"\n")


if __name__ == "__main__":
    main()
