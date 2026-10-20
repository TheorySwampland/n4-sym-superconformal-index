# Collision wave asymptotic and bounded spectral exclusion

Date: 2026-10-20. Near the collision \(m=0\), the complementary determinant has two explicit power-law waves with Gamma-function coefficients. Their target amplitude is exactly marginal on the negative-real slit: the leading target roots lie on its two lips, rather than in an interior sector. The asymptotic, the exact adjacent-pair identity, and [energy pinning](complex-gap-collision-energy-pinning.md) together exclude every bounded-\(h\) target sequence approaching zero from the principal domain. The same wave formula excludes bounded-\(h\) target escape to \(m=1\) directly.

The negative slit itself does contain an infinite sequence of target points approaching zero, as proved separately by [the boundary Sturm construction](complex-gap-negative-modulus-boundary-spectrum.md). The results here locate its logarithmic spacing and distinguish boundary accumulation from interior escape. They do not control simultaneous \(m\to0,1\) and \(|h|\to\infty\). At infinity, the separate [scale obstruction](complex-gap-infinite-modulus-scale.md) forces \(|h|>|1+\sqrt m|^2/64\), leaving spectral parameters of order \(|m|\) or larger. The derivation awaits independent review.

## Wave statement

Use the canonical determinant pair

$$
\Delta_m(h)=-D_{\rm r}(q,h),\qquad
C_m(h)=\Delta_{1-m}(-h),
\qquad
\kappa=\frac1{4\pi^2}.
\tag{1}
$$

Write \(\mathsf K(m)\) for the complete elliptic integral with **parameter** \(m\), and put \(h=g^2\). Define

$$
\boxed{
A(g)=\frac{\Gamma(1+2g)^2}{2\Gamma(1+g)^4}.
}
\tag{2}
$$

Fix a compact \(G\) in the \(g\)-plane disjoint from the resonance set \(2g\in\mathbb Z\), and fix a finite logarithmic strip \(|\operatorname{Im}\log m|\le B\). On the continuation from positive \(m\) in that strip,

$$
\boxed{
C_m(g^2)
=A(g)m^{-g}+A(-g)m^g
+O_{G,B}\!\left(
|m|^{1/2}\bigl(|m|^{-\operatorname{Re}g}
+|m|^{\operatorname{Re}g}\bigr)
\right).
}
\tag{3}
$$

The powers use the specified logarithm. The estimate is uniform as \(\operatorname{Re}\log m\to-\infty\). Only compact sets around nonresonant values are needed below. In particular, no assertion at a pole of an individual coefficient in (2) is made by this form of the expansion.

## Hyperbolic comparison on the long interval

Set

$$
\alpha=\frac{\pi}{2\mathsf K(m)},\qquad
Z=\alpha\mathsf K(1-m),\qquad Q=e^{-2Z}.
\tag{4}
$$

The elementary elliptic-integral expansion at the logarithmic endpoint gives

$$
\alpha=1+O(m),\qquad
2\mathsf K(1-m)=\log\frac{16}{m}
+O(m\log m),
\tag{5}
$$
$$
Q=\frac m{16}\bigl(1+O(m\log m)\bigr).
\tag{6}
$$

