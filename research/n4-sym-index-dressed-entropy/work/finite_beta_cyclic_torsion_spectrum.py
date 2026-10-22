"""Compare the exact five-torsion spectrum with the original Fourier block.

Run with:
    uv run --with mpmath python <path-to-this-file>

This finite diagnostic checks conventions; the accompanying note proves the
formula by a divisor and residue calculation. It does not check the physical
positive-regulator comparison.
"""

import json

import mpmath as mp


def theta(z, nome):
    return mp.qp(z, nome) * mp.qp(nome / z, nome)


def logarithmic_theta_derivative(z, nome):
    result = mp.mpc(0)
    power = mp.mpc(1)
    for _ in range(150):
        result -= z * power / (1 - z * power)
        power *= nome
        result += (power / z) / (1 - power / z)
    return result


def main():
    mp.mp.dps = 40
    tau = -mp.mpf(1) / 10 + 1j / (2 * mp.sqrt(15))
    nome = mp.exp(2j * mp.pi * tau)
    flavor = mp.exp(-4j * mp.pi / 5)

    def kernel(z):
        ell = logarithmic_theta_derivative
        return (
            ell(flavor**2 * z, nome)
            + 2 * ell(z / flavor, nome)
            - ell(z / flavor**2, nome)
            - 2 * ell(flavor * z, nome)
        )

    output = []
    for size, slope in [(2, 0), (3, 0), (2, 1), (3, 1), (3, 2), (7, 3)]:
        sigma = tau + slope
        generator = mp.exp(2j * mp.pi * sigma / size)
        omega = mp.exp(2j * mp.pi / size)
        half_generator = mp.exp(1j * mp.pi * sigma / size)
        center = [1, half_generator, -half_generator]
        q = mp.exp(-2j * mp.pi / (5 * sigma))
        dual_nome = mp.exp(-2j * mp.pi / sigma)
        small_nome = q**size
        quotient_nome = small_nome**5
        constant = (
            small_nome
            * mp.qp(small_nome, small_nome) ** 5
            * mp.qp(quotient_nome, quotient_nome)
            * theta(small_nome, quotient_nome) ** 2
            / theta(small_nome**2, quotient_nome) ** 3
        )
        cache = {}

        def fourier(mode, z):
            key = (mode, str(z))
            if key not in cache:
                cache[key] = sum(
                    kernel(z * generator**index) * omega ** (-mode * index)
                    for index in range(size)
                )
            return cache[key]

        worst_error = mp.mpf(0)
        for mode in range(1, size):
            diagonal_shift = fourier(0, 1) - fourier(mode, 1)
            block = mp.matrix(3)
            for row in range(3):
                for column in range(3):
                    if row == column:
                        block[row, column] = diagonal_shift + sum(
                            fourier(0, center[row] / center[other])
                            for other in range(3)
                            if other != row
                        )
                    else:
                        block[row, column] = -fourier(
                            mode, center[row] / center[column]
                        )
            direct = mp.det(block) / 4
            prediction = (
                (size / sigma) ** 3
                * constant
                * theta(q**mode, small_nome) ** 5
                / theta(dual_nome**mode, quotient_nome)
            )
            worst_error = max(worst_error, abs(direct / prediction - 1))
        output.append(
            {
                "size": size,
                "slope": slope,
                "mode_count": size - 1,
                "maximum_relative_error": mp.nstr(worst_error, 8),
            }
        )
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
