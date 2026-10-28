# Auxiliary-reference floor at the corner

Date: 2026-10-28. Status: analytic obstruction with an explicit positive pressure floor, awaiting independent review. The original coefficient entropy remains unresolved. No numerical calculation was used.

Taking absolute values of the complete Macdonald occupation terms cannot improve the original gauge-integrand modulus estimator, even when the positive reference is optimized pointwise in the physical phases or allowed to depend on rank. The optimum of this class is exactly that modulus estimator. At the physical double-facet radii, an explicit legal phase gives the optimized majorant a pressure tending to \((\sqrt3-1)/4>0\), whereas the available gravitational surplus is only \(O(1/\theta)\). Thus this use of the auxiliary reference cannot supply the small coefficient-pressure bound needed by the corner criterion.

This is a lower bound on an upper estimator. It is not a positive pressure theorem for the original signed index or its absolute coefficient norm.

## Exact occupation majorant

At any fixed physical fugacity tuple in the original chamber, write

\[
f_m=f(x_1^m,x_2^m,x_3^m,p^m),\qquad
X_m(U)=|\operatorname{Tr}U^m|^2.
\tag{1}
\]

Every series below converges absolutely at that fixed tuple. The physical gauge-integrand modulus is

\[
\mathcal V_N(f)
=\int_{U(N)}
\left|\exp\left[\sum_{m\ge1}\frac{f_m}{m}(X_m-1)\right]\right|dU
=e^{-\sum_m\operatorname{Re}f_m/m}
\int_{U(N)}e^{\sum_m\operatorname{Re}f_m X_m/m}\,dU.
\tag{2}
\]

The original interacting integrand is central invariant, so the normalized \(U(N)\) integral in (2) is exactly its normalized \(SU(N)\) integral.

Choose any positive real Macdonald reference, with auxiliary parameters \(t\in(-1,1)\), \(s\in(0,1)\). In particular, \(t\) need not equal any physical scalar fugacity. Put

\[
b_m=\frac{t^m-s^m}{1-s^m},\qquad
a_m=\frac{1-t^m}{1-s^m}>0,\qquad
g_m=f_m-b_m,\qquad H_m=g_m/a_m.
\tag{3}
\]

The exact positive finite-rank operator from [cohomological-assembly.md](cohomological-assembly.md), now evaluated at the auxiliary scalar \(t\), has diagonal occupations

\[
k_{N,\nu}(s,t)
=\frac{a_\nu}{z_\nu}
\mathbb E_{N;b}\bigl[|p_\nu(U)|^2\bigr]\ge0.
\tag{4}
\]

Here \(\mathbb E_{N;b}\) uses the probability measure proportional to \(\exp(\sum_m b_mX_m/m)dU\), and \(a_\nu=\prod_ma_m^{\nu_m}\). The reference partition function with the interacting singlet subtraction is denoted \(Z_N^{\mathrm{ref}}(b)>0\). The exact physical trace is

\[
\mathcal I_N
=Z_N^{\mathrm{ref}}(b)e^{-\sum_mg_m/m}
\sum_\nu k_{N,\nu}(s,t)H_\nu.
\tag{5}
\]

Taking the modulus of each complete occupation term gives the upper estimator

\[
\mathcal M_N(b;f)
=Z_N^{\mathrm{ref}}(b)e^{-\sum_m\operatorname{Re}g_m/m}
\sum_\nu k_{N,\nu}(s,t)|H_\nu|.
\tag{6}
\]

No uniform operator bound is used in this definition. At fixed finite rank, the sum converges even if some \(|H_m|>1\): insert (4), use \(X_m\le N^2\), and sum the original exponential series. Tonelli's theorem gives the exact identity

\[
\boxed{
\mathcal M_N(b;f)
=e^{-\sum_m\operatorname{Re}f_m/m}
\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{b_m+|f_m-b_m|}{m}X_m\right]dU.
}
\tag{7}
\]

This retains every mode, the complete finite gauge projection, and the original singlet factor. Since \(b_m\) is real,

