#!/usr/bin/env python3
"""Exact integer row-transfer benchmark for the positive monomial feature Gram.

The scalar a_n are dyadic approximations; polynomial operations and every Gram
entry of that approximating kernel are exact. No norm of the original complex
Whittaker operator is claimed by this benchmark.
"""
import argparse
import json
import math
import resource
import time
from pathlib import Path
import mpmath as mp
import flint
from flint import fmpz_poly


def partitions(total, rank, ceiling=None):
    if rank == 0:
        if total == 0:
            yield ()
        return
    if ceiling is None:
        ceiling = total
    if rank == 1:
        if total <= ceiling:
            yield (total,)
        return
    for first in range(min(ceiling, total), (total + rank - 1)//rank - 1, -1):
        for rest in partitions(total-first, rank-1, first):
            yield (first,) + rest


def compositions(total, rank):
    if rank == 1:
        yield (total,)
    else:
        for first in range(total+1):
            for rest in compositions(total-first, rank-1):
                yield (first,) + rest


def activity(degree, bits):
    mp.mp.dps = math.ceil(bits*math.log10(2)) + 35
    p = mp.exp(-mp.mpf('3.9')/51 - 5j*mp.pi/102)
    alpha = [mp.mpf(0)] + [1/abs(1-p**m) for m in range(1,degree+1)]
    a = [mp.mpf(1)]
    for n in range(1,degree+1):
        a.append(mp.fsum(alpha[m]*a[n-m] for m in range(1,n+1))/n)
    scale = 1 << bits
    return [int(mp.nint(x*scale)) for x in a], scale


def certify_positive_log(b, scale):
    # alpha_n of log A are c_n / scale**n. This check is exact.
    powers = [scale**n for n in range(len(b))]
    c = [0]
    for n in range(1,len(b)):
        c.append(n*b[n]*powers[n-1] - sum(c[m]*b[n-m]*powers[n-m-1] for m in range(1,n)))
    return all(x > 0 for x in c[1:])


def quantization_certificate(degree, bits):
    """Rigorous kernel-metric comparison, independent of coefficient rounding."""
    b, scale = activity(degree,bits)
    powers = [scale**n for n in range(degree+1)]
    c = [0]
    for n in range(1,degree+1):
        c.append(n*b[n]*powers[n-1] - sum(c[m]*b[n-m]*powers[n-m-1] for m in range(1,n)))
    old_precision=flint.ctx.prec
    flint.ctx.prec=max(400,bits+160)
    p=flint.acb(-flint.arb(39)/510,-5*flint.arb.pi()/102).exp()
    epsilon=flint.arb(0)
    for m in range(1,degree+1):
        target=1/abs(1-p**m)
        approximate=flint.arb(c[m])/flint.arb(powers[m])
        error=abs((approximate/target).log())/m
        if error.upper()>epsilon.upper():
            epsilon=error
    result={'maximum_degree':degree,'dyadic_bits':bits,'arb_precision_bits':flint.ctx.prec,
            'positive_log_coefficients_exact':all(x>0 for x in c[1:]),
            'maximum_log_ratio_per_degree':str(epsilon),
            'norm_comparison_factor_minus_one':str((degree*epsilon).exp()-1),
            'explicit_bound_2_491e_minus_47':bool(epsilon.upper()<flint.arb('2.491e-47').lower())}
    flint.ctx.prec=old_precision
    return result


def positive_gram_integer(rank, degree, basis, a, digits):
    """Drop-in positive_gram API: return mpmath G and exact dyadic bit count.

    Input a is the arbitrary-precision scalar coefficient list, including a[0].
    The returned precision marker is quantization bits, not an Arb enclosure.
    """
    bits = math.ceil((digits+15)*math.log2(10))
    scale = 1 << bits
    b = [int(mp.nint(value*scale)) for value in a[:degree+1]]
    radix = degree+1
    powers = [radix**i for i in range(rank-1)]
    factors = {}
    for n in sorted({part for lam in basis for part in lam}):
        coef = [0]*(n*powers[-1]+1)
        for comp in compositions(n,rank):
            exponent = sum(comp[i]*powers[i] for i in range(rank-1))
            coef[exponent] = math.prod(b[k] for k in comp)
        factors[n] = fmpz_poly(coef)
    offset = [sum(mu[i]*powers[i] for i in range(rank-1)) for mu in basis]
    denominator = scale**(rank*rank)
    G = mp.matrix(len(basis))
    for i,lam in enumerate(basis):
        value = fmpz_poly([1])
        for part in lam:
            value *= factors[part]
        for j in range(i+1):
            G[i,j] = G[j,i] = mp.mpf(int(value[offset[j]]))/denominator
    return G, bits


def gram_case(rank, degree, bits, selected=False):
    started = time.monotonic()
    b, scale = activity(degree, bits)
    labels = list(partitions(degree, rank))
    radix = degree+1
    powers = [radix**i for i in range(rank-1)]
    if selected:
        candidates = [labels[0], labels[len(labels)//2], labels[-1]]
        chosen = list(dict.fromkeys(candidates))
    else:
        chosen = labels
    needed = sorted({part for lam in chosen for part in lam})
    factors = {}
    for n in needed:
        coeff = [0]*(n*powers[-1]+1)
        for comp in compositions(n, rank):
            exponent = sum(comp[i]*powers[i] for i in range(rank-1))
            coeff[exponent] = math.prod(b[k] for k in comp)
        factors[n] = fmpz_poly(coeff)
    offset = [sum(mu[i]*powers[i] for i in range(rank-1)) for mu in labels]
    rows = {}
    for lam in chosen:
        value = fmpz_poly([1])
        for part in lam:
            value *= factors[part]
        rows[lam] = [int(value[k]) for k in offset]
    symmetry = None
    if not selected:
        symmetry = all(rows[lam][j] == rows[mu][i] for i,lam in enumerate(labels) for j,mu in enumerate(labels))
    rank_two_check = None
    if rank == 2:
        rank_two_check = all(rows[lam][j] == sum(b[h]*b[lam[1]-h]*b[mu[1]-h]*b[degree-lam[1]-mu[1]+h]
                                               for h in range(min(lam[1],mu[1])+1))
                             for lam in chosen for j,mu in enumerate(labels))
    den = scale**(rank*rank)
    summaries = []
    for lam in chosen:
        if selected or lam in (labels[0],labels[-1]):
            values=rows[lam]
            summaries.append({'lambda':lam,'first_entry':mp.nstr(mp.mpf(values[0])/den,25),
                              'last_entry':mp.nstr(mp.mpf(values[-1])/den,25),
                              'max_numerator_bits':max(x.bit_length() for x in values)})
    return {'rank':rank,'degree':degree,'dimension':len(labels),'computed_row_count':len(chosen),
            'dyadic_bits':bits,'denominator_bits':den.bit_length(),
            'positive_log_coefficients_exact':certify_positive_log(b,scale),
            'symmetric_exact':symmetry,'rank_two_formula_exact':rank_two_check,
            'row_sample':summaries,'elapsed_seconds':time.monotonic()-started,
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    parser.add_argument('--bits',type=int,default=160)
    args=parser.parse_args()
    result={'scope':'Exact integer arithmetic for a dyadic positive kernel, with rigorous metric comparison to the target; no actual D_N norm certificate.',
            'quantization_certificate':quantization_certificate(100,args.bits),'case':[]}
    for rank,degree,selected in [(2,16,False),(3,20,False),(3,40,False),(4,20,False),(3,100,True),(4,40,True)]:
        case=gram_case(rank,degree,args.bits,selected)
        result['case'].append(case)
        args.output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(case),flush=True)
