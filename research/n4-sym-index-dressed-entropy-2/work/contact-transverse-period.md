# Complete transverse period on the prefix contact cycle

Date: 2026-10-28. Fifteenth analytic batch. Status: an exact compatibility interface between the complete three-charge extraction and the complete prefix-contact identity. All occupations, scalar contacts, and the remaining fourth extraction are retained. No pressure estimate or macroscopic amplitude is claimed.

The input is [poisson-hook-period.md](poisson-hook-period.md), read in full, together with the accepted finite prefix-domain identity. The source record remains unchanged. This short follow-up uses finite polynomial algebra and residue Stokes at fixed original rank; it introduces no Gaussian representation or infinite source interchange.

## Complete inner coefficient

Keep \(q=xuv/p\). For original transverse charges \(B,C,D\), assume the nonempty support

\[
B,C\ge0,\qquad D\ge-\min(B,C),\qquad
H=B+C+D\ge0.
\tag{1}
\]

Outside this support the coefficient is zero. The complete three-circle coefficient of the original index is

\[
C_{N;B,C,D}(x)
=[u^Bv^Cp^D]\,I_N(x,u,v,p).
\tag{2}
\]

No transverse phase mask is applied before this extraction.

For a full \(N\)-particle alphabet \(\mathcal P\), define

\[
P_m(\mathcal P)=\sum_{z\in\mathcal P}z^m,\qquad
\zeta_m(\mathcal P,x)
=-\frac{1-x^m}{m}
\left(P_m(\mathcal P)P_{-m}(\mathcal P)-1\right),
\quad 1\le m\le H.
\tag{3}
\]

The \(-1\) is the original \(SU(N)\) subtraction. It is part of the polynomial parameters, including after fusion.

Use the finite falling-factorial functional

\[
\mathfrak P_{\boldsymbol\zeta}
\prod_{m=1}^{H}(J_m)_{\underline{a_m}}
=\prod_{m=1}^{H}\zeta_m^{a_m}.
\tag{4}
\]

Let \(h_j(\boldsymbol J)\) and \(e_j(\boldsymbol J)\) be the coefficients of

\[
\prod_{m=1}^{H}(1-z^m)^{-J_m},
\qquad
\prod_{m=1}^{H}(1-z^m)^{J_m},
\]

respectively. Thus \(e_j\) is the signed reciprocal-series coefficient. Set \(h_0=e_0=1\), and negative subscripts to zero. Define the finite polynomial

\[
\mathcal P_{B,C,D}(\boldsymbol J;x)
=\sum_{k=\max(0,-D)}^{\min(B,C)}
x^k h_{k+D}h_k e_{B-k}e_{C-k},
\]
\[
\boxed{
\mathcal Q_{B,C,D}(\mathcal P;x)
:=\mathfrak P_{\boldsymbol\zeta(\mathcal P,x)}
\mathcal P_{B,C,D}(\boldsymbol J;x).
}
\tag{5}
\]

An empty range is zero. For \(H=0\), the functional is the empty one and the supported degree-zero polynomial is one.

At each fixed \(N,H\), (5) is a finite symmetric Laurent polynomial in the nonzero particle coordinates. It is invariant under common scaling of all of them. These facts, rather than an infinite complex-Poisson series, are what permit its transport through the contact cycle.

## Exact lifted contact formula

Use the strict quarter-root domain

\[
x=e^{-\delta+i\alpha},\qquad
\alpha=\sigma\pi/2+\eta,\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta/4,
\]

and one of the proved non-clock graphs

\[
z_\varepsilon(\theta)
=e^{i\theta+\sigma\varepsilon\sin\theta},
\]

with its complete prefix domains

\[
A_L(\varepsilon)=
\left\{\theta:
\sigma\varepsilon\{\sin\theta-\sin(\theta+j\alpha)\}
>j\delta,\quad 1\le j<L\right\},
\qquad A_1=\mathbb T.
\tag{6}
\]

For example, the saved shrinking choice eventually satisfies \(100\delta<\varepsilon\le1/200\). The accepted identity then has exactly \(L\in\{1,2,3,4\}\). Put