These estimates are uniform on bounded logarithmic strips. The logarithmic expansion is the parameter version of [DLMF §19.12](https://dlmf.nist.gov/19.12); its complementary modulus is \(\sqrt m\). Consequently \(\operatorname{Re}Z\to+\infty\), while \(\operatorname{Im}Z\) remains bounded.

The elliptic Dirac coefficient for parameter \(1-m\) is

$$
a(t)=\frac{\operatorname{dn}(t\mid1-m)}
{2\operatorname{sn}(t\mid1-m)}.
\tag{7}
$$

It has the useful exact partial-fraction representation

$$
\boxed{
\frac1\alpha a(s/\alpha)
=\frac12\sum_{j\in\mathbb Z}
(-1)^j\operatorname{csch}(s-2jZ).
}
\tag{8}
$$

To verify (8), both sides are meromorphic, change sign under \(s\mapsto s+2Z\) and \(s\mapsto s+i\pi\), and have the same poles and residues. The series converges normally off its poles when \(\operatorname{Re}Z>0\). The difference is an entire elliptic function, hence constant; either sign-changing translation makes that constant zero. The pole and half-period conventions are those of [DLMF §22.4](https://dlmf.nist.gov/22.4).

Write the right side as

$$
a_0(s)+b(s),\qquad a_0(s)=\frac1{2\sinh s}.
$$

On the segment from \(0\) to \(Z\), pairing the \(j\) and \(-j\) terms shows

$$
b(s)=O(Qs)\quad(s\to0),
\qquad
|b(s)|+|b'(s)|\le C_B|Q|e^{\operatorname{Re}s}
\quad(\operatorname{Re}s\ge1).
\tag{9}
$$

The bound on the short initial part follows from the same paired series and its derivative. Hence the two scaled partner potentials obey

$$
\left|
\left(\frac{a(s/\alpha)}{\alpha}\right)^2
\mp\frac{d}{ds}\frac{a(s/\alpha)}{\alpha}
-\left(a_0(s)^2\mp a_0'(s)\right)
\right|
\le C_B|Q|e^{\operatorname{Re}s}.
\tag{10}
$$

Their singular principal parts at zero agree. In particular the difference is bounded there, despite the individual inverse-square terms.

Put \(\lambda=g/\alpha\). The limiting partner equations are

$$
-f''+V_\pm^{(0)}(s)f=-\lambda^2f,
\qquad
V_\pm^{(0)}(s)=
\frac{1\pm2\cosh s}{4\sinh^2s}.
\tag{11}
$$

For the plus sign the normalized regular solution is \(s^{3/2}(1+o(1))\); for the minus sign it is \(s^{1/2}(1+o(1))\), with no logarithm.

The perturbation estimate needed here is elementary. On a fixed initial segment, the regular endpoint Volterra equation and (10) give an \(O(Q)\) change in the solution and derivative. Beyond that segment, a Jost basis for (11) bounds its Green kernel by

$$
|G(s,u)|+|\partial_sG(s,u)|
\le C_{G,B}
e^{|\operatorname{Re}\lambda|
(\operatorname{Re}s-\operatorname{Re}u)},
\qquad \operatorname{Re}s\ge\operatorname{Re}u\ge1.
\tag{12}
$$

The imaginary parts along the segment remain bounded and are absorbed in the constant. Variation of constants and an absolute Gronwall bound then show that, at \(s=Z\), the changes in either normalized solution and its derivative are bounded by

$$
C_{G,B}|Q|^{1/2}
e^{|\operatorname{Re}\lambda|\operatorname{Re}Z}.
\tag{13}
$$

Indeed, after dividing out the last exponential, the perturbing integral is bounded by
\(C|Q|\int_1^{\operatorname{Re}Z}e^u\,du=O(|Q|^{1/2})\).
This controls complex \(m\) and complex \(g\); no selfadjoint comparison is used.

## Exact half-line coefficient

The regular solutions of (11) can be written explicitly:

$$
\begin{aligned}
f_+^{(0)}(s;\lambda)
={}&2^{3/2}
\sinh^{3/2}(s/2)\cosh^{1/2}(s/2)\\
&\times{}_2F_1
\left(1-\lambda,1+\lambda;2;-\sinh^2(s/2)\right),\\
f_-^{(0)}(s;\lambda)
={}&2^{1/2}
\sinh^{1/2}(s/2)\cosh^{3/2}(s/2)\\
&\times{}_2F_1
\left(1-\lambda,1+\lambda;1;-\sinh^2(s/2)\right).
\end{aligned}
\tag{14}
$$

Substitution verifies the equations and the endpoint normalizations. The standard hypergeometric connection formula at infinity gives

$$
f_+^{(0)}(s;\lambda)
=L_+(\lambda)e^{\lambda s}
+L_-(\lambda)e^{-\lambda s}
+O_{G,B}\!\left(
e^{-\operatorname{Re}s}
e^{|\operatorname{Re}\lambda|\operatorname{Re}s}
\right),
\tag{15}
$$
$$
L_+(\lambda)=
2^{3/2-2\lambda}
\frac{\Gamma(2\lambda)}{\Gamma(1+\lambda)^2},
\qquad
L_-(\lambda)=L_+(-\lambda),
\tag{16}
$$
$$
f_-^{(0)}(s;\lambda)
=R_+(\lambda)e^{\lambda s}
+R_-(\lambda)e^{-\lambda s}
+O_{G,B}\!\left(
e^{-\operatorname{Re}s}
e^{|\operatorname{Re}\lambda|\operatorname{Re}s}
\right),
\tag{17}
$$
$$
R_+(\lambda)=\frac{\lambda}{2}L_+(\lambda),
\qquad
R_-(\lambda)=-\frac{\lambda}{2}L_-(\lambda).
\tag{18}
$$

The same estimates hold after differentiation. These coefficients follow by inserting \(1\mp\lambda\) into [DLMF 15.8.2](https://dlmf.nist.gov/15.8.E2); (18) also follows directly from the first-order factorization. The expansions continue along the right half-plane of \(s\), which contains the segments in the comparison above.

Let \(F_+\) and \(F_-\) denote the actual scaled regular solutions. Reflection about the elliptic midpoint changes the plus partner to the minus partner. The canonical Wronskian normalization proved in [the uniform Bessel note](complex-gap-uniform-bessel-growth.md#canonical-normalization) therefore reads

$$
C_m(g^2)
=-\frac1{4\alpha}
W_s\left(F_+(s),F_-(2Z-s)\right).
\tag{19}
$$

The factor \(1/\alpha\) comes from the endpoint powers \(t^{3/2}\), \(t^{1/2}\) and the derivative \(d/dt=\alpha\,d/ds\). Evaluating at \(s=Z\), and using (13), (15), and (17), gives

$$
\begin{aligned}
C_m(g^2)
={}&\frac{\lambda^2}{4\alpha}
\left[
L_+(\lambda)^2e^{2\lambda Z}
+L_-(\lambda)^2e^{-2\lambda Z}
\right]\\
&+O_{G,B}
\left(|Q|^{1/2-|\operatorname{Re}\lambda|}\right).
\end{aligned}
\tag{20}
$$

The mixed waves cancel in the Wronskian. Using
\(\Gamma(1+2\lambda)=2\lambda\Gamma(2\lambda)\), the leading expression is

$$
\frac1\alpha
\left[
A(\lambda)(16Q)^{-\lambda}
+A(-\lambda)(16Q)^\lambda
\right].
\tag{21}
$$

Finally, \(\lambda=g+O_G(m)\), and (5)–(6) replace \(\alpha,\lambda,16Q\) by \(1,g,m\). Their relative error is \(O_G(m\log m)\), which is smaller than the error retained in (3). This proves the wave statement.

## Bounded target branch at zero

The right determinant is regular at \(m=0\), with

$$
\Delta_0(g^2)=\frac{\sin(\pi g)}{\pi g}.
\tag{22}
$$

The two target equations imply

$$
g^2\Delta_m(g^2)^2=-\kappa.
\tag{23}
$$

Consequently, any target sequence with \(m\to0\) and bounded \(g\) must approach

$$
g=n\pm i\gamma,\qquad n\in\mathbb Z,
\qquad
\gamma=\frac{\operatorname{arsinh}(1/2)}{\pi}.
\tag{24}
$$

These are simple roots of (23) in the \(g\)-variable. Each therefore has a unique holomorphic continuation \(g=g_n(m)\) through \(m=0\).

If \(n\ne0\), one term in (3) dominates in modulus. Its coefficient is nonzero, and \(|C_m(g_n(m)^2)|\to\infty\). This contradicts
\(|C_m(g^2)|=1/(2\pi|g|)\).
The sign choice \(g\mapsto-g\) identifies the two remaining roots. Thus the only bounded target channel is the branch

$$
g(m)=i\gamma+O(m),\qquad
h(m)=g(m)^2=-\gamma^2+O(m).
\tag{25}
$$

This branch is the holomorphic continuation of the real negative branch used in the boundary Sturm construction and the energy-pinning note.

## Exact marginal amplitude

Write

$$
A(i\gamma)=|A(i\gamma)|e^{i\phi},
\qquad \phi\in\mathbb R\pmod{2\pi}.
$$

The Gamma reflection and recurrence identities give

$$
2|A(i\gamma)|
=\frac{\tanh(\pi\gamma)}{\pi\gamma}
=\frac1{\pi\gamma\sqrt5},
\tag{26}
$$

because \(\sinh(\pi\gamma)=1/2\). These standard Gamma identities are recorded in [DLMF §5.5](https://dlmf.nist.gov/5.5).

On the branch (25), (3) becomes, uniformly on each bounded logarithmic strip,

$$
\boxed{
\mathcal R(m):=-2\pi i\,g(m)C_m(g(m)^2)
=\frac2{\sqrt5}
\cos\!\left(\phi-\gamma\log m\right)
+O_B(|m|^{1/2}).
}
\tag{27}
$$

The replacement \(g(m)\mapsto i\gamma\) contributes only
\(O(m\log m)\). The remaining target condition is precisely

$$
\mathcal R(m)^2=1.
\tag{28}
$$

If \(|\arg m|\le\pi-\delta\), the leading term in (27) has modulus at most

$$
\frac2{\sqrt5}\cosh\!\bigl(\gamma(\pi-\delta)\bigr)<1.
\tag{29}
$$

Hence each fixed interior angular sector excludes bounded target escape to zero. The bound becomes exactly one at \(|\arg m|=\pi\):

$$
\frac2{\sqrt5}\cosh(\pi\gamma)=1.
\tag{30}
$$

This equality explains why a leading asymptotic alone cannot supply a uniform angular gap from the slit.

## Logarithmic cell and adjacent factor

Put \(w=\log m\). The leading equation from (27)–(28) is

$$
\frac45\cos^2(\phi-\gamma w)-1=0.
\tag{31}
$$

Its roots are

$$
w_{k,\pm}=\frac{\phi-k\pi}{\gamma}\pm i\pi,
\qquad k\in\mathbb Z.
\tag{32}
$$

They are simple; the modulus of the derivative of the left side of (31) there is \(2\gamma/\sqrt5\).
On a strip \(|\operatorname{Im}w|\le\pi+\varepsilon\), choose disjoint fixed small disks about these roots. Periodicity gives a uniform positive lower bound for the modulus of (31) outside the disks, within a closed period cell. The error in (27) tends uniformly to zero as \(\operatorname{Re}w\to-\infty\). Rouché's theorem therefore gives exactly one reduced target root in each sufficiently negative disk and no other roots in that part of the strip.

It remains to identify the matching factor of the root near the upper lip. Let \(\mu=-m\), so the upper continuation uses

$$
\log m=\log\mu+i\pi.
$$

On the branch (25), put

$$
R=D_{\rm r}=-\Delta_m,\qquad C=D_{\rm c},\qquad S=D_{\rm s}.
$$

The exact adjacent-pair identity and upper-lip jump from [the boundary construction](complex-gap-negative-modulus-boundary-spectrum.md) are

$$
h(C^2-R^2)=S(S+2\pi i hCR),
\tag{33}
$$
$$
C-C^*=2\pi iRS,
\qquad
C^*(\mu)=\overline{C(\overline\mu)}.
\tag{34}
$$

Here the star is reflection within the fixed upper-lip germ, with \(h=h(-\mu)\); \(R\) and \(S\) have real coefficients there. Formula (34) is an identity of holomorphic germs, not just a statement at real \(\mu\).

Set \(x=\phi-\gamma\log\mu\). Subtracting the two reflected expansions in (3), and using
\(R\to-1/(2\pi\gamma)\), gives

$$
\boxed{
S=-\frac{\sin x}{\pi\sqrt5}
+O(|\mu|^{1/2})
}
\tag{35}
$$

uniformly on a fixed small strip about \(\operatorname{Im}\log\mu=0\). At a prospective upper-lip target cell, \(x\to k\pi\). Thus \(S\to0\), whereas

$$
2\pi i hCR=-\frac{i}{2\pi}\frac CR
\longrightarrow \frac{i(-1)^k}{2\pi}\ne0.
\tag{36}
$$

The second factor in (33) is therefore nonzero throughout each sufficiently small target disk. Every target root there satisfies \(S=0\), the direct-interval Dirichlet condition. This identifies the upper-cell root as the matching factor used by energy pinning. Conjugation supplies the lower-cell statement.

## Interior exclusion and boundary spacing

The [energy-pinning theorem](complex-gap-collision-energy-pinning.md) excludes nonreal \(\mu\) satisfying \(S=0\) on (25) for sufficiently small \(|\mu|\). Equations (29), (32), and (36) cover all remaining angular directions: roots away from the lips are excluded by the strict amplitude bound, while roots near a lip have the pinned factor \(S=0\). The latter lie exactly on the slit and are outside the principal domain.

Therefore:

$$
\boxed{
\text{For every }H<\infty\text{ there is }\epsilon_H>0
\text{ such that no higher target has }
0<|m|<\epsilon_H,\quad |h|\le H,\quad m\in\mathcal D.
}
\tag{37}
$$

This is a bounded spectral statement. It does not turn the compact-\(m\) large-\(h\) theorem into a joint bound at the collision.

The same cell argument, now allowing the slit germs, shows that the negative-real boundary roots obey

$$
\log\mu_k=\frac{\phi-k\pi}{\gamma}+o(1)
\tag{38}
$$

up to an integer shift of the index and the choice of representative for \(\phi\). In particular, for the ordered boundary sequence of the Sturm construction,

$$
\boxed{
\frac{\mu_{n+1}}{\mu_n}
\longrightarrow
\exp\!\left(-\frac{\pi}{\gamma}\right)
=
\exp\!\left(-\frac{\pi^2}{\operatorname{arsinh}(1/2)}\right).
}
\tag{39}
$$

There is one root in each sufficiently small logarithmic cell on each lip. Its spectral parameter tends to \(-\gamma^2\). The upper and lower lip characters are respectively \((3,1,3)\) and \((3,1,2)\), with the orientation established in the companion boundary and pinning notes.

## Bounded target exclusion at one

Let \(\epsilon=1-m\to0\), and write \(h=-k^2\). At a bounded target sequence, the central condition and (22) imply

$$
k^2\Delta_\epsilon(k^2)^2=\kappa,
\qquad
\sin^2(\pi k)\longrightarrow\frac14.
\tag{40}
$$

After taking a subsequence and choosing the sign of \(k\), its limit is a positive real number in

$$
\{\,|n+1/6|,\ |n-1/6|:n\in\mathbb Z\,\}.
\tag{41}
$$

These values are nonzero and nonresonant for (3). Meanwhile

$$
\Delta_m(h)
=\Delta_{1-\epsilon}(-k^2)
=A(k)\epsilon^{-k}+A(-k)\epsilon^k
+o\!\left(|\epsilon|^{-\operatorname{Re}k}\right).
\tag{42}
$$

The coefficient \(A(k)\) is positive at the limiting \(k\), so the first term diverges in modulus, uniformly over the bounded principal argument of \(\epsilon\). This contradicts
\(|\Delta_m(h)|=1/(2\pi|k|)\).
Thus for every finite \(H\), a sufficiently small punctured neighborhood of \(m=1\) contains no higher target with \(|h|\le H\).

The remaining collision questions concern unbounded spectral parameters near zero or one, and the scales \(|h|>|1+\sqrt m|^2/64\) at infinity that survive the separate [scale obstruction](complex-gap-infinite-modulus-scale.md).
