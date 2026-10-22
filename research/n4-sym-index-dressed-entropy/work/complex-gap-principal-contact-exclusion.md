# Exclusion of both higher characters on the principal domain

Date: 2026-10-22. The actual opposite-pair matching problem has no point of either higher marked character anywhere in the principal modulus domain

$$
\mathcal D=\mathbb C\setminus\bigl((-\infty,0]\cup[1,\infty)\bigr).
\tag{1}
$$

This closes the previously finite but uncounted principal candidate set. The proof combines an exact holomorphic contact divisor, two explicit unbounded-tail estimates, one validated indented-contour count, and an explicit upper-infinity estimate from a saved contour vertex. Its computer-assisted portion uses outward Arb arithmetic with analytic Taylor-tail bounds. The assembled result awaits independent review; no additional review run is included here.

## Matching statement

Retain the canonical upper-stem convention of [the sheet-braid calculation](complex-gap-sheet-braid.md), and write

$$
\kappa=\frac1{4\pi^2},\qquad
\Delta_m(h)=-D_{\rm r}(m,h),\qquad C_m(h)=D_{\rm c}(m,h).
$$

The higher physical characters are

$$
\chi_1=(3,1,3),\qquad \chi_2=(3,1,2).
\tag{2}
$$

Equivalently, their union is the necessary matching system

$$
\boxed{
\Delta_m(h)^2=C_m(h)^2,\qquad
hC_m(h)^2=-\kappa.}
\tag{3}
$$

The second equation forces \(h\ne0\). The exact marked determinant identity assigns every solution of (3) to one of the two characters in (2).

**Theorem.** There is no \((m,h)\in\mathcal D\times\mathbb C\) satisfying (3).

The statement concerns the actual normalized connection and its specified marking. It does not replace them by an arbitrary solution of the scalar Painlevé equation.

## Actual contact divisor

Fix the \(\chi_2\) isomonodromic branch by its first lower negative-slit Sturm anchor. The [anchor certificate](complex-gap-boundary-anchor-ball.md) identifies that exact boundary point by strict interval signs, uniqueness, and a positive first-mode eigenfunction.

The [canonical-extension uniqueness theorem](complex-gap-canonical-extension.md) and [actual Painlevé contact construction](complex-gap-actual-pvi-contact.md) identify every \(\chi_2\) target with a contact on this one branch. In the strip coordinate

$$
w=\Log\frac{m}{1-m},\qquad |\operatorname{Im}w|<\pi,
\tag{4}
$$

the actual spinors satisfy

$$
a_w=mbu,\qquad b_w=(m-1)au,\qquad u_w=ab,
\qquad a^2=b^2+u^2.
\tag{5}
$$

At an ordinary contact, \(u=0\), \(a=\pm b\ne0\), and \(h=-a^2\). The [contact-divisor theorem](complex-gap-tau-contact-count.md) supplies a holomorphic function

$$
\mathcal F=\tau_{\rm iso}u
\tag{6}
$$

on the principal strip. Its zeros are precisely the true contacts, all simple. It is nonzero at canonical bundle jumps. Thus a contour count of (6) has no omitted bundle-jump correction.

## Complete covering of the strip

Let \(d=1/16\). Partition the principal strip using the two tails, the indented central body, and the two notches:

| Region | Actual \(\chi_2\) exclusion |
| --- | --- |
| \(\operatorname{Re}w\le-8\) | [Left-tail theorem](complex-gap-effective-left-tail.md): strict projective contraction from the real negative lip; no contact or bundle jump. |
| \(\operatorname{Re}w\ge8\) | [Right-tail theorem](complex-gap-effective-right-tail.md): invariant ratio disk with \(|u|>(531/2000)e^{4(\operatorname{Re}w-8)/25}\). |
| Central body outside the two notches | [Indented contour certificate](complex-gap-indented-count.md): corrected contact count exactly zero, with nonvanishing proved on the entire boundary. |
| Upper notch \(|\operatorname{Re}w|\le d\), \(\pi-d\le\operatorname{Im}w<\pi\) | [Upper-infinity theorem](complex-gap-effective-upper-infinity.md): angular and radial estimates give \(|u|>3/40\). |
| Lower notch \(|\operatorname{Re}w|\le d\), \(-\pi<\operatorname{Im}w\le-\pi+d\) | [Global short-match phase theorem](complex-gap-short-match-phase-exclusion.md): \(\chi_2\) is excluded throughout \(\operatorname{Im}m<0\). |

Here the central body is \(-8<\operatorname{Re}w<8\), \(|\operatorname{Im}w|<\pi\), with the two displayed notches removed. The finite parts of its boundary are included in the certified nonvanishing statement, so no seam is left between regions.

The lower-notch entry applies because

$$
\operatorname{Im}\frac{m}{1-m}
=\frac{\operatorname{Im}m}{|1-m|^2}.
$$

Hence the signs of \(\operatorname{Im}m\) and \(\operatorname{Im}w\) agree on the principal domain. These regions exhaust the strip, so (6) has no zero anywhere on it. This proves the theorem for \(\chi_2\).

The exact marked reflection exchanges \(\chi_1\) and \(\chi_2\) while conjugating \((m,h)\) and preserving \(\mathcal D\). A \(\chi_1\) target would therefore produce an excluded \(\chi_2\) target. This proves the theorem for both characters and establishes (3).

## Certificate input and logical scope

The new indented count uses 512-bit Arb arithmetic and Taylor degree eighty. Its single run has 1517 validated steps and encloses the integer contact count within

$$
\operatorname{Re}N_{\mathcal C}\in[\pm2.04\,10^{-37}],\qquad
\operatorname{Im}N_{\mathcal C}\in[\pm3.64\,10^{-41}].
\tag{7}
$$

It proves a contour-wide lower bound \(|u|>0.00138864505\). Continuous argument increments are enclosed on every full segment, so (7) does not rely on a sampled winding.

The right-tail theorem uses one separate 706-step transfer to a fixed boundary seed. The upper-infinity theorem uses only arithmetic on one saved vertex of the indented count, whose three certified inequalities are

$$
R<\frac1{10},\qquad
\max(|a+b|,|a-b|)<\frac7{25},\qquad
\left|u+\frac{3i}{20}\right|<\frac1{500}.
\tag{8}
$$

All subsequent tail and notch estimates are analytic inequalities. Neither the earlier floating grids nor an unbounded sequence of larger rectangle counts enters the proof.

The separate [logarithmic Fredholm realization](complex-gap-logarithmic-fredholm-collar.md) gives an additional lower-infinity result, and the [adjacent tau transform](complex-gap-contact-schlesinger-transform.md) identifies the contact function as another tau function. Neither is needed in the covering proof above. In particular the proof does not identify the lower scalar Fredholm germ with the braided upper-infinity continuation.

## Consequence for the remaining matching obstruction

The earlier qualitative compact reduction left a finite principal set of possible higher-character points. That set is now empty. Any deduction that required only absence of the two principal higher classes can therefore use the theorem above, together with the already established marking and winding reductions.

The theorem is an exclusion at the necessary canonical matching stage. It makes no separate claim about the normalization of a hypothetical solution, a different connection, or a different monodromy marking. Its force for the original saddle problem comes through the previously proved implication from that problem to the marked matching conditions.
