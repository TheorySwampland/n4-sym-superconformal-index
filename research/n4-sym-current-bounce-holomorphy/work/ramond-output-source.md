# Ramond output source bound

The missing fixed-input cubic sector can be bounded in a specified restricted flat Type-II string-field formulation. One massless NSNS input and one massless RR input generate an exponentially weighted massive RR output source at \(q=1\). Its momentum damping and analytic Sobolev convolution estimate have the same constants as the NSNS output source in [the momentum calculation](cubic-momentum-source-bound.md).

Oscillator grade alone does not give a finite partition sum over an unrestricted Ramond superghost zero-mode Fock space. The restricted output picture-changing operators instead select only zero-mode degrees zero and one in each chirality. An explicit native kernel controls all nonzero oscillators and these required zero-mode coefficients. This is a flat source theorem, without an inverse stub or an inverse picture-changing map. The thermal source and operator comparison remains separate.

The subsequent [massive kinetic contraction](ramond-kinetic-source.md) handles the inverse-picture factors in the same restricted flat formulation and proves the proper-mass-weighted exchange bound. It does not add a curved thermal background estimate.

## Specified string product

Use the \(q=1\) cyclic Möbius coordinates from [the vertex calculation](stubbed-cubic-vertex-bound.md). Fix massless input oscillator states in the standard NSNS picture \((-1,-1)\) and RR picture \((-1/2,-1/2)\). Testing against an RR state of picture \((-1/2,-1/2)\) gives total picture \((-2,-2)\), so the cubic functional itself has no PCO.

