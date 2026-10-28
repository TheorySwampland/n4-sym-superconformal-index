# Signed boundary expansion at the scalar regulator

Date: 2026-10-28. Sixth analytic batch. Status: exact constructive identities and an evaluated obstruction to unresummed connected summation; no complete signed pressure estimate is established. The unit entry was reread in full. The derivations await independent review.

The scalar factor in every physical regular-source mode does produce a genuine boundary cancellation in the fermionic representation. It removes the thermal denominator from the first connected source insertion, and an exact multiplicative-commutator formula places the full auxiliary-field perturbation in a trace-class boundary operator. This does not yet bound its Gaussian average.

There is also a concrete obstruction to completing the argument by an ordinary absolutely convergent connected series. On a legal moving scalar phase, the actual scalar and actual-angular-nome references have limiting first-mode connected singularities strictly before the physical insertion marker reaches one. This remains true for the actual-nome reference whose residual source eigenvalues have modulus below one. The full original index on that moving phase nevertheless has zero quadratic upper pressure. Thus the obstruction concerns the proposed summation method, not deconfinement of the signed index.

## Original pressure and source

Use the four independent variables \((x,u,v,p)\), set \(q=xuv/p\), and retain

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}
                 {(1-p^m)(1-q^m)}.
\tag{1}
\]

The exact \(SU(N)\) index is

