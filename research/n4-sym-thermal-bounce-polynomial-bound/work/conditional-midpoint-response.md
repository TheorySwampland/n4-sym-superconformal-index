# Conditional midpoint response and the paired boundary functional

The residual thermal tangent admits a positive local source representation that is more specific than an inverse Kubo–Mori formula. Its source is the completely positive midpoint coarse-graining map dual to Petz recovery. The sandwiched Rényi derivative tests this source against an explicitly centered thermal-side escort. The common boundary connection, retained for both states together, is a joint correlation functional with both partial traces exactly zero.

These identities remove explicit spectator-volume and artificial near-one prefactors from the local quantities that must be estimated. They do not prove the required interacting conditional clustering or unequal-state escort bounds. In particular, the positivity of the conditional source kernel does not turn an unweighted thermal two-point bound into a local modular estimate.

The calculation is exact at a common finite regulator. Its continuum targets and actual SYM contact cancellations are specified below and in [paired-boundary-ope.md](paired-boundary-ope.md). The new derivation remains subject to separate review.

## The midpoint coarse-graining map

Let $\mathsf R$ be a faithful global thermal density matrix and $\rho=\operatorname{Tr}_{B^c}\mathsf R$ its ball restriction. For a Hermitian global source $V$, put $V^c=V-\operatorname{Tr}(\mathsf RV)$. Define

\[
\boxed{
\mathcal E_B(X)=\rho^{-1/2}
\operatorname{Tr}_{B^c}(\mathsf R^{1/2}X\mathsf R^{1/2})
\rho^{-1/2}.
}
\tag{1}
\]

This map is completely positive, unital, and state preserving:

\[
\mathcal E_B(1)=1,
\qquad \operatorname{Tr}[\rho\mathcal E_B(X)]=\operatorname{Tr}(\mathsf RX).
\tag{2}
\]

It generally does not fix a local observable $A\otimes1$. It is therefore not a conditional expectation onto the local algebra. Calling it a midpoint coarse-graining map does not assume that tracing out the complement commutes with imaginary-time evolution.

The identities do not require a physical gauge-theory Hilbert space to factor across the cut. For a finite algebra inclusion $\mathcal N\subset\mathcal M$ with a faithful tracial convention, replace the partial trace by the trace-preserving conditional expectation $E_{\mathcal N}$, set $\rho=E_{\mathcal N}(\mathsf R)$, and define $\mathcal E_B(X)=\rho^{-1/2}E_{\mathcal N}(\mathsf R^{1/2}X\mathsf R^{1/2})\rho^{-1/2}$. The same CP, adjoint, and gradient identities follow with the compatible traces. Equivalently one can use the finite central-block decomposition. This is an algebraic formulation for a regulated gauge-invariant local algebra; it does not identify a particular regulator with the continuum SYM net.

The thermal residual from [thermal-scale-marginal-dressing.md](thermal-scale-marginal-dressing.md) restricts exactly to

\[
\boxed{
\delta_\rho^{\rm mid}
=-\beta\rho^{1/2}E_V\rho^{1/2},
\qquad E_V=\mathcal E_B(V^c),\quad\operatorname{Tr}\rho E_V=0.
}
\tag{3}
\]

Its logarithmic score is a local modular filter of this source. If $K_\rho=-\log\rho$ and

\[
m(u)=\frac{u/2}{\sinh(u/2)},\qquad m(0)=1,
\]

then

\[
\boxed{
\Omega_\rho^{-1}(\delta_\rho^{\rm mid})
=-\beta\,m(\operatorname{ad}_{K_\rho})E_V.
}
\tag{4}
\]

The real modular-time kernel is $(\pi/2)\operatorname{sech}^2(\pi t)$, a positive probability density. Equation (4) follows entry by entry from the ratio of the geometric and logarithmic means of the local eigenvalues of $\rho$. The exact local BKM Fisher norm is

\[
\begin{aligned}
I_\rho^{\rm mid}
&=\beta^2\operatorname{Tr}\left[
\rho^{1/2}E_V\rho^{1/2}
 m(\operatorname{ad}_{K_\rho})E_V\right]\\
&\leq\boxed{\beta^2\operatorname{Tr}(\rho^{1/2}E_V\rho^{1/2}E_V).}
\end{aligned}
\tag{5}
\]

