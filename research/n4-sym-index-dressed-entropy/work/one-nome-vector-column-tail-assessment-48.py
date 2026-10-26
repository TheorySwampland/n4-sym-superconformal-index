"""Uncertified scalar assessment of analytic fixed-column tail bounds.

No matrix, particle-rank calculation, or optimizer is used. Run with uv run.
The physical-factor sum is finite here with an explicit scalar remainder.
"""

import cmath
import json
import math
from pathlib import Path

theta = 1.3
p = cmath.exp(-theta/17-5j*math.pi/102)
xi = 1j*math.exp(-theta)
f1 = (3*xi-3*xi**2-p-p**50+2*p**51)/((1-p)*(1-p**50))
phase0 = -cmath.phase(1-f1)/2
radius = 0.7
height_cap = 0.49
phase = math.asin(math.sin(phase0)*(1-radius**2)
                  /math.sqrt((1-radius**2)**2+(2*radius*math.sin(phase0)/height_cap)**2))
c = radius*cmath.exp(1j*phase)
factor_cutoff = 220
maximum_column = 32
radius_samples = 96


def image(d, t, circle_radius):
    denominator = 1-abs(d)**2*circle_radius**2
    image_center = -d-circle_radius**2*t*d.conjugate()/denominator
    image_radius = circle_radius*abs(t)/denominator
    return abs(image_center), image_radius


def area_bound(center_modulus, image_radius, column, contour_radius, cutoff):
    # Exact area moment of the image disk, followed by the weighted tail bound.
    moment = 0.0
    for j in range(column):
        moment += (math.comb(column-1, j)**2*center_modulus**(2*(column-1-j))
                   *image_radius**(2*j+2)/(j+1))
    return contour_radius**(-cutoff-1)*math.sqrt(column*moment)


rows = []
maximum_d = (0.0, 0)
for cutoff in (128, 192):
    column_sums = [0.0]*maximum_column
    worst_factors = []
    for n in range(1, factor_cutoff+1):
        a = p**n
        d = c*(1-a)/(1-a*c*c)
        t = a*(1-c*c)**2/(1-a*c*c)**2
        if abs(d) > maximum_d[0]:
            maximum_d = (abs(d), n)
        upper_radius = min(3.0, (1-1e-6)/abs(d))
        best = [math.inf]*maximum_column
        for sample in range(radius_samples):
            contour_radius = math.exp(math.log(upper_radius)*(sample+1)/(radius_samples+1))
            image_center, image_radius = image(d, t, contour_radius)
            for column in range(1, maximum_column+1):
                bound = area_bound(image_center, image_radius, column, contour_radius, cutoff)
                best[column-1] = min(best[column-1], bound)
        for column in range(maximum_column):
            column_sums[column] += best[column]
        worst_factors.append((math.sqrt(sum(x*x for x in best[:24])), n))

    # Every remaining factor is bounded at the one fixed radius 1.1.
    a_max = abs(p)**(factor_cutoff+1)
    d_max = radius*(1+a_max)/(1-a_max*radius**2)
    t_per_a = (1+radius**2)**2/(1-a_max*radius**2)**2
    contour_radius = 1.1
    denominator = 1-contour_radius**2*d_max**2
    image_radius_per_a = contour_radius*t_per_a/denominator
    center_max = d_max+contour_radius**2*t_per_a*d_max*a_max/denominator
    outer_max = center_max+image_radius_per_a*a_max
    parameter_sum = a_max/(1-abs(p))
    omitted_columns = []
    for column in range(1, maximum_column+1):
        tail = (contour_radius**(-cutoff-1)*math.sqrt(column)*image_radius_per_a
                *outer_max**(column-1)*parameter_sum)
        omitted_columns.append(tail)
        column_sums[column-1] += tail
    rows.append({'row_cutoff':cutoff,
                 'column_tail_bound':column_sums,
                 'frobenius_tail_first_24':math.sqrt(sum(x*x for x in column_sums[:24])),
                 'frobenius_tail_first_32':math.sqrt(sum(x*x for x in column_sums)),
                 'omitted_physical_factor_frobenius_24':math.sqrt(sum(x*x for x in omitted_columns[:24])),
                 'largest_factor_contribution_24':sorted(worst_factors, reverse=True)[:8]})

result = {'status':'Uncertified scalar assessment of rigorous analytic formulas; no outward rounding.',
          'physical_radius':radius,'phase':phase,'center_real':c.real,'center_imaginary':c.imag,
          'circle_height':2*c.imag/(1-abs(c)**2),'factor_cutoff':factor_cutoff,
          'cauchy_radius_samples':radius_samples,'maximum_d_modulus_and_factor':maximum_d,
          'case':rows}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:value for key,value in result.items() if key!='case'},indent=2))
for row in rows:
    print(row['row_cutoff'],row['frobenius_tail_first_24'],row['frobenius_tail_first_32'],
          row['largest_factor_contribution_24'][:3],flush=True)