\[
\delta_m(b;f)
:=b_m+|f_m-b_m|-\operatorname{Re}f_m
=|f_m-b_m|-\operatorname{Re}(f_m-b_m)\ge0.
\tag{8}
\]

Therefore

\[
\boxed{
\mathcal M_N(b;f)\ge\mathcal V_N(f)
\quad\text{for every positive real Macdonald reference.}
}
\tag{9}
\]

Replacing the exact occupations in (6) by a uniform upper bound can only enlarge this estimator. The conclusion also covers arbitrary real reference sequences for which (4)–(7) are defined; it does not depend on a special Macdonald norm estimate.

## Sharp reference optimization

The lower bound (9) is attained as an infimum within the Macdonald family. Take the pure-vector reference \(t=0\):

\[
b_m(s)=-\frac{s^m}{1-s^m},\qquad
a_m(s)=\frac1{1-s^m},\qquad
H_m(s)=s^m+(1-s^m)f_m.
\tag{10}
\]

Its interacting reference partition function is one. Its rank operator is positive, with explicit eigenvalues

\[
d_{N,\lambda}(s,0)=
\begin{cases}
1,&\ell(\lambda)<N,\\
(s;s)_{\lambda_N}^{-1},&\ell(\lambda)=N,\\
0,&\ell(\lambda)>N.
\end{cases}
\tag{11}
\]

In particular, \(0\le C_N(s,0)\le(s;s)_\infty^{-1}\mathbf1\), independently of rank and partition degree. These formulas are the \(t=0\) specialization of the exact finite Macdonald formula in the preceding note.

Set \(c_m=s^m/(1-s^m)\ge0\). Equation (8) becomes

\[
\delta_m(s;f)=|f_m+c_m|-\operatorname{Re}(f_m+c_m).
\tag{12}
\]

For each fixed mode it tends to zero as \(s\uparrow1\). It also has the summable bound

\[
0\le\delta_m(s;f)\le |f_m|-\operatorname{Re}f_m\le2|f_m|.
\tag{13}
\]

Consequently

\[
D_s(f):=\sum_{m\ge1}\frac{\delta_m(s;f)}m\longrightarrow0.
\]

Using \(X_m\le N^2\) in (7) gives the uniform-in-rank comparison

\[
\boxed{
1\le\frac{\mathcal M_N(b(s);f)}{\mathcal V_N(f)}
\le e^{N^2D_s(f)},\qquad D_s(f)\downarrow0.
}
\tag{14}
\]

The stated monotonicity follows directly from the fact that \(|z+c|-(\operatorname{Re}z+c)\) decreases as the real number \(c\ge0\) increases. Thus

\[
\boxed{
\inf_{\text{positive real Macdonald reference }b}
\mathcal M_N(b;f)=\mathcal V_N(f).
}
\tag{15}
\]

This is an exact finite-rank optimization statement. It also holds at quadratic pressure, by (14). On a compact physical fugacity set inside the chamber, geometric decay of \(f_m\) is uniform, so the convergence of \(D_s\) is uniform as well. The conclusion applies to a reference chosen differently at each physical phase. A rank-dependent choice cannot evade (9).

There is a corresponding sharp activity restriction. The bounded-operator argument using (11) and a geometric occupation sum requires \(|H_m(s)|<1\). From (10), this implies

\[
\operatorname{Re}f_m<1.
\tag{16}
\]

Conversely, on any compact strict-chamber set where (16) holds for every mode, one sufficiently large fixed \(s<1\) makes all activities strictly smaller than one, with a summable uniform majorant. The proof uses the finite low-mode condition

\[
|1-(1-s^m)(1-f_m)|<1
\]

and the geometrically small high-mode tail. Hence the union of these positive activity domains is exactly the strict Haar-stable region. Optimizing the real reference does not reach a phase with \(\operatorname{Re}f_m>1\).

## A physical corner witness

