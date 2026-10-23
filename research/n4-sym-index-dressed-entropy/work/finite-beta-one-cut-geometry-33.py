# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""Geometry and residual continuation of the new large-real-source branch."""

import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True

import numpy as np
from scipy.optimize import brentq, root, minimize
from numpy.polynomial.legendre import leggauss

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("branch33", HERE/"finite-beta-one-cut-continuation-33.py")
branch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(branch)
import finite_beta_full_source_critical_core as full
import finite_beta_scalar_critical_curve as scalar


def reduced(record):
    return {k:v for k,v in record.items() if k not in ["coefficient", "curve"]}


def mass_point(mass, b, density, initial=None):
    if mass <= 0:
        return b
    if mass >= 1:
        return -b
    t = np.arccos(1-2*mass)+0j if initial is None else initial
    for _ in range(45):
        value = scalar.mass_parameter(t, density)-mass
        slope = np.sin(t)**2*scalar.density_polynomial(t, density)/np.pi
        step = value/slope
        t -= step
        if abs(step) < 1e-13:
            break
    if abs(scalar.mass_parameter(t, density)-mass) > 1e-9:
        raise RuntimeError("Mass inversion failed in distance refinement")
    return b*np.cos(t)


def target_geometry(b, density):
    masses = np.linspace(.0001, .9999, 301)
    curve, _ = scalar.curve_at_mass(masses, b, density)
    difference = curve[:, None]-curve[None, :]
    targets = [("scalar pole", scalar.ALPHA+0j),
               ("vector zero", np.pi/5-1j*scalar.BETA)]
    results = []
    for name, pole in targets:
        loc = np.unravel_index(np.argmin(abs(difference-pole)), difference.shape)
        guess = [masses[loc[0]], masses[loc[1]]]
        def objective(x):
            z = mass_point(x[0], b, density)-mass_point(x[1], b, density)-pole
            return abs(z)**2
        answer = minimize(objective, guess, method="Nelder-Mead",
                          bounds=[(0,1),(0,1)], options={"xatol":1e-12,"fatol":1e-14,"maxiter":1000})
        candidates = [(answer.fun, answer.x.tolist())]
        for u in [0., 1.]:
            opt = minimize(lambda x: objective([u,x[0]]), [.5], method="Nelder-Mead",
                           bounds=[(0,1)],options={"xatol":1e-11,"fatol":1e-14})
            candidates.append((opt.fun,[u,float(opt.x[0])]))
            opt = minimize(lambda x: objective([x[0],u]), [.5], method="Nelder-Mead",
                           bounds=[(0,1)],options={"xatol":1e-11,"fatol":1e-14})
            candidates.append((opt.fun,[float(opt.x[0]),u]))
        value, where = min(candidates, key=lambda z:z[0])
        results.append({"divisor":name,"location":branch.pair(pole),
                        "refined_distance":float(np.sqrt(value)),"mass_pair":where})
    full_curve = np.r_[b,curve,-b]
    full_mass = np.r_[0.,masses,1.]
    homotopy = []
    for s in np.linspace(0,1,21):
        points = (1-s)*b*(1-2*full_mass)+s*full_curve
        dif = points[:,None]-points[None,:]
        homotopy.append({"parameter":float(s),
                         "sampled_scalar_pole_distance":float(np.min(abs(dif-scalar.ALPHA))),
                         "sampled_vector_zero_distance":float(np.min(abs(dif-(np.pi/5-1j*scalar.BETA))))})
    return {"refined_distance":results,"straight_to_mass_contour_homotopy":homotopy}


def curved_force(kernel,b,g,density,count):
    nodes,weights=leggauss(count)
    phi=(nodes+1)*np.pi/2
    mass=(phi-.5*np.sin(2*phi))/np.pi
    theta,_=scalar.curve_at_mass(mass,b,density)
    probes=np.linspace(.17,np.pi-.17,19)
    pmass=(probes-.5*np.sin(2*probes))/np.pi
    point,derivative=scalar.curve_at_mass(pmass,b,density)
    difference=point[:,None]-theta[None,:]
    alpha=scalar.ALPHA+1j*kernel.delta
    force=1/np.tan(difference/2)
    force-=.5/np.tan((difference+alpha)/2)+.5/np.tan((difference-alpha)/2)
    if kernel.bath:
        force+=kernel.bath*(1j*(kernel.product_derivative(1j*difference)-kernel.product_derivative(-1j*difference))
                          +2*kernel.head*np.sin(difference))
    integrand=force*(2*np.sin(phi)**2/np.pi)
    integrand-=2/(derivative[:,None]*(probes[:,None]-phi[None,:]))
    integral=integrand@(weights*np.pi/2)
    integral+=2/derivative*np.log(probes/(np.pi-probes))
    wanted=2*g*np.sin(point)
    return {"quadrature":count,"max_absolute_residual":float(max(abs(integral-wanted))),
            "relative_residual":float(max(abs(integral-wanted))/max(1.,max(abs(wanted))))}