\[
\mathcal P_{\boldsymbol L}
=\{x^jz_\varepsilon(\theta_a):
1\le a\le\ell,\ 0\le j<L_a\},
\qquad
K_{ab}=\frac1{1-x^{L_a}z_a/z_b},
\qquad E_N=\frac{N(N-1)}2.
\tag{7}
\]

The completed transverse period is exactly

\[
\boxed{
\begin{aligned}
C_{N;B,C,D}(x)
={}&(1-x)x^{-E_N}
\sum_{\ell=1}^N\frac{(-1)^{N-\ell}}{\ell!}
\sum_{\substack{L_a\in\{1,2,3,4\}\\\sum_aL_a=N}}
\\
&\quad\times
\int_{\prod_a A_{L_a}(\varepsilon)}
\det K\,
\mathcal Q_{B,C,D}(\mathcal P_{\boldsymbol L};x)
\prod_a\frac{dz_a}{2\pi iz_a}.
\end{aligned}
}
\tag{8}
\]

Every ordered length list, singleton occupation, deformed bulk, birth face, and terminal contact face is present. There is no terminal first-return condition.

In particular the prefactor in (8) is

\[
\boxed{(1-x)x^{-E_N},}
\tag{9}
\]

not \((1-x)e^{-G}x^{-E_N}\). The complete regular-source extraction, including its singlet subtraction, has already been performed inside (3)–(5). Leaving \(e^{-G}\) outside would retain an unextracted transverse factor and would double count that subtraction.

## Why transport is legal

The complete-transverse theorem gives on the original gauge cycle

\[
C_{N;B,C,D}(x)
=\int_{SU(N)}
\mathscr S_N(x,U)\,
\mathcal Q_{B,C,D}(U;x)\,dU,
\]
\[
\mathscr S_N(x,U)
=(1-x)\prod_{i,j}(1-xz_i/z_j)^{-1}.
\tag{10}
\]

The common-scaling invariance of (5) permits the usual normalized \(U(N)\) lift of this entire \(SU(N)\) expression. The scalar Cauchy determinant then supplies the prefactor (9) and the initial canonical coefficient \(1/N!\).

At fixed \(N,H\), the insertion (5) is holomorphic on every nonzero particle annulus used by the graph homotopy. Its Laurent nature introduces no new pole on those annuli. At a scalar contact, concatenating two strings simply substitutes their complete fused alphabet into the same polynomial. Thus the residue-Stokes cancellation of every prefix face, corner, and terminal face is unchanged. The original canonical coefficient and contact orientation give precisely (8).

The fixed-rank terminal scalar integrals have their already proved ordinary \(L^1\) values. Multiplication by the finite polynomial on a compact particle annulus preserves that integrability and its prescribed endpoint limit.

No physical mode is approximated by a finite head. The modes above \(H\) contribute their full scalar factor in (10); they cannot contribute a nonconstant transverse term of total grade \(H\). The scalar determinant in (8) retains all of those modes exactly.

This argument is valid even when \(H\) is of order \(N^2\): for each original rank the insertion is finite. It gives no uniform bound on the size of that polynomial as \(N,H\) grow.

## The fourth charge and scope

For every original scalar charge \(A\), the remaining extraction is still

\[
\boxed{
c_N(A,B,C,D)=[x^A]\,C_{N;B,C,D}(x).
}
\tag{11}
\]

The complete scalar Cauchy circle is not replaced by evaluation at a quarter root. Formula (8) is valid on the strict scalar arcs where the stated \(L\le4\) graph identity applies. If it is used inside the full fourth period, the entire remaining scalar-phase contribution from (10) must also be retained. An individual contact term is not asserted to be a separate holomorphic coefficient function across moving prefix faces.

The compatibility statement is unweighted, \(\chi=1\). A bounded original gauge weight from the transverse theorem does not automatically extend holomorphically to the contact graph. No hard trace, radial, energy, wedge, or partial external-phase mask is transported here. A separately proved holomorphic insertion could be included with its own stated scope.

Equations (5) and (8) retain neighboring off-diagonal transverse charges, rather than only the diagonal hook specialization. They hold through every integer rank before local windows or full Gaussian charge norms are taken. They neither evaluate the macroscopic signed polynomial pairing nor supply the missing scalar-charge asymptotic.