Use the radii and order of limits from the old [fixed-radius corner criterion](../../n4-sym-index-dressed-entropy/work/corner-positive-pressure-criterion.md). Fix \(0<c<\pi^2\), \(\kappa>1\), and then let the auxiliary parameter \(\theta\) be large, while keeping it fixed before taking gauge rank to infinity:

\[
\eta=\theta^{-\kappa},\quad
Q=U=e^{-\eta/2},\quad
V=e^{-\theta},\quad
H=e^{-c/\theta},\quad
R=\frac{VH}{QU}=e^{-\theta-c/\theta+\eta}.
\tag{17}
\]

The following point lies on the exact original radius torus:

\[
\boxed{
x_1=-Q,\qquad x_2=iU,\qquad
x_3=R e^{i\pi/6},\qquad p=V,
\qquad q=H e^{-i\pi/3}.
}
\tag{18}
\]

Indeed \(x_1x_2x_3/p=(-i)QU(R/V)e^{i\pi/6}=He^{-i\pi/3}\). Every physical fugacity has modulus less than one. There is no exterior continuation or independent choice of the dependent angular phase.

At this point set

\[
K_1=\frac{(1-iU)(1-Re^{i\pi/6})}
{(1-V)(1-He^{-i\pi/3})}.
\tag{19}
\]

As \(\theta\to\infty\),

\[
K_1\longrightarrow
\frac{1-i}{1-e^{-i\pi/3}}
=\frac{1-\sqrt3}{2}
-i\frac{1+\sqrt3}{2}.
\tag{20}
\]

Since \(f_1-1=-(1+Q)K_1\), it follows that

\[
\boxed{
\gamma(\theta):=\operatorname{Re}(f_1-1)
=\sqrt3-1+O_{c,\kappa}(\theta^{-1}).
}
\tag{21}
\]

The first-mode instability is therefore bounded away from zero at a fixed legal phase for every sufficiently large \(\theta\). In the auxiliary-scalar reference of [cohomological-assembly.md](cohomological-assembly.md), where the real reference scalar is \(x_1=-Q\), its activity already satisfies

\[
|H_1(s)|\ge\operatorname{Re}H_1(s)
=1-(1-s)\operatorname{Re}K_1
\ge1+\frac{\sqrt3-1}{4}(1-s)
\tag{22}
\]

for sufficiently large \(\theta\), uniformly over every \(s\in(0,1)\). Thus choosing \(s\) near one approaches the activity boundary from the wrong side. Equation (15), rather than a putative geometric-series estimate past that boundary, describes the optimized positive occupation model.

## Explicit pressure floor

The instability (21) gives a direct lower bound on \(\mathcal V_N\), without a saddle selection or an assumed matrix-model variational principle. Let

\[
w(\varphi)=1+\cos\varphi
\]

be a probability density relative to normalized flat circle measure. Its Fourier moments are \(\mu_1=1/2\), \(\mu_m=0\) for \(m\ge2\). Apply Jensen's inequality to the Weyl formula for (2), using the product density \(\prod_{j=1}^Nw(\varphi_j)\). The logarithmic pair energy is integrable, including the zero of \(w\), and the elementary circle Fourier expansion gives

\[
\mathbb E\log|e^{i\varphi}-e^{i\psi}|^2=-\frac12.
\]

Also

\[
\mathbb E X_m=N+N(N-1)|\mu_m|^2,
\qquad 0\le\int w\log w\le\log2.
\]

Keeping the complete source, the original singlet subtraction, and the Weyl normalization yields the finite-rank bound

\[
\boxed{
\log\mathcal V_N(f)
\ge\frac{N(N-1)}4\bigl(\operatorname{Re}f_1-1\bigr)
 +(N-1)\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}
 -N\log2-\log N!.
}
\tag{23}
\]

For each fixed \(\theta\), the source sum in (23) is finite and independent of rank. Hence (9), (21), and (23) prove

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\mathcal M_N(b_N;f_{\theta})
\ge\frac{\gamma(\theta)}4
=\frac{\sqrt3-1}{4}+O_{c,\kappa}(\theta^{-1})
}
\tag{24}
\]

