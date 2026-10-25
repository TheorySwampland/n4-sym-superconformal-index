# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Complete-force linear inverse certificate with endpoint as parameter.

One single-thread Arb operator calculation, with complete analytic input,
output, quadrature and Fourier tails. Physical modes are not discarded.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import time
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"

from flint import acb, acb_mat, arb, ctx

HERE = Path(__file__).parent
ctx.prec = 128
ctx.threads = 1
ii, pi = acb(0, 1), arb.pi()
beta, gamma = pi/arb(15).sqrt(), pi/5
alpha, bv = 2*gamma, gamma-ii*beta
p, q = (-beta-ii*gamma).exp(), (2*ii*gamma).exp()
v = p*q*q
c1 = (1-q)*(v-p)*(2-v-p)/(1-p)**2
b0 = acb(arb("0.8732287215143614"), arb("-0.6160069996394419"))
b1 = acb(arb("0.7444828430811031"), arb("-0.7302720623697617"))
direction = b1-b0
rho, rout, ry = arb("1.08"), arb("1.13"), arb("1.4")
BG, MR, YG, DISK = arb("1.076642"), arb(599), arb("1.673781"), arb("0.005")
POLES = [(alpha, -1), (-alpha, -1)] + [(n*bv, 2) for n in [-2,-1,1,2]]
FACTORS = [(p*q**r, e) for r,e in enumerate([2,-2,-2,2,0]) if r and e]
FACTORS += [(p*p*q**r,e) for r,e in enumerate([2,-3,-4,4,1]) if r and e]
FOURIER_CUT = 64
FOURIER = []
for m in range(1, FOURIER_CUT+1):
    w, z = q**(m%5), p**m
    if m%5:
        aa = (1-w)*(w*w-1)
        cm = aa*z**3*((4-2*w*w)+(w*w-3)*z)/(1-z)**2
        FOURIER.append((m, -2*cm))
    else:
        FOURIER.append((m, acb(0)))
RCOEF = [2*(-1)**n*arb.bernoulli(2*n)/math.factorial(2*n) for n in range(1,17)]


def rzero(z, derivative):
    if z.abs_upper() <= 1:
        value, deriv = acb(0), acb(0)
        zz = z*z
        for n in range(16,0,-1):
            value = value*zz+RCOEF[n-1]
            if derivative:
                deriv = deriv*zz+(2*n-1)*RCOEF[n-1]
        value *= z
        # 4 zeta(2n)/(2pi)^(2n), with zeta(2n)<2, bounds both tails.
        zabs = z.abs_upper()
        ratio = zabs*zabs/(2*pi)**2
        tail = 8*zabs**33/(2*pi)**34/(1-ratio)
        value += acb(arb(0,tail),arb(0,tail))
        if derivative:
            dtail = 8*zabs**32/(2*pi)**34*(33-31*ratio)/(1-ratio)**2
            deriv += acb(arb(0,dtail),arb(0,dtail))
        return value, deriv
    sine, cosine = (z/2).sin(), (z/2).cos()
    value = cosine/sine-2/z
    deriv = -1/(2*sine*sine)+2/(z*z) if derivative else acb(0)
    return value, deriv


def smooth(d, derivative=False):
    value, deriv = rzero(d, derivative)
    for shift in [alpha,-alpha]:
        a,b = rzero(d+shift, derivative)
        value -= a/2
        deriv -= b/2
    for n in [-2,-1,1,2]:
        a,b = rzero(d-n*bv, derivative)
        value += a
        deriv += b
    sine, cosine = d.sin(), d.cos()
    for a,e in FACTORS:
        den = 1-2*a*cosine+a*a
        value += 2*e*a*sine/den
        if derivative:
            deriv += 2*e*a*cosine/den-4*e*a*a*sine*sine/(den*den)
    sm, cm = acb(0), acb(1)
    for m,c in FOURIER:
        sm,cm = sm*cosine+cm*sine, cm*cosine-sm*sine
        if m%5:
            value += c*sm
            if derivative:
                deriv += m*c*cm
    value += 2*c1*sine
    if derivative:
        deriv += 2*c1*cosine
    return value, deriv


def l1(a):
    return sum((z.abs_upper() for z in a),arb(0))


