"""Exact sharp Holder envelope on the saved half-unit auxiliary squares.

Inputs are rational vertex upper bounds. The best diagonal minimizes the
four-vertex Holder expression pointwise; both resulting triangle maxima
are checked by exact rational arithmetic. No physical inequality is inferred
unless the supplied vertex values are certified upper bounds.
"""

from fractions import Fraction


def triangle_maximum(constant, linear_x, linear_y, vertices):
    vertices = [(Fraction(x), Fraction(y)) for x, y in vertices]
    candidates = list(vertices)
    for start, end in zip(vertices, vertices[1:] + vertices[:1]):
        vx, vy = end[0] - start[0], end[1] - start[1]
        norm = vx * vx + vy * vy
        parameter = (2 * (linear_x * vx + linear_y * vy)
                     - start[0] * vx - start[1] * vy) / norm
        parameter = min(Fraction(1), max(Fraction(0), parameter))
        candidates.append((start[0] + parameter * vx,
                           start[1] + parameter * vy))
    point = (2 * linear_x, 2 * linear_y)
    cross = [(end[0] - start[0]) * (point[1] - start[1])
             - (end[1] - start[1]) * (point[0] - start[0])
             for start, end in zip(vertices, vertices[1:] + vertices[:1])]
    if min(cross) >= 0 or max(cross) <= 0:
        candidates.append(point)
    return max((constant + linear_x * x + linear_y * y
                - (x * x + y * y) / 4, (x, y))
               for x, y in candidates)


def square_maximum(u00, u10, u01, u11):
    u00, u10, u01, u11 = map(Fraction, (u00, u10, u01, u11))
    ax = u10 - u00 + Fraction(1, 4)
    ay = u01 - u00 + Fraction(1, 4)
    mixed = u11 - u10 - u01 + u00
    if mixed >= 0:
        diagonal = '10-01'
        candidates = [
            triangle_maximum(u00, ax, ay, [(0, 0), (1, 0), (0, 1)]),
            triangle_maximum(u00 - mixed, ax + mixed, ay + mixed,
                             [(1, 0), (1, 1), (0, 1)]),
        ]
    else:
        diagonal = '00-11'
        candidates = [
            triangle_maximum(u00, ax + mixed, ay, [(0, 0), (0, 1), (1, 1)]),
            triangle_maximum(u00, ax, ay + mixed, [(0, 0), (1, 0), (1, 1)]),
        ]
    value, point = max(candidates)
    return {'upper': value, 'argmax': point, 'diagonal': diagonal}


def cover_maximum(upper, cells):
    output = []
    for cell in cells:
        indices = [tuple(int(value) for value in label.split(','))
                   for label in cell['vertex_label']]
        ix, iy = min(i for i, _ in indices), min(j for _, j in indices)
        labels = [f'{i},{j}' for i, j in
                  [(ix, iy), (ix + 1, iy), (ix, iy + 1), (ix + 1, iy + 1)]]
        record = square_maximum(*(upper[label] for label in labels))
        output.append({'lower_left': cell['lower_left'],
                       'vertex_label': labels, **record})
    return max(row['upper'] for row in output), output