for every sequence of positive real Macdonald references \(b_N\). In particular, once \(\theta\) is sufficiently large the lower bound is at least \((\sqrt3-1)/8\). The same pressure floor holds for the original gauge-modulus estimator itself.

The neighborhood can have fixed positive width independently of large \(\theta\). Let each of the four independent physical phases differ from (18) by at most

\[
\delta=1/4096.
\tag{24a}
\]

The dependent \(q\)-phase differs by at most \(4\delta\); its absolute argument therefore lies between \(\pi/4\) and \(5\pi/12\). Consequently \(|1-q|\ge1/2\), uniformly in \(H\le1\). At sufficiently large \(\theta\), also \(|p|,|x_3|\le1/2\), and hence \(|1-p|\ge1/2\). For

\[
F=(x_1-1)\frac{(1-x_2)(1-x_3)}{(1-p)(1-q)},
\]

direct differentiation in the four independent phases gives the respective bounds \(60,60,56,72\). They follow from \(|F|\le24\), \(|q/(1-q)|\le2\), and \(|p/(1-p)|\le1\), with the direct numerator derivative included. Thus the total phase variation is at most \(248\delta=31/512\). Since the central value in (21) eventually exceeds \(3/8\), throughout this fixed box

\[
\operatorname{Re}(f_1-1)>\frac38-\frac{31}{512}>\frac14.
\tag{24b}
\]

For each fixed \(\theta\), the remaining source term in (23) is bounded uniformly on the box. Its normalized phase volume is \((\delta/\pi)^4>0\). Therefore every phase-dependent and rank-dependent choice of positive real Macdonald reference obeys

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\int_{\mathbb T^4}\mathcal M_N(b_N(\boldsymbol\varphi);f_{\theta,\boldsymbol\varphi})
\,\frac{d^4\boldsymbol\varphi}{(2\pi)^4}
\ge\frac1{16}
}
\tag{24c}
\]

for every sufficiently large fixed \(\theta\). The same bound holds with \(\mathcal M_N\) replaced by \(\mathcal V_N\), or with the phase integral replaced by a supremum. Shrinking a neighborhood at fixed \(\theta\) also recovers the sharper pointwise lower bound \(\gamma(\theta)/4\) for its full phase integral. Thus the obstruction survives the actual phase averaging in a Cauchy modulus estimate; it is not an isolated phase of zero measure.

## Consequence for the corner criterion

The cited corner criterion constructs an exact gravitational surplus

\[
G(\theta,\theta^{-\kappa})
=\frac{4a^2\sqrt c}{\theta}
\left(\frac{\pi}{\sqrt{1+4a}}-\sqrt c\right)
+o(\theta^{-1})
\tag{25}
\]

for fixed admissible \(a,c\). An upper bound \(o(\theta^{-1})\) on the true, already-signed coefficient-norm pressure would be sufficient for a counterexample at one fixed large \(\theta\). Equations (24)–(25) show that an estimate obtained by taking absolute values of the exact Macdonald occupations cannot supply that bound: its best possible pressure has a strictly positive limiting floor.

This complements the old [critical finite paired-entry obstruction](../../n4-sym-index-dressed-entropy/work/ward-native-critical-paired-transfer-43.md), which prevents a strict improvement below \(\pi^2\) by estimating local Pieri pairs separately. The present argument includes the complete finite-rank occupation kernels and optimizes the positive reference itself. It identifies a different necessary cancellation: the phases of the complete occupation weights must still be retained after the reference is selected.

The full signed trace may cancel the positive floor in (24); no lower bound on that trace is inferred. In particular, this result neither validates nor refutes the generic full-bath positivity conjecture from [the earlier packet note](../../n4-sym-index-dressed-entropy/work/ward-native-normalized-packet-conjecture-30.md). That conjecture reorganizes source, endpoint, and bath sums before the coefficient norm, and is not the occupation modulus in (6). A successful corner estimate must keep such an additional signed assembly, or use a contour argument that improves on the gauge modulus. The auxiliary real reference alone does not do so.
