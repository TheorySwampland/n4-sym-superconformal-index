# Physical cyclic spectrum in a compact modulus region

Date: 2026-10-22. The exact five-torsion spectrum admits a uniform comparison with the actual balanced regulator whenever the reduced quotient modulus stays in a fixed compact subset of the modular fundamental domain. All nonzero Fourier blocks are then nonzero for every sufficiently large rank, uniformly in the slope and character. Their product has no quadratic exponential rate.

The comparison includes characters approaching the trivial character. At that point the determinant has a protected fourth-order zero on one spectral branch; the other four branches have simple poles. Keeping these orders before estimating the regulator perturbation is what makes the comparison uniform. This result does not cover an unbounded reduced modular height. The new deductions await independent review.

## Statement

Use the cyclic subgroup, full Fourier coefficient \(c_{k,n}\), and physical parameters of [the exact torsion-spectrum calculation](finite-beta-cyclic-torsion-spectrum.md). In particular,

$$
N=3k,\qquad \delta_k=\frac{\beta}{9k^2},\qquad
\alpha_\delta=-\frac25+\frac{i\delta_k}{4\pi},\qquad
a_\delta=e^{2\pi i\alpha_\delta}.
\tag{1}
$$

Let \(Z\) be a reduced modulus of the quotient by \(H_s\), and let

$$
\omega=\frac{w}{k},\qquad w=m\tau+r,\qquad
H=\operatorname{Im}Z=\frac{k\operatorname{Im}\tau}{|w|^2},
\tag{2}
$$

be the corresponding short period in the original additive coordinate. Fix \(H_0<\infty\), and restrict to slopes with

$$
\sqrt3/2\le H\le H_0.
\tag{3}
$$

Then, uniformly over these slopes and \(1\le n<k\),

$$
\boxed{
\frac{c_{k,n}(\delta_k)}{c_{k,n}(0)}
=1+O_{H_0}(k^{-3/2}).
}
\tag{4}
$$

Consequently all these physical coefficients are nonzero eventually, and

$$
\boxed{
\frac{C_{\perp,k}(\delta_k)}{C_{\perp,k}(0)}
=1+O_{H_0}(k^{-1/2}),\qquad
\log|C_{\perp,k}(\delta_k)|=O_{H_0}(k\log k).
}
\tag{5}
$$

The first formula retains the complex phase. A useful coarse individual bound is

$$
c_{H_0}k^{-1/2}\le |c_{k,n}(\delta_k)|\le C_{H_0}k^2.
\tag{6}
$$

These estimates concern the transverse determinant. They do not by themselves establish a compact continuous-component trace bound.

## Character and actual flavor

Normalize the quotient lattice by the period \(\omega\), obtaining \(\mathbb Z+Z\mathbb Z\). Every packet character extends to a unitary character of this quotient lattice that is trivial on the original lattice. Write its two holonomies as

$$
\chi(1)=e^{2\pi iu},\qquad \chi(Z)=e^{2\pi iv},\qquad
u,v\in[-1/2,1/2],\qquad \xi=uZ-v.
\tag{7}
$$

The original zero-regulator flavor has exact order five on the quotient. Indeed, no nonzero power with exponent below five of the original horizontal fifth root belongs to \(H_s\): comparing imaginary parts of \(j(\tau+s)/k\) forces \(j\equiv0\pmod k\). Choose integers \(r_5,s_5\), not both zero modulo five, and a lattice lift \(\lambda\), such that

$$
\frac{\alpha_0}{\omega}=\frac{r_5+s_5Z}{5}+\lambda.
\tag{8}
$$

Set \(\zeta=e^{2\pi i/5}\). Since \(5\alpha_0=-2\) belongs to the original lattice, \(\chi(5\alpha_0/\omega)=1\). Consequently, for an integer \(j\) modulo five,

$$
u r_5+v s_5+5\chi_{\mathrm{lin}}(\lambda)=j,
\tag{9}
$$

where \(e^{2\pi i\chi_{\mathrm{lin}}(\lambda)}=\chi(\lambda)\). This relation fixes the phase that would be lost by replacing the Bloch coefficient with an arbitrary fractional power.

The actual normalized flavor shift is

$$
\varepsilon=\frac{i\delta_k}{4\pi\omega},\qquad
|\varepsilon|=\frac{\beta}{36\pi k|w|}.
\tag{10}
$$

Put

$$
P=e^{2\pi iZ},\qquad
A_\varepsilon=
\exp\!\left[2\pi i\left(\frac{r_5+s_5Z}{5}+\varepsilon\right)\right],
\qquad t=e^{2\pi i\xi}.
$$

