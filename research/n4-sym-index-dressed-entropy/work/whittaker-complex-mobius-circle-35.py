#!/usr/bin/env python3
"""Scalar certificate for an admissible global complex coherent contour.

Certifies strict invariance of a disk under both nomes and a fixed analytic
annulus for their conjugated Möbius maps. No saddle dominance is inferred.
"""
import json
import resource
import time
from pathlib import Path

from flint import arb, acb, ctx


def image_disk_bound(nomen, t, radius):
    u=t*t
    a=t*(nomen-1);b=nomen-u;c=1-u*nomen;d=t*(1-nomen)
    denominator=abs(c)**2-abs(d)**2*radius**2
    assert denominator.lower()>0
    center=(a*c.conjugate()-b*d.conjugate()*radius**2)/denominator
    image_radius=radius*abs(b*c-a*d)/denominator
    return abs(center)+image_radius


def certificate():
    started=time.monotonic();ctx.prec=256;ctx.threads=1
    p=acb(-arb(39)/510,-5*arb.pi()/102).exp()
    t=arb(4)/5*acb(0,-arb.pi()/32).exp()
    h=2*t.imag/(1-abs(t)**2)
    disk_radius=(1+h*h).sqrt()
    gap=disk_radius*(1-abs(p))-abs(h)*abs(1-p)
    assert gap.lower()>0
    t_clearance=disk_radius-abs(t-acb(0,h))
    assert t_clearance.lower()>0
    collar=arb('1.0001')
    image_p=image_disk_bound(p,t,collar)
    image_pbar=image_disk_bound(p.conjugate(),t,collar)
    image_max=image_p if image_p.upper()>image_pbar.upper() else image_pbar
    annular_gap=1/collar-image_max
    assert annular_gap.lower()>0
    assert abs(t).upper()<1/collar.upper()
    return {'nome':str(p),'coherent_parameter':str(t),
            'circle_center_imaginary_coordinate':str(h),'circle_radius':str(disk_radius),
            'nome_disk_inclusion_clearance':str(gap),'coherent_parameter_interior_clearance':str(t_clearance),
            'annular_radius':'1.0001','conjugated_p_disk_image_modulus_upper':str(image_p),
            'conjugated_pbar_disk_image_modulus_upper':str(image_pbar),
            'annular_pair_zero_clearance':str(annular_gap),
            'claim':'global contour isotopy and complete source/vector zero avoidance; no equilibrium or exterior-gap claim',
            'arb_bits':ctx.prec,'threads':ctx.threads,'elapsed_seconds':time.monotonic()-started,
            'max_rss_bytes_macos':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


if __name__=='__main__':
    result=certificate();Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
