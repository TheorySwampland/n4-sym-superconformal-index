# Physical nonvanishing of every cyclic Fourier block

Date: 2026-10-22. At the actual balanced regulator, every nonzero Fourier block of every cyclic three-packet family is nonzero for all sufficiently large packet sizes, uniformly in the slope and character:

$$
\boxed{
c_{k,n}\!\left(\frac{\beta}{9k^2}\right)\ne0,
\qquad s\in\mathbb Z/k\mathbb Z,
\qquad 1\le n<k,
\qquad k\ge k_0.
}
\tag{1}
$$

The proof works on the fixed original CM elliptic curve. As a function of the flavor point, the exact resolved-base numerator is a nonzero elliptic function of pole degree \(O(k)\), defined over a division field of degree \(O(k^2)\). A zero at the actual flavor would therefore define that point over a field of degree \(O(k^3)\). The flavor and one of its CM endomorphism images generate \(\gg k^4\) torsion points, contradicting the CM torsion bound.

This is a qualitative uniform nonvanishing theorem. It gives no uniform lower bound for the modulus of a coefficient, no bound for its inverse, and no full determinant-product estimate in the remaining growing-cusp region. The new deduction awaits independent review.

## Physical point on the original curve

Let

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\Lambda=\mathbb Z+\mathbb Z\tau,\qquad
E_\tau=\mathbb C/\Lambda,
\qquad\beta=\frac\pi{\sqrt{15}}.
$$

The additive physical flavor is

$$
\alpha_k=-\frac25+\frac{i\beta}{36\pi k^2}
=-\frac25+\frac{\tau+1/10}{18k^2}
=\frac{u_k+10\tau}{M_k},
\tag{2}
$$
$$
\boxed{u_k=1-72k^2,\qquad M_k=180k^2.}
\tag{3}
$$

Its class \(P_k\) has exact order \(M_k\): \(u_k\) is odd and prime to five, so \(\gcd(M_k,u_k,10)=1\). The corresponding multiplicative flavor is exactly
\(a_k=e^{2\pi i\alpha_k}=e^{-4\pi i/5-\beta/(18k^2)}\).

The original curve has CM because

$$
75\tau^2+15\tau+2=0.
$$

Two convenient endomorphisms are

$$
\vartheta=5\sqrt{-15}=15+150\tau,
\qquad
T=\frac{1+\vartheta}{2}=8+75\tau.
\tag{4}
$$

They preserve \(\Lambda\). In its ordered basis \((1,\tau)\), their matrices are

$$
[\vartheta]=
\begin{pmatrix}15&-4\\150&-15\end{pmatrix},
\qquad
[T]=\begin{pmatrix}8&-2\\75&-7\end{pmatrix}.
\tag{5}
$$

In particular, \(T^2-T+94=0\), of discriminant \(-375\).

Choose once and for all an algebraic model \(E/K\) of \(E_\tau\), with \(K\) a number field over which all its CM endomorphisms are defined. Such a fixed choice exists by the algebraicity of the CM \(j\)-invariant and the CM endomorphisms. Enlarge \(K\) once if necessary; its degree is independent of every packet label. The same notation \(P_k\) will denote the corresponding torsion point on this model.

## A large endomorphism orbit

Equations (3)--(5) give the exact congruence

$$
\begin{aligned}
\vartheta(u_k+10\tau)
&=(15u_k-40)+(150u_k-150)\tau\\
&=(-25-1080k^2)-10800k^2\tau
\equiv-25\pmod{M_k\Lambda}.
\end{aligned}
$$

Thus

$$
\boxed{\vartheta P_k=-25/M_k\quad\text{on }E_\tau.}
\tag{6}
$$

Let \(G_k=\langle P_k,\vartheta P_k\rangle\). Projection to the \(\tau\) coordinate in \((M_k^{-1}\Lambda)/\Lambda\) maps \(P_k\) to \(10/M_k\), of order \(M_k/10\), and maps \(\vartheta P_k\) to zero. The latter point has order \(M_k/\gcd(M_k,25)\ge M_k/25\). Therefore