The exact coefficient multiplying the Kronecker kernel at the flavor is

$$
\boxed{
b_\varepsilon=
\zeta^j e^{2\pi i s_5\xi/5}e^{2\pi iu\varepsilon}.
}
\tag{11}
$$

For example, the unitary kernel is \(e^{2\pi iuz}\mathcal K_P(e^{2\pi iz},t)\). Shifting the flavor by its lattice lift in (8) supplies \(\chi(\lambda)\). Substituting (9) gives (11). Thus its variation is \(O(|\varepsilon|)\), uniformly in the character. Near the trivial character, \(u=O_{H_0}(|\xi|)\), so the variation of its logarithm is the stronger \(O_{H_0}(|\varepsilon\xi|)\).

## Universal finite-regulator coefficient

The exact base reduction in the torsion-spectrum note gives a formula on any quotient torus. To state it, write \(A=A_\varepsilon\), \(b=b_\varepsilon\), and

$$
v_\ell=b^\ell\mathcal K_P(A^\ell,t)
-b^{-\ell}\mathcal K_P(A^{-\ell},t),\qquad 1\le\ell\le4,
\tag{12}
$$

where

$$
\mathcal K_P(z,t)=
\frac{(P;P)_\infty^2\theta(zt;P)}{\theta(z;P)\theta(t;P)},\qquad
\ell_P(z)=z\partial_z\log\theta(z;P).
$$

Define

$$
d_0=1+2\ell_P(A^2)-4\ell_P(A),
$$
$$
d_1=\ell_P(A^3)+\ell_P(A)-2\ell_P(A^2),\qquad
d_2=\ell_P(A^4)+2\ell_P(A)-2\ell_P(A^3)-\frac12,
$$
$$
U=d_0+v_2-2v_1,\qquad
E=2d_1+v_3-2v_2+v_1,\qquad
V=2d_2+v_4-2v_3+2v_1.
\tag{13}
$$

Finally put

$$
c_t(A,P)=
-\frac{\theta(A^4;P)\theta(A;P)^2}
{(P;P)_\infty^2\theta(A^3;P)^2},\qquad
\mathscr C(A,b,t;P)=\frac{E^2-2U^2-UV}{c_t(A,P)}.
\tag{14}
$$

Then the actual physical coefficient is

$$
\boxed{c_{k,n}(\delta_k)=\omega^{-3}\mathscr C(A_\varepsilon,b_\varepsilon,t;P).}
\tag{15}
$$

For (13), take the finite parts of the Kronecker transforms at the center shifts \(A^{\pm1}\) and \(A^{\pm2}\). The two terms linear in the character label cancel in each symmetric pair. This gives respectively \(E\) and \(V\); \(U\) is the transform at the identity. The normalized simple-pole coefficient is (14). Formula (15) is then exactly the physical resolved-base determinant identity.

All denominator factors involving \(A^\ell\), \(1\le|\ell|\le4\), are bounded away from zero on the compact modulus region at \(\varepsilon=0\), and remain so in a fixed small flavor neighborhood. The only character singularity requiring special treatment is \(t=1\), or \(\xi=0\) modulo the quotient lattice.

## The zero-regulator spectral cover

At \(\varepsilon=0\),

$$
A_0^5=P^{s_5},\qquad b_0^5=t^{s_5}.
\tag{16}
$$

The five choices of \(b_0\) over the character torus form a connected degree-five unramified cover. Translation of \(\xi\) by a quotient period changes its branch label as prescribed by \((r_5,s_5)\). On this cover the functions (13) are meromorphic elliptic functions.

The identities \(v_3=-v_2\), \(v_4=-v_1\), together with the corresponding theta shifts in the constants, give \(V=-U-E\). Thus

$$
E^2-2U^2-UV=(E-e_+U)(E-e_-U),\qquad
e_\pm=\frac{-1\pm\sqrt5}{2}.
\tag{17}
$$

The residue calculation in the torsion-spectrum note applies on this cover. Each factor in (17) has a double zero at the lift \((\xi,b)=(0,1)\) and simple poles at one pair of the four other lifts \((0,\zeta^j)\). Its two pole residues are nonzero. An elliptic function with those poles and the exhibited double zero has no additional zero.

It follows that the full normalized coefficient has precisely the following local behavior:

$$
\mathscr C_0(\xi,0)=g_0(\xi)\xi^4,
\qquad
\mathscr C_0(\xi,j)=\frac{g_j(\xi)}{\xi},\quad j\ne0,
\tag{18}
$$

with every \(g_j(0)\ne0\), and it has no zero elsewhere on the spectral cover. Here a branch label is used only locally near \(\xi=0\).

