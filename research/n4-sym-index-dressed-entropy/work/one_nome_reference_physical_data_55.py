# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Full physical H, tau and S at a pure imaginary reference center.

Import reference_physical_blocks for Arb objects and analytic column data,
or reference_physical_data for serializable finite proposals and certified
input/complete-tail bounds. All modes 1,...,order are retained.
"""

import argparse
import json
import math
import os
from fractions import Fraction
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

from flint import acb, acb_mat, arb, ctx

U_NUMERATOR = [99448633,2154414,-10207616,901492,554717,-109245,-11785,
               4823,-590,209,7,-46,11,2,-2]


def to_arb(value):
    if isinstance(value,Fraction):
        return arb(value.numerator)/value.denominator
    return arb(value)


def upper(value):
    return math.nextafter(float(value.upper()),math.inf)


def lower(value):
    return math.nextafter(float(value.lower()),-math.inf)


def bounds(value):
    return [lower(value),upper(value)]


def complex_mid(value):
    return [float(value.real.mid()),float(value.imag.mid())]


def tail0(z,cutoff):
    assert z < 1
    return z**(cutoff+1)/(1-z)


def tail1(z,cutoff):
    assert z < 1
    nn = cutoff+1
    return z**nn*(nn/(1-z)+z/(1-z)**2)


def reference_physical_blocks(height,order=24,p_cutoff=220,source_cutoff=100,precision_bits=256):
    ctx.prec = precision_bits
    yy = to_arb(height)
    assert yy >= arb(43)/100 and yy <= arb(49)/100
    assert order >= 15
    tt = yy/((1+yy**2).sqrt()+1)
    dd = acb(0,tt)
    theta = arb(13)/10
    pp = acb(-theta/17,-5*arb.pi()/102).exp()
    qq = pp**50
    xx = acb(0,(-theta).exp())
    P,Q,X = abs(pp),abs(qq),abs(xx)
    sqrt_k = [arb(k).sqrt() for k in range(order+1)]
    phases = [acb(1),acb(0,1),acb(-1),acb(0,-1)]
    previous = [arb(1)]+[arb(0)]*order
    coefficient,nonvector_source,full_source = [],[],[]
    scalar = (1+tt**2).log()
    linear = [(-1)**k*dd**k/sqrt_k[k] for k in range(1,order+1)]
    for m in range(1,source_cutoff+1):
        row = [tt*previous[0]]
        for k in range(1,order+1):
            row.append(tt*row[k-1]+previous[k-1]+tt*previous[k])
        previous = row
        vv = [sqrt_k[k]*row[k]*phases[(m-k)%4] for k in range(1,order+1)]
        coefficient.append(vv)
        gm = 3*(xx**m-xx**(2*m))/((1-pp**m)*(1-qq**m))-qq**m/(1-qq**m)
        fm = gm-pp**m/(1-pp**m)
        nonvector_source.append(gm)
        full_source.append(fm)
        scalar += fm*dd**(2*m)/m
        for k in range(order):
            linear[k] += fm*dd**m*vv[k]/m
    columns = acb_mat([[coefficient[m][k] for m in range(source_cutoff)] for k in range(order)])
    weighted = acb_mat([[nonvector_source[m]*coefficient[m][k]/(m+1) for k in range(order)]
                        for m in range(source_cutoff)])
    kernel = columns*weighted
    binomial = [[math.comb(k-1,n-1) if n <= k else 0
                 for n in range(1,order+1)] for k in range(1,order+1)]
    factor_data = []
    for n in range(1,p_cutoff+1):
        factor = pp**n
        map_d = dd*(1-factor)/(1-factor*dd**2)
        map_t = factor*(1-dd**2)**2/(1-factor*dd**2)**2
        powers = [(-map_d)**k for k in range(order+1)]
        vv = acb_mat([[sqrt_k[k]*binomial[k-1][ell-1]*powers[k-ell] if ell <= k else 0
                       for ell in range(1,order+1)] for k in range(1,order+1)])
        weighted = acb_mat([[vv[k-1,ell-1]*map_t**ell/ell for k in range(1,order+1)]
                            for ell in range(1,order+1)])
        kernel -= vv*weighted
        factor_data.append((factor,map_d,map_t))

    t_upper = tt.upper()
    y_upper = yy.upper()
    image_radius = (1+y_upper**2).sqrt()
    image_outer = image_radius+y_upper
    start = source_cutoff+1

    def nonvector_tail(scale,moment=tail0):
        return (3*(moment(X*scale,source_cutoff)+moment(X**2*scale,source_cutoff))
                /((1-P**start)*(1-Q**start))
                +moment(Q*scale,source_cutoff)/(1-Q**start))

    def full_tail(scale,moment=tail0):
        return moment(P*scale,source_cutoff)/(1-P**start)+nonvector_tail(scale,moment)

    scalar_tail = full_tail(t_upper**2)/start
    linear_norm_tail = image_radius/image_outer*full_tail(t_upper*image_outer)
    linear_function_tail = (full_tail(t_upper*image_outer)+full_tail(t_upper**2))/start
    rem_operator_tail = (image_radius/image_outer)**2*nonvector_tail(image_outer**2,tail1)
    rem_column_tail = 2*image_radius/image_outer*nonvector_tail(image_outer**2)
    amax = P**(p_cutoff+1)
    omitted = amax/(1-P)
    db = t_upper*(1+amax)/(1-amax*t_upper**2)
    t_per_a = (1+t_upper**2)**2/(1-amax*t_upper**2)**2
    outer = db+amax*t_per_a/(1-db)
    assert outer < 1
    vector_operator_tail = omitted*t_per_a/((1-db**2)*(1-outer**2))
    vector_column_tail = [omitted*t_per_a/(1-db)*sqrt_k[k]*outer**(k-1)
                          for k in range(1,order+1)]
    uu = [arb(U_NUMERATOR[k])/10**8 if k < len(U_NUMERATOR) else arb(0)
          for k in range(order)]
    tails = {
        "scalar_absolute":scalar_tail,"linear_dirichlet_norm":linear_norm_tail,
        "linear_function_sup_circle":linear_function_tail,
        "operator_norm":vector_operator_tail+rem_operator_tail,
        "vector_operator_norm":vector_operator_tail,"nonvector_operator_norm":rem_operator_tail,
        "column_function_sup_circle":[value+rem_column_tail for value in vector_column_tail],
        "nonvector_column_function_norm":rem_column_tail,
        "vector_column_function_sup_circle":vector_column_tail,
    }
    return {"height":yy,"reference_t":tt,"center":dd,"p":pp,"q":qq,"xi":xx,
            "order":order,"p_cutoff":p_cutoff,"source_cutoff":source_cutoff,
            "scalar_complex":scalar,"linear_complex":linear,"kernel_complex":kernel,
            "nonvector_coefficient":coefficient,"nonvector_source":nonvector_source,
            "full_source":full_source,"p_factor_data":factor_data,"u":uu,"tails":tails,
            "linear_geometric_ratio":P*t_upper*image_outer,
            "nonvector_quadratic_geometric_ratio":X*image_outer**2}


def support_basis(height_ball,order=24,p_cutoff=220,source_cutoff=100,precision_bits=256):
    """Return (Arb physical block, retained analytic angular-jet callable).

    analytic_jet(theta) returns three rows for the ACTUAL derivatives 0,1,2:
      (w_derivative, tau_function_derivative, u_function_derivative,
       [H_column_k_derivative - (w**k/sqrt(k))_derivative for k=1,...,J]).

    There is no first-harmonic subtraction. Complete omitted-value tails
    remain in block['tails']; add them after the angular Taylor enclosure.
    In particular these jets are for the retained analytic head, not an
    assertion of differentiated bounds for omitted physical factors.
    """
    block = reference_physical_blocks(height_ball,order,p_cutoff,source_cutoff,precision_bits)
    dd = block["center"]
    sqrt_k = [arb(k).sqrt() for k in range(1,order+1)]
    coefficient = block["nonvector_coefficient"]
    gm, fm = block["nonvector_source"],block["full_source"]
    source_matrix = acb_mat(
        [[gm[m]*coefficient[m][k]/(m+1) for m in range(source_cutoff)] for k in range(order)]
        +[[fm[m]*dd**(m+1)/(m+1) for m in range(source_cutoff)]])
    source_matrix_conjugate = acb_mat([[source_matrix[i,m].conjugate() for m in range(source_cutoff)]
                                      for i in range(order+1)])
    center_power = [dd**m for m in range(source_cutoff+1)]
    factor_data = [(factor,map_d,map_t,[(-map_d)**k for k in range(order)])
                   for factor,map_d,map_t in block["p_factor_data"]]

    def analytic_jet(angle_ball):
        ww = acb(0,to_arb(angle_ball)).exp()
        wjet = [ww,acb(0,1)*ww,-ww]
        tau_jet = [acb(0) for _ in range(3)]
        hjet = [[acb(0) for _ in range(order)] for _ in range(3)]
        for conjugate in (False,True):
            center = dd.conjugate() if conjugate else dd
            denominator = 1+center*ww
            mapped = ww+center*(1-ww**2)/denominator
            mapped_first = (1-center**2)*wjet[1]/denominator**2
            mapped_second = ((1-center**2)
                             *(wjet[2]/denominator**2-2*center*wjet[1]**2/denominator**3))
            local_tau = [-denominator.log(),-center*wjet[1]/denominator,
                         -center*wjet[2]/denominator+(center*wjet[1]/denominator)**2]
            local_h = [[acb(0) for _ in range(order)] for _ in range(3)]
            for factor0,delta0,epsilon0,power0 in factor_data:
                factor = factor0.conjugate() if conjugate else factor0
                delta = delta0.conjugate() if conjugate else delta0
                epsilon = epsilon0.conjugate() if conjugate else epsilon0
                den = 1+delta*ww
                increment = epsilon*ww/den
                tmap = (factor*mapped-center)/(1-center*factor*mapped)
                first = epsilon*wjet[1]/den**2
                second = epsilon*(wjet[2]/den**2-2*delta*wjet[1]**2/den**3)
                tpower = [tmap**k for k in range(order+1)]
                qpower = [value.conjugate() if conjugate else value for value in power0]
                divided_power = {0:acb(0),1:acb(1)}

                def power_sum(k):
                    if k not in divided_power:
                        if k % 2 == 0:
                            half = k//2
                            divided_power[k] = power_sum(half)*(tpower[half]+qpower[half])
                        else:
                            divided_power[k] = tmap*power_sum(k-1)+qpower[k-1]
                    return divided_power[k]

                for k in range(1,order+1):
                    value = increment*power_sum(k)
                    value_first = k*tpower[k-1]*first
                    value_second = k*tpower[k-1]*second
                    if k >= 2:
                        value_second += k*(k-1)*tpower[k-2]*first**2
                    local_h[0][k-1] -= value/sqrt_k[k-1]
                    local_h[1][k-1] -= value_first/sqrt_k[k-1]
                    local_h[2][k-1] -= value_second/sqrt_k[k-1]
            differences = []
            for m in range(1,source_cutoff+1):
                constant = center_power[m].conjugate() if conjugate else center_power[m]
                power = mapped**m
                preceding = mapped**(m-1)
                first = m*preceding*mapped_first
                second = m*preceding*mapped_second
                if m >= 2:
                    second += m*(m-1)*mapped**(m-2)*mapped_first**2
                # Binary integer powers avoid the long complex-rectangle
                # dependency chain of a sequential power-difference jet.
                # This convergent source has no small p^n factor to preserve.
                differences.append([power-constant,first,second])
            matrix = source_matrix_conjugate if conjugate else source_matrix
            remainder = matrix*acb_mat(differences)
            for derivative in range(3):
                tau_jet[derivative] += (local_tau[derivative]+remainder[order,derivative])/2
                for k in range(order):
                    hjet[derivative][k] += (local_h[derivative][k]+remainder[k,derivative])/2
        ujet = [acb(0),acb(0),acb(0)]
        power = acb(1)
        for k in range(1,order+1):
            power *= ww
            monomial = [power,acb(0,k)*power,-k*k*power]
            for derivative in range(3):
                hjet[derivative][k-1] -= monomial[derivative]/sqrt_k[k-1]
                ujet[derivative] += block["u"][k-1]*monomial[derivative]/sqrt_k[k-1]
        return [(wjet[j],tau_jet[j],ujet[j],hjet[j]) for j in range(3)]

    return block,analytic_jet


def support_t_derivative(height_ball,order=24,p_cutoff=220,source_cutoff=100,precision_bits=256):
    """Return retained first t derivatives, with d=it and Y=2t/(1-t^2).

    Return (data, derivative), where data contains kernel_t_complex (J by J),
    scalar_t_complex, and derivative(angle) returns (tau_t, H_t_columns).
    The column functions have infinite output support. Differentiate the
    finite retained physical source/factor families exactly; add the original
    complete VALUE tails after applying the parameter Taylor bound. No bound
    for a derivative of an omitted physical tail is asserted or required.

    This is independent of support_basis, preserving that API and its cost.
    """
    halo = reference_physical_blocks(height_ball,order+1,p_cutoff,source_cutoff,precision_bits)
    dd, tt = halo["center"],halo["reference_t"]
    kernel = halo["kernel_complex"]
    coefficient = halo["nonvector_coefficient"]
    gm, fm = halo["nonvector_source"],halo["full_source"]
    sqrt_k = [arb(k).sqrt() for k in range(order+2)]
    generator_scale = acb(0,1)/(1+tt**2)
    kernel_t = acb_mat(order,order)
    for i in range(1,order+1):
        for j in range(1,order+1):
            value = sqrt_k[i]*sqrt_k[i+1]*kernel[i,j-1]
            value += sqrt_k[j]*sqrt_k[j+1]*kernel[i-1,j]
            if i > 1:
                value -= sqrt_k[i]*sqrt_k[i-1]*kernel[i-2,j-1]
            if j > 1:
                value -= sqrt_k[j]*sqrt_k[j-1]*kernel[i-1,j-2]
            kernel_t[i-1,j-1] = generator_scale*value
    scalar_t = 2*tt/(1+tt**2)
    for m in range(1,source_cutoff+1):
        scalar_t += acb(0,2)*fm[m-1]*dd**(2*m-1)
    source_matrix = acb_mat([[gm[m]*coefficient[m][k]/(m+1)
                             for m in range(source_cutoff)] for k in range(order+1)])
    source_matrix_conjugate = acb_mat([[source_matrix[i,m].conjugate()
                                      for m in range(source_cutoff)] for i in range(order+1)])
    center_power = [dd**m for m in range(source_cutoff+1)]
    factor_data = [(factor,delta,epsilon,[(-delta)**k for k in range(order+1)])
                   for factor,delta,epsilon in halo["p_factor_data"]]

    def derivative(angle_ball):
        ww = acb(0,to_arb(angle_ball)).exp()
        w_first = acb(0,1)*ww
        tau_t = acb(0)
        h_t = [acb(0) for _ in range(order)]
        for conjugate in (False,True):
            center = dd.conjugate() if conjugate else dd
            direction = acb(0,-1 if conjugate else 1)
            denominator = 1+center*ww
            mapped = ww+center*(1-ww**2)/denominator
            mapped_first = (1-center**2)*w_first/denominator**2
            mapped_center = (1-ww**2)/denominator**2
            raw_h = [[acb(0) for _ in range(order+1)] for _ in range(2)]
            for factor0,delta0,epsilon0,power0 in factor_data:
                factor = factor0.conjugate() if conjugate else factor0
                delta = delta0.conjugate() if conjugate else delta0
                epsilon = epsilon0.conjugate() if conjugate else epsilon0
                den = 1+delta*ww
                increment = epsilon*ww/den
                tmap = (factor*mapped-center)/(1-center*factor*mapped)
                first = epsilon*w_first/den**2
                tpower = [tmap**k for k in range(order+2)]
                qpower = [value.conjugate() if conjugate else value for value in power0]
                divided_power = {0:acb(0),1:acb(1)}

                def power_sum(k):
                    if k not in divided_power:
                        if k % 2 == 0:
                            half = k//2
                            divided_power[k] = power_sum(half)*(tpower[half]+qpower[half])
                        else:
                            divided_power[k] = tmap*power_sum(k-1)+qpower[k-1]
                    return divided_power[k]

                for k in range(1,order+2):
                    raw_h[0][k-1] -= increment*power_sum(k)/sqrt_k[k]
                    raw_h[1][k-1] -= k*tpower[k-1]*first/sqrt_k[k]
            differences = []
            local_tau_t = -ww/denominator
            for m in range(1,source_cutoff+1):
                constant = center_power[m].conjugate() if conjugate else center_power[m]
                preceding_center = (center_power[m-1].conjugate()
                                    if conjugate else center_power[m-1])
                source = fm[m-1].conjugate() if conjugate else fm[m-1]
                power, preceding = mapped**m,mapped**(m-1)
                differences.append([power-constant,m*preceding*mapped_first])
                local_tau_t += source*(preceding_center*(power-2*constant)
                                       +constant*preceding*mapped_center)
            matrix = source_matrix_conjugate if conjugate else source_matrix
            remainder = matrix*acb_mat(differences)
            for j in range(order+1):
                for angular_order in range(2):
                    raw_h[angular_order][j] += remainder[j,angular_order]
            tau_t += direction*local_tau_t/2
            for j in range(1,order+1):
                first_coefficient = kernel[0,j-1]
                if conjugate:
                    first_coefficient = first_coefficient.conjugate()
                value = (1-ww**2)*raw_h[1][j-1]/w_first-first_coefficient
                value += sqrt_k[j]*sqrt_k[j+1]*raw_h[0][j]
                if j > 1:
                    value -= sqrt_k[j]*sqrt_k[j-1]*raw_h[0][j-2]
                h_t[j-1] += direction*value/(2*(1+tt**2))
        return tau_t,h_t

    return {"height":halo["height"],"reference_t":tt,"center":dd,"order":order,
            "p_cutoff":p_cutoff,"source_cutoff":source_cutoff,
            "kernel_t_complex":kernel_t,"scalar_t_complex":scalar_t,
            "derivative_parameter":"t=Im(d), Y=2t/(1-t^2)",
            "scope":"Exact derivative of retained physical source/factor families; add complete value tails after Taylor enclosure."},derivative


def reference_physical_data(height,order=24,p_cutoff=220,source_cutoff=100,precision_bits=256):
    block = reference_physical_blocks(height,order,p_cutoff,source_cutoff,precision_bits)
    kernel,linear,scalar = block["kernel_complex"],block["linear_complex"],block["scalar_complex"]
    h = [[float(kernel[i,j].real.mid()) for j in range(order)] for i in range(order)]
    tau = [float(value.real.mid()) for value in linear]
    scalar_real = float(scalar.real.mid())
    matrix_error = sum((abs(kernel[i,j].real-arb(h[i][j]))**2
                        for i in range(order) for j in range(order)),arb(0)).sqrt()
    linear_error = sum((abs(value.real-arb(mid))**2 for value,mid in zip(linear,tau)),arb(0)).sqrt()
    scalar_error = abs(scalar.real-arb(scalar_real))
    u = [float(value) for value in block["u"]]
    stable = [[(1. if i == j else 0.)-h[i][j]+6*u[i]*u[j]
               for j in range(order)] for i in range(order)]
    u_error = sum((abs(value-arb(mid))**2 for value,mid in zip(block["u"],u)),arb(0)).sqrt()
    stable_error = sum((abs((arb(1) if i == j else arb(0))-kernel[i,j].real
                            +6*block["u"][i]*block["u"][j]-arb(stable[i][j]))**2
                        for i in range(order) for j in range(order)),arb(0)).sqrt()
    tail = block["tails"]
    return {
        "status":"Full imaginary-reference physical data with certified finite-input and complete-tail bounds",
        "reference_height_interval":bounds(block["height"]),
        "reference_center_imaginary_interval":bounds(block["reference_t"]),
        "order":order,"precision_bits":ctx.prec,"computation_thread_limit":1,
        "p_factor_cutoff":p_cutoff,"source_cutoff":source_cutoff,
        "H":h,"tau":tau,"scalar_real":scalar_real,"u":u,"A":stable,
        "B":0,"auxiliary_scalar_formula":"Re S(d)-abs(zeta)^2",
        "auxiliary_source_formula":"tau(d)+sqrt(6)*zeta*u",
        "finite_matrix_input_error":upper(matrix_error),
        "finite_A_input_error":upper(stable_error),
        "finite_u_input_error":upper(u_error),
        "finite_physical_operator_error":upper(tail["operator_norm"]),
        "finite_tau_input_error":upper(linear_error),
        "full_tau_dirichlet_tail":upper(tail["linear_dirichlet_norm"]),
        "finite_scalar_input_error":upper(scalar_error),
        "full_scalar_tail":upper(tail["scalar_absolute"]),
        "full_linear_function_tail":upper(tail["linear_function_sup_circle"]),
        "full_column_function_tail":[upper(value) for value in tail["column_function_sup_circle"]],
        "scalar_complete_interval":bounds(scalar.real+arb(0,tail["scalar_absolute"])),
        "linear_geometric_ratio_upper":upper(block["linear_geometric_ratio"]),
        "nonvector_quadratic_geometric_ratio_upper":upper(block["nonvector_quadratic_geometric_ratio"]),
        "full_uniform_stable_gap":"1/10 for Y in [43/100,49/100], from one_nome_middle_rank_one_certificate_55.json",
        "scope":"Every first and higher mode through order is retained. H is the finite block of the complete actual operator; omitted physical factors are norm-enclosed. Infinite output columns are provided analytically by reference_physical_blocks and their complete source tails, not by truncating H.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--height",default="47/100")
    parser.add_argument("--order",type=int,default=24)
    parser.add_argument("--p-cutoff",type=int,default=220)
    parser.add_argument("--source-cutoff",type=int,default=100)
    args = parser.parse_args()
    result = reference_physical_data(Fraction(args.height),args.order,args.p_cutoff,args.source_cutoff)
    name = "one_nome_reference_physical_data_55_y"+args.height.replace('/','d').replace('.','p')+"_j"+str(args.order)+".json"
    Path(__file__).with_name(name).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ["status","reference_height_interval","order",
                      "finite_physical_operator_error","full_tau_dirichlet_tail","full_scalar_tail"]},indent=2))