def main():
    saved = json.loads((HERE/"finite-beta-one-cut-continuation-33.json").read_text())
    last = saved["target_refinement"][-1]
    b = complex(*last["endpoint"])
    g = complex(*last["g"])
    density = np.array([complex(*z) for z in last["coefficient"]])
    kernel = branch.Kernel()
    target = g
    actions = []
    for q in [128,256,512]:
        value, pieces = full.action(g,b,density,q)
        actions.append({"mass_quadrature":q,"conditional_real_action":value,
                        "outer_real_action":float(value-(g*g/kernel.head).real),**pieces})
    h=1e-5
    gp,ap,_=kernel.state(b+h,48)
    gm,am,_=kernel.state(b-h,48)
    dg=(gp-gm)/(2*h)
    dm=(scalar.first_moment(b+h,ap)-scalar.first_moment(b-h,am))/(2*h)
    response={"dm1_dg":branch.pair(dm/dg),
              "outer_residual_derivative":branch.pair(1-kernel.head*dm/dg)}
    def crossing(t):
        field=50*np.exp(t*np.log(target/50))
        nearest=min(saved["stages"],key=lambda r:abs(complex(*r["g"])-field))
        endpoint,*_=kernel.endpoint(field,complex(*nearest["endpoint"]),32)
        return -2*endpoint.imag-scalar.BETA
    t=brentq(crossing,.875,.9166666667,xtol=1e-11)
    gc=50*np.exp(t*np.log(target/50))
    bc,ac,cc,ec,_=kernel.endpoint(gc,.67-.405j,48)
    domain={"path_parameter":float(t),"g":branch.pair(gc),"endpoint":branch.pair(bc),
            "independent_force_residual":kernel.residual(bc,gc,ac),
            "meaning":"ordinary higher-mode Gaussian action boundary2|Imb|=beta; not a product singularity"}
    geometry=target_geometry(b,density)
    initial_residual=g-kernel.head*scalar.first_moment(b,density)
    approach=[]
    for s in [.1,.2,.3,.4,.5,.6,.7,.8,.85,.9,.925,.95,.975,.99]:
        wanted=(1-s)*initial_residual
        resolutions=[]
        for size in [32,48,64,96]:
            def fun(x):
                value,a,_=kernel.state(complex(*x),size)
                residual=value-kernel.head*scalar.first_moment(complex(*x),a)-wanted
                return [residual.real,residual.imag]
            answer=root(fun,[b.real,b.imag],tol=1e-10)
            b=complex(*answer.x)
            field,a,cond=kernel.state(b,size)
            force=kernel.residual(b,field,a)
            resolutions.append({"basis_size":size,"endpoint":branch.pair(b),"force_residual":force,
                                "residual_equation_error":float(np.linalg.norm(fun(answer.x)))})
            if force<1e-9 and np.linalg.norm(fun(answer.x))<1e-8:
                break
        row=branch.diagnose(kernel,field,b,a,cond,float(np.linalg.norm(fun(answer.x))),f"outer residual s={s}")
        row["residual_homotopy_parameter"]=s
        row["resolution"]=resolutions
        row["accepted"]=bool(force<1e-8 and "mass_curve_failure" not in row)
        if row["accepted"]:
            action,_=full.action(field,b,a,128)
            row["outer_real_action"]=float(action-(field*field/kernel.head).real)
        approach.append(row)
        print(json.dumps(reduced(row)),flush=True)
        nearest=row.get("nearest_product_divisor",[])
        if not row["accepted"] or (nearest and nearest[0]["sampled_distance"]<.03):
            row["stop_reason"]="predeclared safety threshold: force unresolved, mass inversion failed, or sampled product-divisor distance<.03"
            break
    final_action_resolution=[]
    if approach and approach[-1]["accepted"]:
        final=approach[-1]
        bf=complex(*final["endpoint"])
        gf=complex(*final["g"])
        af=np.array([complex(*z) for z in final["coefficient"]])
        for q in [128,256,512]:
            value,_=full.action(gf,bf,af,q)
            final_action_resolution.append({"mass_quadrature":q,
                "outer_real_action":float(value-(gf*gf/kernel.head).real)})
    target_curved_force=[curved_force(kernel,complex(*last["endpoint"]),target,density,n)
                        for n in [128,256,512]]
    final_curved_force=[curved_force(kernel,bf,gf,af,n) for n in [128,256,512]]
    near_wall_curve_resolution=[]
    for size in [64,96,128]:
        gs,ds,_=kernel.state(bf,size)
        near_wall_curve_resolution.append({
            "basis_size":size,"g":branch.pair(gs),
            "last_coefficient_modulus":float(abs(ds[-1])),
            "curved_force":[curved_force(kernel,bf,gs,ds,n) for n in [512,1024,2048]]})
    result={"status":"Floating-point geometry and conditional-branch continuation; no thimble or finite-rank theorem.",
            "target_action":actions,"target_response":response,"target_geometry":geometry,
            "ordinary_source_domain_crossing":domain,"initial_outer_residual":branch.pair(initial_residual),
            "outer_residual_homotopy":approach,
            "final_approach_action_resolution":final_action_resolution,
            "target_curved_force":target_curved_force,
            "final_approach_curved_force":final_curved_force,
            "near_wall_curve_resolution":near_wall_curve_resolution}
    destination=HERE/"finite-beta-one-cut-geometry-33.json"
    destination.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"saved":destination.name}),flush=True)


if __name__=="__main__":
    main()