There are only 24 possible nonzero flavor characteristics. Compactness of (3), the theta product, and (18) therefore give uniform bounds above and away from zero for the indicated units. This is a consequence of the exact spectral divisor; a pointwise nonvanishing statement alone would not give the needed uniform estimate near \(\xi=0\).

## Protected order under the actual perturbation

Write \(z=\log t=2\pi i\xi\), and, on the branch \(j=0\), write \(B=\log b_\varepsilon\). Equations (7) and (11) give

$$
B=\frac{s_5}5z+2\pi iu\varepsilon,
\qquad |B|\le C_{H_0}|z|,
\qquad |B-B_0|\le C_{H_0}|\varepsilon z|.
\tag{19}
$$

The Kronecker expansion is

$$
\mathcal K_P(Z_0,e^z)
=-\frac1z+\frac12-\ell_P(Z_0)+O(z).
\tag{20}
$$

In each combination in (13), the coefficient of \(B/z\) cancels. Its constant term also cancels against the specified \(d_i\), for every nearby flavor \(A\). Inversion \((B,z)\mapsto(-B,-z)\) leaves these combinations invariant. The remaining pole expression is of size \(B^3/z=O(z^2)\). Hence

$$
U,E,V=O_{H_0}(|\xi|^2),
$$
$$
U_\varepsilon-U_0, E_\varepsilon-E_0, V_\varepsilon-V_0
=O_{H_0}(|\varepsilon|\,|\xi|^2).
\tag{21}
$$

These bounds do not require dividing by \(\xi\) before taking the physical limit. Equations (14), (18), and (21) give

$$
\mathscr C_\varepsilon-\mathscr C_0
=O_{H_0}(|\varepsilon|\,|\xi|^4),\qquad j=0.
\tag{22}
$$

At a branch \(j\ne0\), the individual sums in (13) have simple poles. Their potentially quadratic pole in (14) cancels for every \(b\), independently of the flavor. Explicitly, put \(L_r=b^r-b^{-r}\) and

$$
R_U=-L_2+2L_1,\qquad
R_E=-L_3+2L_2-L_1,\qquad
R_V=-L_4+2L_3-2L_1.
$$

The exact Laurent-polynomial identity is

$$
R_E^2-2R_U^2-R_UR_V=0.
\tag{23}
$$

Thus the perturbed determinant still has at most a simple pole there, and (11), (14) give

$$
\mathscr C_\varepsilon-\mathscr C_0
=O_{H_0}(|\varepsilon|/|\xi|),\qquad j\ne0.
\tag{24}
$$

Away from these five points, ordinary compact analytic bounds suffice. Dividing (22) and (24) by the nonzero units in (18), and combining the regions, proves the uniform estimate

$$
\boxed{
\frac{\mathscr C_\varepsilon}{\mathscr C_0}
=1+O_{H_0}(|\varepsilon|).
}
\tag{25}
$$

In particular, the fourth-order zero does not split on the physical character path. The flavor displacement in (11) vanishes to first order with \(\xi\), and the lower orders cancel identically in (13).

## Rank and product estimate

Condition (3) implies \(|w|\asymp_{H_0}\sqrt k\). Therefore (10) gives \(|\varepsilon|=O_{H_0}(k^{-3/2})\), and (15), (25) prove (4). Multiplying the \(k-1\) relative factors gives (5). The zero-regulator product already has logarithm \(O_{H_0}(k\log k)\) by its exact modular-height formula.

For completeness, the actual character points have a useful separation. Before reduction they are \(-n/(\tau+s)\) on the dual quotient. After reduction they are

$$
\xi_n=-\frac n w\pmod{\mathbb Z+Z\mathbb Z}.
\tag{26}
$$

Both \(w\) and \(wZ\) belong to the original fixed lattice. Hence a nonzero distance in (26) has numerator equal to a nonzero vector of that fixed lattice. Its shortest length gives

$$
\operatorname{dist}(\xi_n,\mathbb Z+Z\mathbb Z)
\ge\frac{c}{|w|}.
\tag{27}
$$

Equations (18), (25), and (27) bound the normalized coefficient between \(c_{H_0}|w|^{-4}\) and \(C_{H_0}|w|\). Multiplication by \(|\omega|^{-3}=k^3/|w|^3\) proves (6).

The compactness in (3) is an explicit scope condition. No uniform estimate for the constants in (25) as \(H_0\to\infty\) has been established here. In particular, this note does not claim an \(H\asymp\log k\) extension or settle a sequence with both \(|w|\to\infty\) and \(H\to\infty\). Those growing-height sequences remain a separate spectral problem.