$$
\boxed{|G_k|\ge\frac{M_k^2}{250}=\frac{648}{5}k^4.}
\tag{7}
$$

If a number field \(L\) contains \(K\) and defines \(P_k\), it defines \(\vartheta P_k\) as well, because the endomorphism is already defined over \(K\). Hence every such \(L\) contains the entire torsion subgroup \(G_k\).

The size in (7), rather than the order of \(P_k\) alone, is the extra arithmetic input. An order of size \(k^2\) would not contradict a field-degree bound of size \(k^3\).

## Division-field degree

For each positive integer \(q\), the Galois action on \(E[q]\) commutes with the fixed matrix \([T]\), because \(T\) is defined over \(K\). Its centralizer in \(M_2(\mathbb Z/q\mathbb Z)\) has exactly \(q^2\) elements.

To see this directly, work first modulo a prime power. At an odd prime, the second basis vector and its image under \(T\) form a basis, since their determinant is \(2\). At the prime two, use the first basis vector: the corresponding determinant is \(75\). Thus \(T\) is a cyclic matrix over each prime-power ring. A commuting endomorphism is determined by the image of that cyclic vector and is of the form \(aI+bT\). There are exactly \(q^2\) choices after the Chinese remainder theorem. The invertible centralizer is a subset of this set.

Consequently

$$
\boxed{[K(E[q]):K]\le q^2.}
\tag{8}
$$