BPZ duality places its bare RR output \(S\) in picture \((-3/2,-3/2)\). In the restricted formulation of [Kunitomo, arXiv:2106.07917, Eqs. (2.6)–(2.8), (3.12), and (3.41)](https://arxiv.org/html/2106.07917), the cyclic Ramond-number \((2,2)\) cubic product is

\[
S=L_2^B(A_{\rm NSNS},B_{\rm RR}),\qquad
J_{\rm RR}=X\bar X S,
\tag{1}
\]

where

\[
X=-\delta(\beta_0)G
+\tfrac12\bigl(\gamma_0\delta(\beta_0)+\delta(\beta_0)\gamma_0\bigr)b_0^+,
\tag{2}
\]

and the barred formula is analogous. The operators \(G,\bar G\) are the ghost-zero-mode-independent supercurrent zero modes. The source (1) is already in the image of the restricted-space projector. No additional BRST cohomology projection is assumed.

This prescription must be specified. Sen's contour operator \(\mathcal X_0=\oint dz\,\mathcal X(z)/z\) differs from (2) off shell. [Sen, arXiv:1508.05387, section 4.2](https://arxiv.org/html/1508.05387#S4.SS2) explains the finite Ramond state count in his propagator, but does not supply the norm used here. The present estimate concerns (1), not an unproved transformation of that propagator.

## Native Ramond kernel

In one chirality put the fixed NS state at global \(z=0\), the fixed R state at \(z=1\), and the R test state at infinity. Their pictures \((-1,-1/2,-1/2)\) give the native covariance

\[
G_{\beta\gamma}(z,w)=-\frac{H(w)}{(z-w)H(z)},
\qquad H(z)=z\sqrt{z-1}.
\tag{3}
\]

Pull the fields back with weights \((3/2,-1/2)\) using \(f_\infty(\xi)=(\xi+3)/(2\xi)\), strip the Ramond vacuum factor by multiplying by \(\sqrt{\xi/\eta}\), and subtract the local contraction \(-1/(\xi-\eta)\). The exact regular kernel is

\[
\boxed{
K(u,v)=\frac{A(u)-A(v)}{A(u)(u-v)},
\qquad A(u)=(3+u)\sqrt{3-u},\quad A(0)=3\sqrt3 .
}
\tag{4}
\]

The diagonal singularity is removable; the other finite singularities relevant to the output expansion are at \(u=\pm3\). Write

\[
K(u,v)=\sum_{a,b\geq0}k_{ab}u^av^b,\qquad
W_{n,m}=k_{n-1,m},\quad n\geq1,\quad m\geq0.
\tag{5}
\]

These coefficients pair test modes \(\beta_{-n}\gamma_{-m}\). The BPZ-dual bare output is, up to fixed phases,

\[
|S_{\beta\gamma}\rangle
=\exp\left(\sum_{n\geq1,m\geq0}
W_{n,m}\gamma_{-n}\beta_{-m}\right)|-3/2\rangle.
\tag{6}
\]

In particular the zero column \(m=0\) is retained.

The vacuum convention is [Kunitomo–Sugimoto, arXiv:1911.04103, Appendix A.1.2](https://arxiv.org/html/1911.04103#A1.SS2): the two Ramond pictures have common nonzero-mode Fock spaces, while \(\gamma_0\) creates in picture \(-1/2\) and \(\beta_0\) creates in picture \(-3/2\). Their ground states are BPZ dual. Normalizing the \(k\)-th zero-mode monomial by \(1/\sqrt{k!}\) gives coefficient duality up to phases in a positive auxiliary norm. The physical ghost pairing is still indefinite.

## Coefficient majorant

Normalize the functions in (4) by

\[
a(u)=A(u)/A(0)=(1+u/3)\sqrt{1-u/3},\qquad d(u)=1/a(u).
\]

One has \(a_0=1\), \(a_1=1/6\), and \(a_n<0\) for \(n\geq2\). The coefficients \(d_n\) alternate. Indeed, expansion of
\[
d(u)=(1+u/3)^{-1}(1-u/3)^{-1/2}
\]
expresses the coefficient with sign \((-1)^n\) as a partial alternating sum of the positive decreasing numbers \(\binom{2j}{j}/4^j\). Hence, for \(0<r<3\),

\[
D(r):=\sum_{n\geq0}|d_n|r^n
=d(-r)=\frac1{(1-r/3)\sqrt{1+r/3}}.
\tag{7}
\]

Since \(K(u,v)=d(u)[a(u)-a(v)]/(u-v)\), its divided-difference expansion yields

\[
\begin{aligned}
\sum_{n\geq1,m\geq0}|W_{n,m}|r^{n+m}
&\leq rD(r)\sum_{j\geq1}j|a_j|r^{j-1}\\
&=rD(r)\left[\frac13-\frac{1-r}{6\sqrt{1-r/3}}\right]
=:B(r).
\end{aligned}
\tag{8}
\]

The last equality uses \(\sum|a_j|r^j=2+r/3-a(r)\). An absolute matrix-entry sum bounds both the Hilbert–Schmidt and operator norms. The exact zero column gives

\[
K(u,0)=\frac{1-d(u)}u,\qquad W_{n,0}=-d_n,
\qquad C(r):=\sum_{n\geq1}|W_{n,0}|r^n=D(r)-1.
\tag{9}
\]

At \(t_*=\tfrac12\log(6/5)\), \(r_*=e^{t_*}=\sqrt{6/5}\),

\[
\boxed{
B(r_*)=0.5217589144072<1,\quad
C(r_*)=0.3481488154335,\quad
B(r_*)-C(r_*)=0.1736100989737.
}
\tag{10}
\]

The last quantity bounds the weighted nonzero matrix \(m\geq1\), after subtracting the exact zero-column sum. Thus the contraction margin remains strict even when the zero column is included.

For the two commuting oscillator families in (6), one chiral Gaussian has norm \(\det(1-W_t^\dagger W_t)^{-1/2}\). With \(\kappa=B(r_*)\), both chiralities therefore satisfy

\[
\|e^{t_*N}S_{\beta\gamma}\|
\leq\exp\frac{\kappa^2}{1-\kappa^2}<\infty.
\tag{11}
\]

This uses \(\|W_t\|_{\rm HS}\leq\kappa<1\) and includes the unweighted zero mode in the auxiliary Hilbert norm. It is a source-specific bound, not a finite unrestricted zero-mode state count.

## Finite zero-mode reduction

The unrestricted partition sum over \(\beta_0^k\) diverges because every such state has grade zero. The product (1) avoids that sum. Write, without factorial normalization,

\[
S=\sum_{k\geq0}\beta_0^k|\widetilde0\rangle\otimes S_k,
\qquad\gamma_0|\widetilde0\rangle=0.
\]

Using \([\gamma_0,\beta_0]=1\), \(\delta(\beta_0)\beta_0=0\), and \(\delta(\beta_0)|\widetilde0\rangle=|0\rangle\), equation (2) gives

\[
XS=|0\rangle\otimes\left(-GS_0+\tfrac12b_0^+S_1\right)
+\tfrac12\gamma_0|0\rangle\otimes b_0^+S_0,
\tag{12}
\]

up to fixed graded ordering signs, which do not affect absolute norms. Every \(k\geq2\) coefficient is annihilated. Thus \(X\bar XS\) uses only \(S_{00},S_{10},S_{01},S_{11}\); projection onto any of these four coefficients has norm one in the normalized auxiliary space.

For the bare Gaussian, \(S_0\) uses the nonzero matrix \(m\geq1\), and

\[
S_1=\left(\sum_{n\geq1}W_{n,0}\gamma_{-n}\right)S_0.
\tag{13}
\]

The insertion is bounded by (9), with an arbitrarily small amount of oscillator-weight slack. Alternatively, (11) followed by coefficient projection bounds both coefficients directly. Neither method needs an inverse \(\delta(\beta_0)\) on unrestricted states.

## Supercurrent bound

In the flat free theory, nonzero-mode terms in \(G,\bar G\) are bilinears of matter or ghost oscillators, with coefficients at most linear in the mode label. Their momentum term is proportional to \(\sqrt{\alpha'}p\cdot\psi_0\), a finite Clifford matrix.

On nonzero oscillator grade \(N\), each contributing annihilation label lies between 1 and \(N\). A normalized bosonic ladder factor is bounded by \(\sqrt{N+1}\), a fermionic ladder factor by one, and the number of summands by a fixed multiple of \(N+1\). Including the at-most-linear mode coefficient gives the sufficient nonoptimal estimate

\[
\|Gv_N\|+\|\bar Gv_N\|
\leq C(1+\sqrt{\alpha'}|p|)(1+N)^3\|v_N\|.
\tag{14}
\]

The bilinears preserve grade. The finitely many exceptional ghost and spin zero-mode matrices are included in \(C\). For \(0<t<t_*\), two such operators are therefore bounded from weight \(t_*\) to \(t\), because

\[
\sup_{N\geq0}(1+N)^6e^{-(t_*-t)N}<\infty.
\tag{15}
\]

This is the operator estimate needed in (12); no claim that an unsmeared supercurrent is bounded on the unweighted full Fock space is used.

## Matter and momentum

The fixed NS fermion and RR spin field also have finite output norm. Pairing ten real fermions into five compact bosons gives charges with squared lengths 1 and \(5/4\) at output coordinates \(\mp3\). Their coherent coefficients have geometric radius three. Their combined ground charge lies in a finite set with conformal weight at most \(13/8\) in each chirality. Consequently the ground factor and coherent sums are finite at \(t_*\). The fixed \(bc\) factors have the same strict output radius margin.

The spacetime \(X^\mu\) factor does not depend on the Ramond picture. For all momenta incoming, set \(S_X=\sum_i|\operatorname{Re}p_i|^2\), \(S_Y=\sum_i|\operatorname{Im}p_i|^2\). The exact coherent calculation in the preceding source note gives

\[
\|e^{t_*N}V_X\|
\leq
e^{-0.0686005607567\,\alpha'S_X
+0.3368645473514\,\alpha'S_Y}.
\tag{16}
\]

The new factors from (14) are fixed polynomials in dimensionless momenta. Absorbing them with half of the real damping in (16) proves, for every \(0<t<t_*\),

\[
\boxed{
\|e^{tN}J_{\rm RR}(p_0,p_1)\|
\leq K_t e^{-a_{\rm src}\alpha'S_X+b_{\rm src}\alpha'S_Y},
\quad a_{\rm src}=0.0343002803784,\quad
b_{\rm src}=0.371164827730.
}
\tag{17}
\]

Normalization and string-coupling factors are kept separate, as in the preceding theorem. Dropping those factors would not justify a physical strong-coupling scaling.

## Output sum and convolution

After (12), the needed zero-mode space is finite dimensional. A sufficient nonzero-state count is

\[
Z_{\rm RR}(\eta)\leq D_{\rm RR}
\prod_{n\geq1}
(1-e^{-2\eta n})^{-24}(1+e^{-2\eta n})^{24}<\infty,
\qquad\eta>0.
\tag{18}
\]

The 24 commuting families are 20 spacetime boson and four \(\beta\gamma\) families; the 24 anticommuting families are 20 matter fermion and four \(bc\) families. The finite factor \(D_{\rm RR}\) counts Clifford, restricted superghost, and \(bc\) zero modes. GSO and level matching reduce the sum.

For \(0\leq\omega<t<t_*\), Cauchy–Schwarz gives

\[
\sum_Ae^{\omega N_A}|J_{{\rm RR},A}(p_0,p_1)|
\leq Z_{\rm RR}(t-\omega)^{1/2}K_t
e^{-a_{\rm src}\alpha'S_X+b_{\rm src}\alpha'S_Y}.
\tag{19}
\]

The analytic Sobolev convolution proof in [the momentum note](cubic-momentum-source-bound.md#analytic-sobolev-convolution) then gives, for \(s>d/2\), Fourier analytic radius \(r\geq0\), and finite fixed input polarization spaces,

\[
\|J_{\rm RR}(f,g)\|_{\mathcal Y_{s,r,\omega}}
\leq C_{d,s}Z_{\rm RR}(t-\omega)^{1/2}K_t
\|f\|_{H^s_r}\|g\|_{H^s_r}.
\tag{20}
\]

There is no loss of Fourier analytic radius. Fixed imaginary momentum slices add the explicit factor \(e^{b_{\rm src}\alpha'\sum_i|\operatorname{Im}p_i|^2}\). A fixed polynomial conversion of RR field-strength polarizations to potentials fits the same slack; an unknown thermal field map does not.

Together with the earlier NSNS-output theorem, this supplies bounds for each quadratic flat component sector generated by fixed massless NSNS-plus-RR polarizations. Combining the different PCO prescriptions into one chosen off-shell field/source convention still requires compatible maps. It does not give an unrestricted cubic tensor norm for arbitrary Ramond oscillator inputs.

## Physical limit

The missing massive RR output sum is now controlled for a fixed-input flat source. No comparison between the full off-shell coordinates of Sen's and the restricted formulation has been proved. Nor have finite five-form flux, the Kaluza–Klein current source, or arbitrary background multiplicity been bounded. The nonlocal inverse picture-changing operators in the restricted symplectic form are unnecessary for (17)–(20), but must be retained in a comparison of kinetic actions and physical source functionals.

The complex-frequency horizon behavior also remains outside the Fourier analytic norm; [the horizon source cutoff calculation](horizon-source-cutoff.md) supplies a separate restricted scalar-form estimate. Neither that estimate nor the flat Ramond theorem identifies the full invariant IIB operator. The common-neighborhood proposition remains undecided.

## Reproduction

Equations (4)–(9) are analytic identities or absolute coefficient estimates. The numbers in (10) were evaluated directly at \(r=\sqrt{6/5}\) with `uv run --no-project python` and the standard `math` library. The strict Gaussian convergence bound includes the entire zero column and uses no oscillator cutoff.