This is a positive local source covariance. It retains the exact conditional map before any spatial integration or norm estimate.

## Midpoint contraction and its limitation

For a state $\omega$, write

\[
\langle X,Y\rangle_{\omega,1/2}
=\operatorname{Tr}(\omega^{1/2}X^*\omega^{1/2}Y).
\tag{6}
\]

The inclusion $J_B(A)=A\otimes1$ is a contraction from the local midpoint Hilbert space to the global one:

\[
\boxed{\|J_B(A)\|_{\mathsf R,1/2}\leq\|A\|_{\rho,1/2}.}
\tag{7}
\]

At a finite-dimensional complement, twirl $\mathsf R$ by its unitary group. The resulting state is $\rho\otimes1/d$. Joint concavity of $\operatorname{Tr}A^*X^{1/2}AY^{1/2}$, applied with $X=Y=\mathsf R$, gives (7), since the observable commutes with the twirling unitaries. The required concavity is [Lieb, *Convex trace functions and the Wigner–Yanase–Dyson conjecture*](https://doi.org/10.1016/0001-8708(73)90011-X). Limits can be taken in the midpoint Hilbert-space completion whenever the stated forms converge.

Equation (1) is precisely the Hilbert adjoint of this inclusion:

\[
\langle\mathcal E_B(X),A\rangle_{\rho,1/2}
=\langle X,J_B(A)\rangle_{\mathsf R,1/2}.
\tag{8}
\]

Thus it is also contractive in the corresponding midpoint norms. For a compact source this recovers

\[
\|E_V\|_{\rho,1/2}^2
\leq\langle V^c(\beta/2)V^c(0)\rangle_\beta.
\tag{9}
\]

For the spatially uniform source, the right side is extensive and is not the quantity to carry into the flat limit. The local left side must be retained. Equations (1), (7), and (8) do not by themselves prove that it stays finite as the global source expands.

## Positive conditional source kernel

For the actual renormalized marginal density, define

\[
E_x=\mathcal E_B\bigl(M_s(0,x)-\langle M_s\rangle_\beta\bigr),
\]

initially with spatial smearing and the common regulator. The source kernel is

\[
\boxed{\mathcal K_B(x,y)=\langle E_x,E_y\rangle_{\rho,1/2}.}
\tag{10}
\]

It is positive semidefinite. For $V(w)=\int w(x)M_s(0,x)d^3x$,

\[
\|E_{V(w)}\|_{\rho,1/2}^2
=\int d^3x\,d^3y\,\overline{w(x)}\mathcal K_B(x,y)w(y).
\tag{11}
\]

Its diagonal has the exact variational characterization

\[
\boxed{
\mathcal K_B(x,x)=
\sup_{A\ne0}
\frac{|\langle M_s(\beta/2,x)A(0)\rangle_{\beta,c}|^2}
{\operatorname{Tr}(\rho^{1/2}A^*\rho^{1/2}A)}.
}
\tag{12}
\]

Centering the test $A$ is harmless. Equation (12) includes the full local operator supremum with its explicit midpoint modular denominator. It cannot be replaced by an ordinary two-point estimate for one selected local probe.

A concrete volume-free sufficient condition is

\[
\Xi_B:=\int_{\mathbb R^3}\sqrt{\mathcal K_B(x,x)}\,d^3x<\infty.
\tag{13}
\]

Then $E_{V(w_L)}$ converges in the local midpoint Hilbert space for any bounded exhaustion $w_L\to1$, by the Bochner triangle estimate, and

\[
\boxed{\|E_{V(1)}\|_{\rho,1/2}\leq\Xi_B,
\qquad I_\rho^{\rm mid}\leq\beta^2\Xi_B^2.}
\tag{14}
\]

This is an actual localized thermal correlation criterion, without a global partition function or volume factor. It is stronger than ordinary clustering because of the denominator in (12). The criterion is not assumed to hold for SYM: proving a polynomial bound on this conditional kernel is one of the remaining dynamical tasks.

## The thermal-side escort

Let $\sigma$ be the local vacuum reference, $q>1$, and set

\[
\gamma=\frac{q-1}{q},\quad r=\gamma/2,
\quad A=\sigma^{-r},\quad X=A\rho A,
\quad Z_q=\operatorname{Tr}X^q.
\tag{15}
\]

The derivative with respect to the first state has gradient

\[
G_\rho=\frac{q}{(q-1)Z_q}AX^{q-1}A.
\tag{16}
\]

Define the normalized thermal-side escort

\[
\boxed{
\tau_q=\frac{(\rho^{1/2}\sigma^{-\gamma}\rho^{1/2})^q}{Z_q}.
}
\tag{17}
\]

It is unitarily equivalent to the usual sandwiched escort $X^q/Z_q$ on supports, but its placement relative to the thermal midpoint is different. The identity
$Y^*(YY^*)^{q-1}Y=(Y^*Y)^q$, with $Y=A\rho^{1/2}$, gives

\[
\rho^{1/2}G_\rho\rho^{1/2}=\frac q{q-1}\tau_q.
\]

Therefore the exact residual thermal contribution to the paired derivative is

\[
\boxed{
\mathcal J_q^{\rm mid}
=-\beta\frac q{q-1}\operatorname{Tr}[(\tau_q-\rho)\mathcal E_B(V)].
}
\tag{18}
\]

The mean subtraction is exact; no thermal partition normalization term is missing.

There is an equivalent global state interpretation. The dual map of (1) is the CPTP Petz recovery map

\[
\mathcal R_B(\tau)=\mathsf R^{1/2}
[\rho^{-1/2}\tau\rho^{-1/2}\otimes1]\mathsf R^{1/2},
\qquad \mathcal R_B(\rho)=\mathsf R.
\tag{19}
\]

It is generally not a right inverse of the partial trace on arbitrary states. Equation (18) becomes

\[
\mathcal J_q^{\rm mid}
=-\beta\frac q{q-1}\operatorname{Tr}
[(\mathcal R_B(\tau_q)-\mathsf R)V].
\tag{20}
\]

Data processing gives
$\widetilde D_\alpha(\mathcal R_B(\tau_q)\Vert\mathsf R)
\leq\widetilde D_\alpha(\tau_q\Vert\rho)$ for $\alpha\geq1/2$.
This localizes the information cost of the recovered state. It does not bound the expectation of the unbounded spatially uniform $V$ without (13) or another weighted correlation estimate.

## Centering removes the artificial near-one loss

Put

\[
P_q=G_\rho-\frac q{q-1}1,
\qquad
Y_q=\rho^{1/2}P_q\rho^{1/2}
=\frac q{q-1}(\tau_q-\rho).
\tag{21}
\]

Then $\operatorname{Tr}\rho P_q=0$, and the thermal contribution has the exact positive-source bound

\[
\boxed{
|\mathcal J_q^{\rm mid}|
\leq\beta\,\|E_V\|_{\rho,1/2}\,
\|P_q\|_{\rho,1/2}.
}
\tag{22}
\]

The second factor is explicitly

\[
\|P_q\|_{\rho,1/2}^2
=\operatorname{Tr}(\rho^{-1/4}Y_q\rho^{-1/4})^2.
\tag{23}
\]

At each finite regulator it has a regular $q\downarrow1$ limit. Direct differentiation of (17) at one gives

\[
\tau_1'=\rho^{1/2}[\log\rho-\log\sigma-D(\rho\Vert\sigma)]\rho^{1/2},
\]

and hence

\[
\boxed{P_1=\log\rho-\log\sigma-D(\rho\Vert\sigma).}
\tag{24}
\]

Thus (22) has no necessary $1/(q-1)$ divergence. It retains a relative modular-log variance at order one and the thermal-side escort weight at higher order. Uniform boundedness of (23) in the continuum or in rank is additional information, not a consequence of this algebraic cancellation.

## Exact paired boundary cancellation

Let $\mathsf S$ be the global vacuum density matrix at the regulator, with local restriction $\sigma$. It need not be globally faithful for the following commutator formulas. Let

\[
\mathcal L_{\sigma,r}=D(\sigma^{-r}),\qquad
G_\sigma=\frac{q}{(q-1)Z_q}
\mathcal L_{\sigma,r}
[\rho AX^{q-1}+X^{q-1}A\rho].
\tag{25}
\]

The Fréchet map is self-adjoint for the trace pairing. These are the exact gradients of the normalized sandwiched divergence, so common local unitary invariance gives

\[
\boxed{[\rho,G_\rho]+[\sigma,G_\sigma]=0.}
\tag{26}
\]

For a common global connection generator $K$, the paired derivative of the restrictions is

\[
\boxed{
\mathcal J_q^{K}=\operatorname{Tr}(K\mathfrak C_q),
\qquad
\mathfrak C_q=-i\bigl([\mathsf R,G_\rho\otimes1]
+[\mathsf S,G_\sigma\otimes1]\bigr).
}
\tag{27}
\]

Its two partial traces vanish exactly:

\[
\boxed{\operatorname{Tr}_{B^c}\mathfrak C_q=0,
\qquad\operatorname{Tr}_{B}\mathfrak C_q=0.}
\tag{28}
\]

The first identity is (26); the second is cyclicity of the local partial trace for each local gradient. In the finite-algebra formulation the invariant statement is that $\mathfrak C_q$ annihilates $\mathcal N+\mathcal N\prime$: local-unitary covariance treats $\mathcal N$, while $[G_\rho,Y]=[G_\sigma,Y]=0$ treats every $Y\in\mathcal N\prime$. No physical tensor factorization is needed for this annihilation statement. Therefore (27) annihilates every generator localized wholly on either side of the cut, as well as the identity. The common boundary contribution is a joint correlation functional. Bounding the thermal and vacuum commutators separately discards (28).

For the actual thermal-scale connection, microcausality reduces (27) to the causal boundary region already specified in the dressing note. More strongly, (28) annihilates every regulated local composite/contact operator whose full support lies on one side of the cut. This is the exact cancellation available before estimating the near-boundary OPE. The [paired boundary analysis](paired-boundary-ope.md) records which actual SYM Wilson coefficients this removes and why a two-point variance subtraction is not an adequate replacement for (27).

## Full residual derivative and surviving weights

The reference gradient has $\operatorname{Tr}\sigma G_\sigma=-1$; define $Q_q=G_\sigma+1$. Let $\delta_\sigma^{\rm vac}$ be the now-controlled uniform vacuum residual, and retain the common causal boundary source $\mathcal A_{\beta,\partial}$. The complete residual derivative is

\[
\boxed{
\partial_s\widetilde D_q
=-\beta\langle E_V,P_q\rangle_{\rho,1/2}
+\delta_\sigma^{\rm vac}(Q_q)
+\operatorname{Tr}(\mathcal A_{\beta,\partial}\mathfrak C_q).
}
\tag{29}
\]

The identity is at the common regulator and fixed local algebra; passing to the intended continuum/flat pair requires estimates on these same terms. Its first term uses the positive conditional kernel (10), its second uses the protected vacuum tangent together with an unequal-state local gradient, and its third retains both states in (27).

For example, the established vacuum BKM bound gives

\[
|\delta_\sigma^{\rm vac}(Q_q)|
\leq\sqrt{I_\sigma^{\rm vac}}
\left[\int_0^1\operatorname{Tr}
\sigma^tQ_q\sigma^{1-t}Q_q\,dt\right]^{1/2}.
\tag{30}
\]

The second factor is not controlled by the vacuum Hessian theorem. At $q=1$ it is the BKM $\chi^2$ separation of $\rho$ from $\sigma$. Likewise the thermal-side factor (23) depends on the unequal state pair. These explicit weights prevent a mistaken replacement of the thermal escort by a homogeneous Gibbs state.

## Scope

The new reduction supplies a CP conditional midpoint source, its positive local kernel and exact operator supremum, a normalized thermal-side escort/Petz-recovered-state formula, and a boundary functional with both marginals zero. These are sharper structures than the earlier unconditioned extensive susceptibility or separate source-norm estimates. The common source and its state-independent contacts cancel in the exact paired functional before any ultraviolet bound.

The actual SYM estimates still missing are a regulator-uniform conditional kernel bound such as (13), control of the unequal-state gradient weights (23) and (30), and the cross-cut boundary functional (27). Ordinary thermal clustering, protected vacuum normalization, and a signed thermal-minus-vacuum two-point function do not prove them. The accompanying OPE calculation identifies exact cancellations and the surviving boundary-layer data without asserting that these remaining conditions hold.
