# Finite counterterm from a nonlinear puncture coordinate

For the pole orders of the calculated four-point kernels, a holomorphic change of the local cutoff has a simple exact finite effect. Let

\[
K(z,\bar z)=\sum_{p,q\geq-2}C_{pq}z^p\bar z^q,
\qquad
w=z+a_2z^2+a_3z^3+O(z^4),
\tag{1}
\]

with a convergent Laurent expansion near the puncture and $d^2z=2\,d\Re z\,d\Im z$. Keep the density fixed, including its Jacobian when written in $w$. Replace only the hole $|z|<\epsilon$ by $|w(z)|<\epsilon$, leaving the outer region fixed. Then

\[
\boxed{\operatorname{FP}_{w}-\operatorname{FP}_{z}
=2\pi\left[a_2C_{-2,-1}+\bar a_2C_{-1,-2}\right].}
\tag{2}
\]

There is **no** $|a_2|^2C_{-2,-2}$ term and no dependence on $a_3$ at these pole orders. For a real density the result is $4\pi\Re(a_2C_{-2,-1})$.

All these finite changes vanish for the known full-source NSNS scalar matrix and RR scalar diagonal, at both massive punctures. Thus their missing finite local-action dictionary cannot be supplied by a nonlinear reshaping of the cutoff alone while holding this density and the linear coordinate scale fixed.

## Boundary derivation

Put $u=e^{i\theta}$ and write the boundary $|w|=\epsilon$ as $z=r_\epsilon(\theta)u$. Define

\[
A(\theta)=\Re(a_2u),
\qquad
B(\theta)=\Re(a_3u^2)+\frac12\left[|a_2|^2-A(\theta)^2\right].
\tag{3}
\]

The modulus of (1) gives

\[
|w|=r+Ar^2+Br^3+O(r^4),
\]

and inversion yields

\[
r_\epsilon=\epsilon-A\epsilon^2+(2A^2-B)\epsilon^3+O(\epsilon^4).
\tag{4}
\]

The difference of the two integration domains is a boundary layer of radial width $O(\epsilon^2)$. Every Laurent monomial with $p+q\geq-2$ contributes $o(1)$ to this difference. Since $p,q\geq-2$, only three monomials can produce a finite term: $|z|^{-4}$, $z^{-2}\bar z^{-1}$ and $z^{-1}\bar z^{-2}$.

For the leading double pole,

\[
\int_0^{2\pi}\!d\theta\,2\int_{r_\epsilon(\theta)}^{r_0}r^{-3}\,dr
=\int_0^{2\pi}\!\left[r_\epsilon^{-2}-r_0^{-2}\right]d\theta.
\]

Its inverse-radius expansion is

\[
r_\epsilon^{-2}
=\epsilon^{-2}+2A\epsilon^{-1}-A^2+2B+O(\epsilon),
\tag{5}
\]

where

\[
-A^2+2B=-\Re(a_2^2u^2)+2\Re(a_3u^2).
\tag{6}
\]

Both the $\epsilon^{-1}$ term and the finite term have zero angular mean. Equation (6) displays the exact cancellation of the possible $|a_2|^2$ constant. The leading power divergence is the same in the two normalized coordinates, and the double pole gives no finite difference.

For $z^{-2}\bar z^{-1}=r^{-3}u^{-1}$, the radial integral is instead $2u^{-1}(r_\epsilon^{-1}-r_0^{-1})$. Since

\[
r_\epsilon^{-1}=\epsilon^{-1}+A+O(\epsilon),
\]

its finite change is

\[
2\int_0^{2\pi}u^{-1}A\,d\theta=2\pi a_2.
\tag{7}
\]

The conjugate monomial gives $2\pi\bar a_2$. Equations (5)–(7) prove (2). Higher coordinate jets contribute only positive powers of $\epsilon$ under the stated Laurent bound.

## Jacobian and residue

The same cancellation is visible when the density is expressed in $w$. The inverse coordinate is

\[
z=w-a_2w^2+(2a_2^2-a_3)w^3+O(w^4).
\]

In particular,

\[
\begin{aligned}
z^{-2}dz&=\left[w^{-2}+(a_2^2-a_3)+O(w)\right]dw,\\
z^{-1}dz&=\left[w^{-1}-a_2+(3a_2^2-2a_3)w+O(w^2)\right]dw.
\end{aligned}
\tag{8}
\]

The first expression has no $w^{-1}$ term. Multiplying each holomorphic one-form by its antiholomorphic counterpart is precisely the transformation of $K(z(w))|dz/dw|^2$. It leaves the logarithmic coefficient $C_{-1,-1}$ unchanged. Dropping that Jacobian would not implement the cutoff change specified in (1).

The linear scale has been fixed to one. Its familiar logarithmic rescaling contribution is already part of the separate scale dictionary and is not included again in (2).

## Application to the full kernels

Use the recorded basis

\[
f(z)=(1,z^{-1},z^{-2},(z-1)^{-1})^{\mathsf T},
\qquad K=m^2 f(z)^{\mathsf T}M f(\bar z).
\tag{9}
\]

At zero, the only coefficients relevant to (2) are

\[
C^{(0)}_{-2,-1}=m^2M_{21},
\qquad C^{(0)}_{-1,-2}=m^2M_{12}.
\tag{10}
\]

At infinity use the local coordinate $u=1/z$ and retain the density Jacobian $|u|^{-4}$. The holomorphic density factors are

\[
f_i(1/u)u^{-2}
=\left(u^{-2},u^{-1},1,\frac{u^{-1}}{1-u}\right)_i.
\]

Therefore

\[
C^{(\infty)}_{-2,-1}=m^2(M_{01}+M_{03}),
\qquad
C^{(\infty)}_{-1,-2}=m^2(M_{10}+M_{30}).
\tag{11}
\]

For the [full RR diagonal](rr-full-diagonal-four-point.md), $M_{21}=M_{12}=0$, while $M_{01}+M_{03}=-2+2=0$. For the [full three-form diagonal](three-form-full-four-point.md), the corresponding sum is $-4+4=0$. For the $B$ diagonal it is $-21/8+21/8=0$. The full $44$ diagonal and $44$–$84$ cross entry have no relevant double-simple pole at either endpoint. Their transpose coefficients also vanish.

Consequently

\[
\boxed{\Delta\operatorname{FP}_{\rm nonlinear\ cutoff}
=0}
\tag{12}
\]

for every entry of the calculated full NSNS two-scalar matrix and the RR scalar diagonal, under independent holomorphic coordinate changes of the form (1) at the two massive punctures. The collision at one has at most a simple pole in each variable, so it also has zero finite change at fixed linear scale. The full $W$–$R$ kernel vanishes identically and needs no separate counterterm.

This cancellation is a property of the completed full-source kernels. An individual mixed-flux component can have nonzero $C_{-2,-1}$ and therefore need not obey (12).

## Scope and reproduction

The result concerns the change in an excision prescription for a fixed meromorphic density. It does not transform external off-shell string-field representatives, move PCOs, or specify the finite 1PI integration region. Those operations are separate entries of a complete string-field local-action dictionary. Equation (12) excludes this particular source of an additional finite constant; it does not infer that every finite dictionary term vanishes.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/nonlinear-puncture-counterterm.py`. It verifies the exact boundary coefficients and one-form expansion, then reads the existing full NSNS matrices as data and checks (10)–(11), together with the recorded RR matrix. The command exits with code zero. No previous four-point or Clifford contraction is rerun, and no known mass is used.