\[
I_N=(1-x)e^{-G}
\int_{U(N)}
\exp\left(\sum_{m\ge1}\frac{x^m}{m}|p_m(U)|^2\right)
\exp\left(\sum_{m\ge1}\frac{g_m}{m}|p_m(U)|^2\right)dU,
\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

In particular, the singlet factor is not discarded or marked separately from its original source.

The target is the completed gauge-integral supremum on

\[
|x|=e^{-\tau/N^2},\qquad |u|=|v|=|p|=t,\qquad |q|=|x|t.
\tag{3}
\]

The [complete scalar-phase test](global-scalar-convergence.md) and the [optimized geometric tolerance](scalar-pressure-tolerance.md) explain why a sufficiently small full signed pressure at \(t=2/9\) or \(t=1/4\) would decide the universal entropy proposition negatively. None of the estimates below supplies that antecedent.

## Exact fermionic boundary cancellation

Let \(\mathcal H=\ell^2(\mathbb Z_{\ge0})\), let \(S\) be its unilateral shift, and let \(L_xe_k=x^ke_k\). For finitely many auxiliary source modes put

\[
A=\sum_{m\ge1}\frac{a_m}{m}S^m,\qquad
A_x=\sum_{m\ge1}\frac{x^ma_m}{m}S^m,\qquad
B=\sum_{m\ge1}\frac{b_m}{m}(S^*)^m.
\tag{4}
\]

The scalar Cauchy determinant with this linear source has grand determinant

\[
\Xi(\kappa;a,b;x)
=\det_{\mathcal H}\left(1+\kappa L_xe^Be^{A-A_x}\right).
\tag{5}
\]

The physical source is recovered by the exact Wick contraction

\[
\langle a_mb_k\rangle=\delta_{mk}\,m h_m.
\tag{6}
\]

Indeed its two linear gauge couplings are \((1-x^m)a_mp_m(U)/m\) and \(b_mp_{-m}(U)/m\), whose contraction is exactly \(g_m|p_m(U)|^2/m\). If \(E_N=N(N-1)/2\), canonical extraction gives

\[
I_N=(1-x)e^{-G}x^{-E_N}
[\kappa^N]\langle\Xi(\kappa;a,b;x)\rangle.
\tag{7}
\]

Equation (7) is first an identity of source coefficients, with canonical extraction performed before any unjustified grand-rank average. For each fixed rank, the full physical source in (2) converges absolutely in the original chamber. Its Wick formulation uses that completion. Convergence of a grand-rank Gaussian integral is a separate assertion and is not assumed.

The [fermionic derivation](fermion-cluster-pressure.md) proves the exact ordering

\[
\Xi
=\det\left(1+\kappa L_xe^{-A}e^Be^A\right)
=\det\left(1+\kappa L_xe^B C\right),
\qquad
C=e^{-B}e^{-A}e^Be^A.
\tag{8}
\]

The intertwining identity \(L_xe^A=e^{A_x}L_x\) is responsible for the cancellation of \(A-A_x\). All remaining commutators come from the Hardy boundary: \([(S^*)^j,S^k]\) has rank at most \(\min(j,k)\). Hence \(C-1\) is trace class for the finite source, and for the summable infinite sources specified in the companion.

The triangular baseline is exact:

\[
\det(1+\kappa L_xe^B)
=\det(1+\kappa L_x)
=\prod_{k\ge0}(1+\kappa x^k).
\tag{9}
\]

The complete boundary commutator has

\[
\det C=\exp\left(\sum_{m\ge1}\frac{a_mb_m}{m}\right).
\tag{10}
\]

Thus its fully saturated determinant contains precisely the familiar stable Gaussian factor. The physical canonical determinant uses a resolvent-weighted boundary operator, however; replacing it by (10) is not an identity.

There is a useful direct check at the first connected source. In the scalar grand ensemble write

\[
n_k=\frac{\kappa x^k}{1+\kappa x^k},\qquad
V_m=\sum_{k\ge0}n_k(1-n_{k+m}).
\]

Then, for \(|\kappa|<1\) and \(|x|<1\),

\[
\boxed{(1-x^m)V_m=\sum_{k=0}^{m-1}n_k.}
\tag{11}
\]

It follows by subtracting \(n_{k+m}\) from \(n_k\) and telescoping. The physical source insertion is therefore \(h_m\sum_{k<m}n_k/m\), with no inverse thermal gap. In particular its absolute value is at most

\[
\frac{|\kappa|}{1-|\kappa|}|h_m|.
\tag{12}
\]

This is a bound on an actual connected insertion after its cancellation, uniformly over scalar phases.

Choosing \(|\kappa|=1/N\) makes the free determinant cost \(O_\tau(N)\) in its logarithm on (3), while canonical Cauchy extraction costs \(N\log N\). Neither cost is quadratic. The missing estimate concerns the entire interacting boundary determinant, not these scalar factors.

## Failure of an unresummed connected series

The [connected-source proof](connected-scalar-pressure.md) analyzes

\[
x_N=e^{-\tau/N^2}e^{i\pi/N},\qquad
u=v=-t,\qquad p=t,\qquad q=x_Nt.
\tag{13}
\]

This is a legal point of the full physical torus, for every integer rank. It satisfies \(x_N\to1\) and \(x_N^N\to-1\).

Use independent source markers first, so that every fixed multi-mode coefficient belongs to a finite symmetric-function degree. For the scalar reference, the exact occupation diagonal \(k_{N,\nu}(x_N)\) has the limit

\[
\boxed{k_{N,\nu}(x_N)\longrightarrow 2^{\ell(\nu)}.}
\tag{14}
\]

The fixed-degree Hall–Littlewood basis tends to the monomial basis. Its rank multiplier tends to \(2^{\ell(\lambda)}\), and the triangular change between monomials and power sums gives (14). This argument is algebraic in a fixed finite degree; it does not invoke a positive scalar metric at the complex parameter.

The limiting physical scalar activity is

\[
h_m^{(0)}=
\begin{cases}
-4t^m/(1-t^m)^2,&m\text{ odd},\\
0,&m\text{ even}.
\end{cases}
\tag{15}
\]

For the independent first-mode marker \(w\), (14) gives the coefficientwise connected limit

\[
\log\sum_{r\ge0}k_{N,(1^r)}(x_N)(w h_1)^r
\ \longrightarrow\
-\log(1-2wh_1^{(0)}).
\tag{16}
\]

Consequently its \(w^r\) coefficient tends to \((2h_1^{(0)})^r/r\). At the two target radii the limiting negative poles are

\[
t=\frac29:\quad w=-\frac{49}{144},
\qquad
t=\frac14:\quad w=-\frac9{32}.
\tag{17}
\]

The singlet exponential changes only the linear coefficient. No rank-independent summable majorant for the absolute connected first-mode coefficients can therefore reach \(w=1\): Fatou's lemma would otherwise give convergence of the divergent limiting subseries in (16). An absolute multi-mode connected estimate based on such a majorant fails this necessary first-mode test. This does not exclude rank-dependent bounds with an \(\exp[o(N^2)]\) prefactor, or a resummation before absolute values are taken.

This argument does not interchange the infinite physical mode sum with the rank limit. It also does not assert a pole of the exact finite-rank index, locate its zeros, or give a signed-index lower bound.

## The actual angular nome does not remove that obstruction

The [actual-parameter reference](scalar-uniform-projection.md) uses

\[
f_m=\frac{x^m-p^m}{1-p^m}
+\frac{1-x^m}{1-p^m}H_m,\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\tag{18}
\]

At \(t=2/9\) its physical residual eigenvalues obey \(|H_m|\le(58/63)^m\) on the entire four-phase torus. This is a valid separate spectral estimate.

Nevertheless, for a fixed partition \(\nu\), the actual-nome occupation diagonal on (13) has the different limit

\[
\boxed{k^{(p)}_{N,\nu}(x_N)
\longrightarrow
\prod_{m\ge1}\left(\frac{2}{1+p^m}\right)^{\nu_m}.}
\tag{19}
\]

To see this, the Macdonald basis \(P_\lambda(p,x)\) tends to \(m_\lambda\) at \(x=1\), and its exact rank multiplier tends to

\[
\prod_{(i,j)\in\lambda}\frac{1+p^{j-1}}{1+p^j}
=\prod_i\frac{2}{1+p^{\lambda_i}}.
\]

The finite-degree basis remains invertible at the limit. The length-triangular power-sum change therefore gives (19), without taking a limit of a singular Hilbert metric.

On (13),

\[
H_1^{(0)}=-\frac{t(3+t)}{1-t}.
\]

Thus the effective first-mode activity in the limiting connected trace has magnitude

\[
\frac{2t(3+t)}{1-t^2}
=
\begin{cases}
116/77,&t=2/9,\\
26/15,&t=1/4.
\end{cases}
\tag{20}
\]

The corresponding negative poles are \(-77/116\) and \(-15/26\). They again lie strictly inside the unit marker disk. Geometric decay of the separate residual eigenvalues therefore does not supply a rank-independent summable absolute connected majorant for their completed product trace.

The companion also records a physical choice with a positive limiting pole: \(u=v=t\), \(p=-t\), \(q=-x_Nt\). In that case the first-mode effective magnitude is \(100/77\) at \(t=2/9\), and \(22/15\) at \(t=1/4\). No finite-rank singularity is inferred from these fixed-order limits.

## The complete index on the obstruction arc

The source-arc estimate in [extensive-trace.md](extensive-trace.md) applies to the complete original index. It gives

\[
|I_N(x,u,v,p)|
\le \frac{|1-x|}{(r_N;r_N)_N}
\exp\!\left[N^2 C(t)|1-x|\right],
\qquad
C(t)\le\frac{6t}{(1-t)^3}.
\tag{21}
\]

For (13), \(|1-x_N|=O(1/N)\), and
\(\log(r_N;r_N)_N^{-1}=O_\tau(N\log N)\). Hence, uniformly over the entire transverse phase torus,

\[
\boxed{\lim_{N\to\infty}\frac1{N^2}
\log\left(1+|I_N(x_N,u,v,p)|\right)=0.}
\tag{22}
\]

The same holds on every scalar arc whose width tends to zero. It includes both transverse phase choices above and every regular source mode. Thus the limiting connected poles coexist with zero quadratic pressure for the actual signed observable. Treating them as a deconfinement certificate would reverse the meaning of the result.

## Remaining constructive estimate

Where the baseline is invertible, the exact determinant still to control is

\[
\frac{\Xi}{\det(1+\kappa L_x)}
=\det\left(1+R_{\kappa,x,B}(C-1)\right),
\qquad
R_{\kappa,x,B}
=(1+\kappa L_xe^B)^{-1}\kappa L_xe^B.
\tag{23}
\]

The operator \(R_{\kappa,x,B}\) is not a positive contraction at the physical complex scalar. Standard trace-class commutator bounds grow exponentially in the auxiliary field norm; exponentiating them in a determinant bound does not give an integrable Gaussian majorant. Restricting the auxiliary fields to a bounded set leaves a large-field contribution that has not been controlled. Letting the Cauchy activity depend on that field instead can introduce a quadratic extraction cost.

The exact identities (8)–(12) locate a boundary cancellation that survives the full physical scalar factor. Equations (14)–(20) show why an unresummed absolute connected series cannot complete the estimate, including after the actual-nome change of reference. A signed resummation or a suitable integrated boundary-resolvent bound is still required. Neither the full pressure at the target radii nor the original four-charge entropy equality has been evaluated by this route.

The external constructive context is the free-fermion and Gaussian-transform organization in [Murthy, arXiv:2202.06897v2](https://arxiv.org/html/2202.06897v2). That organization does not by itself justify exchanging a grand-rank determinant with a physical Gaussian average. The present conclusions are the explicit identities and finite-degree limits above, rather than an application of a general convergence theorem.
