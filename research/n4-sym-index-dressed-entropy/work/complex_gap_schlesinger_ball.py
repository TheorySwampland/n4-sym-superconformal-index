# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Arb Taylor validation on one fixed rectangle of the actual Schlesinger branch.

Every step uses an analytic Picard disk and a Cauchy remainder.  No floating
point value is used to accept a step or to certify the final integer.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from flint import acb, arb, ctx


def load_ball(record):
    box = record["decimal_enclosure"]
    power = arb(10) ** int(box["power_of_ten"])
    return arb(int(box["midpoint_integer"]), int(box["radius_integer"])) * power


def show_real(value):
    return value.str(35)


def show_complex(value):
    return {"real": show_real(value.real), "imag": show_real(value.imag)}


def upper(value):
    return abs(value).upper()


def radius(value):
    return max(value.real.rad().upper(), value.imag.rad().upper())


def add_error(value, error):
    return value + acb(arb(0, error), arb(0, error))


def horner(coefficients, delta):
    value = acb(0)
    for coefficient in reversed(coefficients):
        value = value * delta + coefficient
    return value


def convolution(a, b, n):
    return sum((a[j] * b[n-j] for j in range(n+1)), acb(0))


class ValidatedFlow:
    def __init__(self, degree=80, max_steps=20000):
        self.degree = degree
        self.max_steps = max_steps
        self.steps = 0
        self.audit = []
        self.max_radius = arb(0)
        self.min_clearance = None
        self.min_disk_radius = arb(1)
        self.max_tail = arb(0)
        self.phase = arb(0)
        self.started = time.monotonic()

    def picard_disk(self, w, state):
        # The polydisk is centered at each exact state enclosed by state[:3].
        size = max(upper(value) for value in state[:3])
        variation = max(arb(1)/8, size/4)
        a, b, u = [upper(value) + variation for value in state[:3]]
        exponent = (-w).exp()
        e = upper(exponent)
        denominator = abs(1 + exponent).lower()
        disk = arb(1)/4
        for _ in range(80):
            gap = denominator - e * disk.expm1()
            if gap > 0:
                m_bound = 1/gap
                m1_bound = e * disk.exp()/gap
                field_bound = max(value.upper() for value in (m_bound*b*u, m1_bound*a*u, a*b))
                jacobian_bound = max(value.upper() for value in (m_bound*(b+u), m1_bound*(a+u), a+b))
                if disk*field_bound < variation/2 and disk*jacobian_bound < arb(1)/2:
                    tau_variation = disk * (a*a + m_bound*u*u)
                    return disk, variation, tau_variation
            disk /= 2
        raise ArithmeticError("Could not certify an analytic Picard disk")

    def coefficients(self, w, state):
        m = [1/(1+(-w).exp())]
        a, b, u, tau = [[value] for value in state]
        bu, au, ab, aa, uu = [], [], [], [], []
        for n in range(self.degree):
            bu.append(convolution(b,u,n))
            au.append(convolution(a,u,n))
            ab.append(convolution(a,b,n))
            aa.append(convolution(a,a,n))
            uu.append(convolution(u,u,n))
            ma = convolution(m,bu,n)
            mb = convolution(m,au,n)
            mt = convolution(m,uu,n)
            mn = (m[n]-convolution(m,m,n))/(n+1)
            a.append(ma/(n+1))
            b.append((mb-au[n])/(n+1))
            u.append(ab[n]/(n+1))
            tau.append((-aa[n]+mt)/(n+1))
            m.append(mn)
        return a,b,u,tau

    def step(self, w, end, state, count_phase):
        disk, variation, tau_variation = self.picard_disk(w,state)
        coefficients = self.coefficients(w,state)
        delta = end-w
        final_step = True
        # Dyadic bisection keeps the step selection independent of round-to-nearest.
        while not upper(delta) < disk/4:
            delta /= 2
            final_step = False
        if not final_step:
            delta = acb(delta.real.mid(),delta.imag.mid())
        for _ in range(80):
            ratio = upper(delta)/disk
            tail_factor = ratio**(self.degree+1)/(1-ratio)
            tail = variation*tail_factor
            if count_phase:
                movement = tail
                power = arb(1)
                for coefficient in coefficients[2][1:]:
                    power *= upper(delta)
                    movement += upper(coefficient)*power
                if not movement < abs(state[2]).lower()/2:
                    delta /= 2
                    delta = acb(delta.real.mid(),delta.imag.mid())
                    final_step = False
                    continue
            break
        else:
            raise ArithmeticError("Could not exclude a zero of u on a contour step")
        result = [add_error(horner(series,delta), tail if j < 3 else tau_variation*tail_factor)
                  for j,series in enumerate(coefficients)]
        next_w = end if final_step else w+delta
        if not all(value.is_finite() for value in result):
            raise ArithmeticError("Nonfinite Taylor ball")
        if count_phase:
            clearance = abs(state[2]).lower()-movement
            self.min_clearance = clearance if self.min_clearance is None else min(self.min_clearance,clearance)
            quotient = result[2]/state[2]
            if not quotient.real > 0:
                raise ArithmeticError("Endpoint quotient does not stay in the right half-plane")
            self.phase += quotient.arg()
        self.steps += 1
        self.max_radius = max(self.max_radius,*(radius(value) for value in result))
        self.min_disk_radius = min(self.min_disk_radius,disk)
        self.max_tail = max(self.max_tail,tail)
        if self.steps > self.max_steps:
            raise ArithmeticError("Step budget reached")
        if self.steps % 100 == 0 or final_step:
            item = {"step":self.steps,"w":show_complex(next_w),
                    "state_radius":show_real(max(radius(value) for value in result)),
                    "picard_radius":show_real(disk),"cauchy_tail":show_real(tail)}
            self.audit.append(item)
            print(json.dumps(item),flush=True)
        return next_w,result,final_step

    def segment(self, w, end, state, count_phase=False):
        while True:
            w,state,finished = self.step(w,end,state,count_phase)
            if finished:
                return w,state

    def summary(self):
        return {"steps":self.steps,"elapsed_seconds":time.monotonic()-self.started,
                "max_state_ball_radius":show_real(self.max_radius),
                "min_picard_disk_radius":show_real(self.min_disk_radius),
                "max_cauchy_tail":show_real(self.max_tail),
                "min_contour_u_clearance":None if self.min_clearance is None else show_real(self.min_clearance),
                "step_audit":self.audit}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--anchor",type=Path,default=Path(__file__).with_name("complex-gap-boundary-anchor-ball.json"))
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("complex-gap-schlesinger-ball-certificate.json"))
    parser.add_argument("--bits",type=int,default=512)
    parser.add_argument("--degree",type=int,default=80)
    parser.add_argument("--max-steps",type=int,default=20000)
    args=parser.parse_args()
    ctx.prec=args.bits
    source=json.loads(args.anchor.read_text())
    if source["status"] != "certified_anchor_enclosure":
        raise ArithmeticError("The input anchor is not certified")
    ell=load_ball(source["L"])
    r=load_ball(source["r"])
    w=acb(-ell,-arb.pi())
    state=[acb(r.sqrt()),acb(r.sqrt()),acb(0),acb(0)]
    flow=ValidatedFlow(args.degree,args.max_steps)
    result={"status":"validation_in_progress","anchor":str(args.anchor),
            "precision_bits":args.bits,"taylor_degree":args.degree,
            "rectangle_w":["-8","8","-3.05","3.05"],
            "method":"analytic Picard disk, Cauchy Taylor tail, Arb ball propagation"}
    corners=[acb(-8,arb("-3.05")),acb(8,arb("-3.05")),
             acb(8,arb("3.05")),acb(-8,arb("3.05"))]
    try:
        # Enter the principal strip before moving horizontally from the true lip anchor.
        for end in [acb(-ell,arb(-3)),acb(-8,-3),corners[0]]:
            w,state=flow.segment(w,end,state)
        initial=[value for value in state]
        for end in corners[1:]+corners[:1]:
            w,state=flow.segment(w,end,state,True)
        u_winding=flow.phase/(2*arb.pi())
        tau_count=(state[3]-initial[3])/acb(0,2*arb.pi())
        count=acb(u_winding)+tau_count
        if not (count.real > -arb(1)/2 and count.real < arb(1)/2 and count.imag.contains(0)):
            raise ArithmeticError(f"Final count does not isolate zero: {count}")
        result.update({"status":"certified_zero_contact_count","contact_count":0,
                       "count_enclosure":show_complex(count),"u_winding_enclosure":show_real(u_winding),
                       "tau_count_enclosure":show_complex(tau_count),
                       "closure_difference":[show_complex(state[j]-initial[j]) for j in range(3)],
                       "analytic_input":"The actual tau*u is holomorphic and its simple zeros are exactly the opposite-pair contacts."})
    except (ArithmeticError,ValueError,ZeroDivisionError) as error:
        result.update({"status":"validation_not_closed","obstruction":str(error),
                       "last_w":show_complex(w),"last_state":[show_complex(value) for value in state]})
    result.update(flow.summary())
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({key:result[key] for key in result if key != "step_audit"}),flush=True)


if __name__ == "__main__":
    main()