This also follows from the standard CM Cartan description, recorded explicitly in the proof of [Clark--Pollack, Theorem 7](https://www.pollack-math.net/truthaboutCM.pdf). The direct matrix argument above includes the primes dividing the conductor and does not assume that they are unramified.

Set

$$
F_k=K(E[12k]).
\tag{9}
$$

Then

$$
\boxed{[F_k:\mathbb Q]\le144[K:\mathbb Q]k^2.}
\tag{10}
$$

There is no extra cyclotomic-degree factor: the Weil pairing on the full \(12k\)-torsion shows that \(\mu_{12k}\), and hence every Fourier weight in \(\mu_k\), already belongs to \(F_k\).

## Algebraicity of the sampled kernel

Let the flavor variable \(\alpha\) range on the fixed curve \(E_\tau\). For additive \(z\), the physical logarithmic derivative has the form

$$
D_\alpha(z)
=\sum_{j\in\{-2,-1,1,2\}}d_jL(z+j\alpha),
\qquad
(d_{-2},d_{-1},d_1,d_2)=(-1,2,-2,1),
\tag{11}
$$

where \(L=(2\pi i)^{-1}\partial_z\log\theta_0(z;\tau)\). Both identities

$$
\sum_jd_j=0,\qquad \sum_jj d_j=0
\tag{12}
$$

are exact. They cancel the constant and linear terms in the relation between \(L\) and the Weierstrass zeta function. Thus

$$
D_\alpha(e\alpha+v)
=\frac1{2\pi i}\sum_jd_j\zeta_\Lambda(v+(e+j)\alpha)
\tag{13}
$$

for every integer \(e\). In particular this is an elliptic function of \(\alpha\), because the total zeta quasiperiod is proportional to \(\sum_jd_j(e+j)=0\).

Choose the analytic scaling \(z=\Omega\alpha\) that identifies \(E_\tau\) with the algebraic Weierstrass model, with its invariant differential normalized as \(dz\). Zeta scaling gives a single nonzero constant

$$
\gamma=\frac{\Omega}{2\pi i},
$$

independent of \(k,s,n,e,v\), such that

$$
G_{e,v}(P):=\gamma^{-1}D_\alpha(e\alpha+v)
\tag{14}
$$

has the following algebraic principal parts when \(v\in E[k]\setminus\{O\}\):

* A term with \(q=e+j\ne0\) can have simple poles only at \([q]P=-v\). These points lie in \(E[qk]\).
* Its principal-part coefficient in the local coordinate determined by the invariant differential is \(d_j/q\), a rational number.
* The point \(O\) is regular, and \(G_{e,v}(O)=0\), by \(\sum_jd_j=0\).

For \(-2\le e\le2\), all nonzero \(|q|\) are at most four. Hence every pole lies in \(E[12k]\), with its rational principal part defined over \(F_k\). The normalized function (14) is therefore in \(F_k(E)\). One can see the descent without assigning algebraicity to an individual zeta value: the Riemann--Roch linear system for these principal parts has coefficients in \(F_k\), and the value zero at \(O\) fixes the additive constant. Its unique complex solution consequently descends to \(F_k\).

This argument removes the potentially transcendental zeta constants before making a field-degree claim. Keeping a single unbalanced theta logarithmic derivative would not justify that claim.

The pole degrees are bounded by the sum of the squares of the multiplication indices:

$$
\begin{array}{c|ccc}
e&0&\pm1&\pm2\\\hline
\deg\operatorname{div}_\infty G_{e,v}
&\le10&\le14&\le26.
\end{array}
\tag{15}
$$

Coincident poles and cancellations only decrease these bounds.

## The actual numerator as a low-degree function

For a fixed cyclic subgroup, write

$$
h=\frac{\tau+s}{k}\in E_\tau,
\qquad \zeta_k=e^{2\pi i/k}.
$$

For \(1\le n<k\), define the rational functions on \(E/F_k\)

$$
\mathcal U_n(P)=
\sum_{\ell=1}^{k-1}G_{0,\ell h}(P)(1-\zeta_k^{-n\ell}),
$$
$$
\mathcal E_n(P)=
\sum_{\ell=1}^{k-1}
[G_{1,\ell h}(P)+G_{-1,\ell h}(P)]
(1-\zeta_k^{-n\ell}),
$$
$$
\mathcal V_n(P)=
\sum_{\ell=1}^{k-1}
[G_{2,\ell h}(P)+G_{-2,\ell h}(P)]
(1-\zeta_k^{-n\ell}).
\tag{16}
$$

These are the exact sums \(U_n,E_n,V_n\) of [the resolved-base identity](finite-beta-cyclic-torsion-spectrum.md), each divided by the same \(\gamma\). Equation (15) gives

$$
\begin{aligned}
\deg\operatorname{div}_\infty\mathcal U_n&\le10(k-1),\\
\deg\operatorname{div}_\infty\mathcal E_n&\le28(k-1),\\
\deg\operatorname{div}_\infty\mathcal V_n&\le52(k-1).
\end{aligned}
\tag{17}
$$

Put

$$
\boxed{
\mathcal S_{k,s,n}(P)
=\mathcal E_n(P)^2-2\mathcal U_n(P)^2
-\mathcal U_n(P)\mathcal V_n(P)\in F_k(E).
}
\tag{18}
$$

The sum and product rules for pole divisors imply

$$
\boxed{
\deg\operatorname{div}_\infty\mathcal S_{k,s,n}
\le 2\cdot28(k-1)+3\cdot10(k-1)+52(k-1)
=138(k-1).
}
\tag{19}
$$

No estimate on a coefficient height is used in this bound.

The function in (18) is not identically zero. At \(\alpha_0=-2/5\), the exact zero-regulator theta-product theorem in [the cyclic torsion-spectrum note](finite-beta-cyclic-torsion-spectrum.md) gives \(c_{k,n}(0)\ne0\) for every slope and nonzero character. The five points \(0,\pm\alpha_0,\pm2\alpha_0\) remain distinct modulo the actual cyclic subgroup: a nonidentity horizontal fifth-torsion point cannot lie in \(\langle(\tau+s)/k\rangle\), as comparison of imaginary coordinates shows. Thus the simple-pole coefficient \(c_{t,H}(\alpha_0)\) is finite and nonzero, and the exact identity

$$
c_{k,n}(\alpha)=
\frac{\gamma^2\mathcal S_{k,s,n}(P)}{c_{t,H}(\alpha)}
\tag{20}
$$

proves \(\mathcal S_{k,s,n}(P_0)\ne0\).

At \(P_k\), every sampled kernel in (16) is regular. A pole would imply \([q]P_k=-\ell h\) for some \(0<|q|\le4\), hence \([qk]P_k=O\), which is impossible because \(\operatorname{ord}(P_k)=180k^2\). The quotient's five flavor classes are also distinct: any such identification would imply \([jk]P_k=O\) for a nonzero bounded integer \(j\). Therefore \(c_{t,H}(\alpha_k)\) is finite and nonzero, and a vanishing physical coefficient in (20) is equivalent to

$$
\mathcal S_{k,s,n}(P_k)=0.
\tag{21}
$$

## Degree contradiction

Suppose (21) holds. A nonzero constant function has no zero, so in this case \(\mathcal S_{k,s,n}\) is nonconstant. Its zero divisor is defined over \(F_k\) and has degree at most (19). The degree of the closed point containing \(P_k\) is therefore at most that degree:

$$
[F_k(P_k):F_k]\le138(k-1).
$$

Using (10), with \(L_k=F_k(P_k)\), yields

$$
\boxed{
[L_k:\mathbb Q]
\le19872[K:\mathbb Q]k^3.
}
\tag{22}
$$

On the other hand, \(L_k\) contains \(K\) and defines \(P_k\), so (7) gives

$$
\#E(L_k)_{\rm tors}\ge\frac{648}{5}k^4.
\tag{23}
$$

[Clark--Pollack, Theorem 1](https://www.pollack-math.net/truthaboutCM.pdf) gives an absolute effective constant \(C\) such that a CM elliptic curve over a number field of degree \(d\ge3\) has at most \(Cd\log\log d\) rational torsion points. Apply it to (22)--(23), enlarging a constant for the finitely many smaller degrees. One obtains

$$
\frac{648}{5}k^4
\le C' k^3\log\log(k+3).
\tag{24}
$$

This is impossible for all sufficiently large \(k\). Every constant is independent of \(s,n\); the base number field and its endomorphisms were fixed before the labels were chosen. Therefore (21) cannot occur, proving (1) with no excluded slope, character, or congruence subsequence.

## Consequence and limit of the argument

Combining (1) with the complete-curve determinant factorization gives, for all sufficiently large ranks in every cyclic family,

$$
\prod_{n=1}^{k-1}\det L_n|_C
=C_{\perp,k}\left[\frac{(\lambda+1)^2}{\lambda}\right]^{k-1},
\qquad C_{\perp,k}\ne0.
\tag{25}
$$

Thus no further identically vanishing transverse block appears along a growing-slope subsequence. The forced collision zero at \(\lambda=-1\) and the resolved polar bases remain part of the physical trace problem.

There is a useful stronger degree statement. Since \(12k\mid M_k\), the field \(F_k(P_k)\) is contained in \(K(E[M_k])\), whose degree is \(O(k^4)\) by (8). Applying the torsion bound to (7), with this upper bound inside its logarithm, gives

$$
[F_k(P_k):\mathbb Q]\ge\frac{c k^4}{\log\log(k+3)}.
$$

After division by (10), this yields

$$
\boxed{
[F_k(P_k):F_k]\ge\frac{c k^2}{\log\log(k+3)}.
}
\tag{26}
$$

Consequently no nonzero function in \(F_k(E)\) whose pole degree is \(o(k^2/\log\log k)\) can vanish at \(P_k\) eventually, whenever it is regular there. In particular this applies to every fixed linear bound \(Ak\). The conclusion is uniform over the function's coefficients; it is a degree statement, not a height estimate.

In particular, this theorem does not upgrade the retained-product estimate of [the growing-wall calculation](finite-beta-cyclic-growing-wall-bound.md) to a bound for its exceptional factors. Those factors are now known to be nonzero eventually, but they might still be quantitatively small. A determinant-product lower bound, the complete normal-source estimates, and the signed compact pairing remain necessary for the full continuous Bethe current.