def upper_max(values):
    out=arb(0)
    for z in values:
        out=out.max(z)
    return out.upper()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--center", default="0.5")
    parser.add_argument("--half-width", default="0.01")
    parser.add_argument("--padding", default="0.000001")
    parser.add_argument("--block", type=int, default=128)
    parser.add_argument("--fft", type=int, default=512)
    parser.add_argument("--output", type=int, default=192)
    parser.add_argument("--quadrature", type=int, default=160)
    parser.add_argument("--name", default="probe")
    parser.add_argument("--destination")
    args=parser.parse_args()
    geometry_path=HERE/"finite-beta-endpoint-tube-wide-39.json"
    geometry=json.loads(geometry_path.read_text())
    assert BG > arb(geometry["endpoint_absolute_upper"])
    assert MR > arb(geometry["smooth_majorant"])
    assert YG > arb(geometry["smooth_imaginary_span_upper"])
    assert geometry["endpoint_tube_radius"] == "0.005"
    start=time.monotonic()
    center,half,padding=arb(args.center),arb(args.half_width),arb(args.padding)
    assert center >= 0 and center <= 1 and half >= 0
    L,NX,J,NY=args.block,args.fft,args.output,args.quadrature
    assert L < J and 2*J < NX and NY > L
    bc=b0+center*direction
    rx=direction.real.abs_upper()*half+padding
    ri=direction.imag.abs_upper()*half+padding
    rectangle_radius=(rx*rx+ri*ri).sqrt().upper()
    assert rectangle_radius < DISK
    gap=(DISK-rectangle_radius).lower()
    bb=bc+acb(arb(0,rx),arb(0,ri))
    rplus,rminus=rho/rout,1/(rho*rout)
    alias_unit=2*J/rho*(rplus**(NX+1)/(1-rplus**NX)+rminus**(NX-(2*J-1))/(1-rminus**NX))
    tail_unit=(2/rout)*rplus**(2*J)/(1-rplus**2)
    norm_unit=(2/rout)/(1-rplus**2)
    fourier_ratio=p.abs_upper()**3*YG.exp()
    fourier_constant=8*(6+4*p.abs_upper())/(1-p.abs_upper())**2
    smooth_tail=fourier_constant*fourier_ratio**(FOURIER_CUT+1)/(1-fourier_ratio)
    majorant=[(5+BG*MR*(2*j+1)/4).upper() for j in range(L)]
    sample_error=[]
    for j in range(L):
        quad=BG*MR*(2*j+1)*ry**(2*j-2*NY)/(1-1/ry)
        trunc=BG*(2*j+1)*smooth_tail/4
        sample_error.append((quad+trunc).upper())
    nodes=[]
    bw=[]
    for k in range(1,NY+1):
        th=pi*k/(NY+1)
        nodes.append(th.cos())
        bw.append([acb(th.sin()*((2*j+1)*th).sin()/(NY+1)) for j in range(L)])
    basis=acb_mat(bw)
    smooth_center=[]
    smooth_derivative=[]
    cauchy_center=[]
    cauchy_derivative=[]
    source_center=[]
    source_derivative=[]
    print(json.dumps({"stage":"start","center":args.center,"half_width":args.half_width,
                      "block":L,"rectangle_radius":str(rectangle_radius),"derivative_cauchy_gap":str(gap)}),flush=True)
    for k in range(NX//2):
        w=rho*(ii*2*pi*k/NX).exp()
        x=(w+1/w)/2
        kc,kd=[acb(0) for _ in range(L)],[acb(0) for _ in range(L)]
        for pole,residue in POLES:
            for bend,output,derive in [(bc,kc,False),(bb,kd,True)]:
                z=x-pole/bend
                # Im(z) is uniformly separated from zero by the tube
                # certificate. This product avoids the artificial principal
                # square-root cut of z*z-1 inside an interval box.
                sr=(z-1).sqrt()*(z+1).sqrt()
                qq=1/(z+sr)
                assert qq.abs_upper() < 1, (k,pole)
                root=sr
                logder=-pole/(bend*bend*root)
                for j in range(L):
                    # Integer powering avoids interval wrapping from a long
                    # chain of repeated multiplication of the same box.
                    term=residue*qq**(2*j+1)/2
                    output[j] += (2*j+1)*term*logder if derive else term
        cauchy_center.append(kc)
        cauchy_derivative.append(kd)
        sc,sd=[],[]
        for y in nodes:
            h=x-y
            rv,_=smooth(bc*h)
            sc.append(bc*rv/2)
            rv,rd=smooth(bb*h,True)
            sd.append((rv+bb*h*rd)/2)
        smooth_center.append(sc)
        smooth_derivative.append(sd)
        source_center.append((bc*x).sin()/bc)
        source_derivative.append(x*(bb*x).cos()/bb-(bb*x).sin()/(bb*bb))
        if (k+1)%16 == 0:
            print(json.dumps({"stage":"sample","done":k+1,"total":NX//2,
                              "elapsed_seconds":round(time.monotonic()-start,2)}),flush=True)
    integ_c=acb_mat(smooth_center)*basis
    integ_d=acb_mat(smooth_derivative)*basis
    cs,ds=[],[]
    for j in range(L):
        cc=[cauchy_center[k][j]+integ_c[k,j] for k in range(NX//2)]
        dd=[cauchy_derivative[k][j]+integ_d[k,j] for k in range(NX//2)]
        cc += [-z for z in cc]
        dd += [-z for z in dd]
        ff,fd=acb.dft(cc),acb.dft(dd)
        cs.append([2*ff[2*i+1]/(NX*rho) for i in range(J)])
        ds.append([2*fd[2*i+1]/(NX*rho) for i in range(J)])
    source_center += [-z for z in source_center]
    source_derivative += [-z for z in source_derivative]
    ff,fd=acb.dft(source_center),acb.dft(source_derivative)
    source_c=[2*ff[2*i+1]/(NX*rho) for i in range(J)]
    source_d=[2*fd[2*i+1]/(NX*rho) for i in range(J)]
    columns=[source_c]+[[z/rho**(2*j) for z in cs[j]] for j in range(1,L)]
    derivatives=[source_d]+[[z/rho**(2*j) for z in ds[j]] for j in range(1,L)]
    block=acb_mat([[columns[j][i]+(1 if i == j and j else 0) for j in range(L)] for i in range(L)])
    central=acb_mat([[block[i,j].mid() for j in range(L)] for i in range(L)])
    preconditioner=central.inv()
    anorm=upper_max([sum((preconditioner[i,j].abs_upper() for i in range(L)),arb(0)) for j in range(L)]+[arb(1)])
    def prec(a):
        low=preconditioner*acb_mat([[z] for z in a[:L]])
        return [low[i,0] for i in range(L)]+a[L:]
    col_error=[arb("1.438")*(alias_unit+tail_unit)]
    col_error += [(majorant[j]*(alias_unit+tail_unit)+2*J*sample_error[j]/rho)/rho**(2*j) for j in range(1,L)]
    zcols,dcols=[],[]
    for j in range(L):
        col=columns[j].copy()
        if j:
            col[j]+=1
        defect=[-z for z in prec(col)]
        defect[j]+=1
        zcols.append(l1(defect)+anorm*col_error[j])
        computed=l1(prec(derivatives[j]))+anorm*col_error[j]/gap
        analytic=anorm*norm_unit*(arb("1.438") if j == 0 else majorant[j]/rho**(2*j))/gap
        dcols.append(computed.min(analytic).upper())
    tail_column=(5+BG*MR*(2*L+1)/4)/rho**(2*L)
    assert (2*L+3)/(arb(2*L+1)*rho*rho) < 1
    ztail=anorm*norm_unit*tail_column
    dtail=ztail/gap
    z0=upper_max(zcols+[ztail])
    derivative_norm=upper_max(dcols+[dtail])
    zbound=(z0+rectangle_radius*derivative_norm).upper()
    inverse_bound=anorm/(1-zbound) if zbound < 1 else arb("inf")
    # The finite-block solution is exact midpoint reference data, not asserted
    # to solve the infinite force. Its actual residual is bounded separately.
    rhs=[-2*z for z in cs[0]]
    rhs[0]-=2
    refmat=preconditioner*acb_mat([[z] for z in rhs[:L]])
    reference=[refmat[j,0].mid() for j in range(L)]
    residual=[-z for z in rhs]
    for j,z in enumerate(reference):
        for i in range(J):
            residual[i]+=z*columns[j][i]
        if j:
            residual[j]+=z
    rhs_error=2*(majorant[0]*(alias_unit+tail_unit)+2*J*sample_error[0]/rho)
    residual_error=rhs_error+sum((z.abs_upper()*e for z,e in zip(reference,col_error)),arb(0))
    ycenter=(l1(prec(residual))+anorm*residual_error).upper()
    correction=ycenter/(1-z0) if z0 < 1 else arb("inf")
    dref=[2*z for z in ds[0]]
    for j,z in enumerate(reference):
        for i in range(J):
            dref[i] += z*derivatives[j][i]
    drefnorm=(l1(prec(dref))+anorm*residual_error/gap).upper()
    yuniform=(ycenter+rectangle_radius*drefnorm).upper()
    uniform_correction=yuniform/(1-zbound) if zbound < 1 else arb("inf")
    density_norm_factor=upper_max([(2*j+1)/rho**(2*j) for j in range(1,33)])
    assert arb(67)/(65*rho*rho) < 1
    density_sup_error=uniform_correction*density_norm_factor
    aref=[acb(2)]+[reference[j]/rho**(2*j) for j in range(1,L)]
    density_derivative_bound=sum((a.abs_upper()*(2*j)*(2*j+1)*(2*j+2)/3 for j,a in enumerate(aref)),arb(0))
    real_min=None
    modulus_min=None
    grid=1024
    for k in range(grid+1):
        x=arb(k)/grid
        th=x.acos()
        av=aref[0]
        for j in range(1,L):
            uj=arb(2*j+1) if k == grid else ((2*j+1)*th).sin()/th.sin()
            av += aref[j]*uj
        real_min=av.real if real_min is None else real_min.min(av.real)
        modulus_min=av.abs_lower() if modulus_min is None else modulus_min.min(av.abs_lower())
    real_min=(real_min-density_derivative_bound/(2*grid)).lower()
    modulus_min=(modulus_min-density_derivative_bound/(2*grid)).lower()
    uniform_density_real_lower=(real_min-density_sup_error).lower()
    uniform_density_modulus_lower=(modulus_min-density_sup_error).lower()
    edge_ref=sum((a*(2*j+1) for j,a in enumerate(aref)),acb(0))
    gref=-reference[0]/(bc*bc)
    record={
        "status":"uniform endpoint linear inverse certified" if zbound < 1 else "uniform inverse test did not close",
        "precision_bits":ctx.prec,"threads":1,"center_parameter":args.center,"half_width_parameter":args.half_width,
        "geometry_sha256":hashlib.sha256(geometry_path.read_bytes()).hexdigest(),
        "padding":args.padding,"endpoint_center":str(bc),"endpoint_rectangle_radius":str(rectangle_radius),
        "derivative_cauchy_gap":str(gap),"block_size":L,"fft_size":NX,"output_size":J,"quadrature_size":NY,
        "coefficient_radius":str(rho),"outer_ellipse_radius":str(rout),"fourier_remainder_cutoff":FOURIER_CUT,
        "smooth_fourier_tail":str(smooth_tail),"preconditioner_norm":str(anorm),
        "point_defect":str(z0),"preconditioned_derivative_norm":str(derivative_norm),
        "uniform_defect":str(zbound),"uniform_inverse_norm":str(inverse_bound),
        "unrepresented_input_defect":str(ztail),"unrepresented_derivative_bound":str(dtail),
        "actual_center_residual_image":str(ycenter),"center_solution_correction_bound":str(correction),
        "reference_force_derivative_norm":str(drefnorm),"uniform_residual_image":str(yuniform),
        "uniform_solution_correction":str(uniform_correction),"density_sup_correction":str(density_sup_error),
        "density_coefficient_norm_factor":str(density_norm_factor),
        "reference_density_real_lower":str(real_min),"uniform_density_real_lower":str(uniform_density_real_lower),
        "reference_density_modulus_lower":str(modulus_min),"uniform_density_modulus_lower":str(uniform_density_modulus_lower),
        "uniform_edge_modulus_lower":str((edge_ref.abs_lower()-density_sup_error).lower()),
        "source_reference":str(gref),
        "reference_weighted_unknown":[str(z) for z in reference],
        "point_column_defect":[str(z) for z in zcols],"derivative_column_bound":[str(z) for z in dcols],
        "elapsed_seconds":round(time.monotonic()-start,2),"passed":bool(zbound < 1),
    }
    destination=Path(args.destination) if args.destination else HERE/f"finite-beta-linear-endpoint-{args.name}-39.json"
    destination.write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps({k:v for k,v in record.items() if k not in ["reference_weighted_unknown","point_column_defect","derivative_column_bound"]},indent=2),flush=True)


if __name__ == "__main__":
    main()
