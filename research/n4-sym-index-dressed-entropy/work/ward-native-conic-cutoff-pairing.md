# Complete conic pairing with the native cutoff

The complete mixed baseline matrix admits an exact paired conic representation. The hook normalization of the two boards becomes one diagonal metric inside the trace. The finite gauge cutoff can then be moved to the common bath endpoint by multiplying each active lattice line by one explicit scalar. This modification preserves shuffle multiplication, so it is compatible with merging source insertions before estimation.

The scalar on each allowed line has joint coefficient norm at most $(1+U)/(1-H)$. This does not bound the paired conic trace: its weighted transpose and the shared bath sum remain coupled. No cancellation of the bulk R-matrix network by unitarity is assumed. The deductions below await independent review.

## Parameter and source map

Use native parameters $(h,u)$ for the ordinary Macdonald functions, and let $q$ grade the bath. The physical specialization is $h=quw$. The three sizes are different:

* $N$ is the gauge cutoff.
* $n=|\nu|$ is the bath degree.
* $r=|\lambda|-|\nu|$ is the active source degree and the side length of the conic lattice.

Write

\[
\begin{aligned}
c_\lambda&=\prod_{s\in\lambda}(1-h^{a(s)}u^{l(s)+1}),&
c'_\lambda&=\prod_{s\in\lambda}(1-h^{a(s)+1}u^{l(s)}),\\
b_\lambda&=c_\lambda/c'_\lambda,&
\langle P_\lambda,P_\lambda\rangle_{h,u}&=b_\lambda^{-1}.
\end{aligned}
\tag{1}
\]

For a source alphabet $A$, define the multiplication operator

\[
\Gamma(A)=M_{\operatorname{Exp}[(1-u)AX/(1-h)]}.
\]

The Macdonald product and skew formulas give, with matrix rows indexed by the output partition,

\[
\Gamma(A)_{\lambda\nu}=Q_{\lambda/\nu}[A],
\qquad
\Gamma(B)^\dagger_{\nu\lambda}=P_{\lambda/\nu}[B].
\tag{2}
\]

Here $Q_{\lambda/\nu}=(b_\lambda/b_\nu)P_{\lambda/\nu}$, and $\dagger$ is the bilinear Macdonald adjoint, fixing all parameter coefficients. For example, expanding the Cauchy multiplier gives
\[
[P_\lambda]\bigl(\Gamma(A)P_\nu\bigr)
=\sum_\eta b_\eta P_\eta[A]f^\lambda_{\eta,\nu}
=Q_{\lambda/\nu}[A],
\]
which verifies the orientation in (2).

Let $\mathsf D|\nu\rangle=|\nu|\,|\nu\rangle$ and

\[
R_{N,\lambda}
=\prod_{(i,j)\in\lambda}
\frac{1-h^{j-1}u^{N-i+1}}{1-h^ju^{N-i}},
\qquad
\mathsf R_N|\lambda\rangle=R_{N,\lambda}|\lambda\rangle.
\tag{3}
\]

The product is interpreted rationally; it vanishes when $\ell(\lambda)>N$. Define

\[
\mathcal T_N(A,B)
=\operatorname{Tr}\bigl(q^{\mathsf D}\Gamma(B)^\dagger
\mathsf R_N\Gamma(A)\bigr)
=\sum_{\nu\subseteq\lambda}
q^{|\nu|}R_{N,\lambda}
Q_{\lambda/\nu}[A]P_{\lambda/\nu}[B].
\tag{4}
\]

This is the complete paired source, including every bath partition. Each fixed bath and source coefficient is a finite sum.

For the mixed baseline matrix, put $\chi=(1-h)/(1-u)$ plethystically and
\[
H_N(h,u)=
\frac{(h;h)_\infty}{(u;u)_N(u^Nh;h)_\infty}.
\]
Then the exact bridge from [the cofactor trace](corner-cofactor-procesi-trace.md), with its variables renamed to native notation, is

\[
\boxed{
\sum_{\alpha,\beta}\mathcal B_{N;\alpha\beta}
s_\alpha[X]s_\beta[Y]
=H_N(h,u)\,\mathcal T_N(\chi X,\chi Y).
}
\tag{5}
\]

Indeed, $\Gamma(\chi X)=M_{\operatorname{Exp}[XZ]}
=\sum_\alpha s_\alpha[X]M_{s_\alpha[Z]}$. The trace forces $|\alpha|=|\beta|$. Thus (5) identifies the full mixed matrix, not only a single skew coefficient.

## Conic board and hook normalization

In the notation of Garbali–Gunna, set $(q_{\rm GG},t_{\rm GG})=(h,u)$ and replace their lattice size by $r$. Their conic element is the color-weighted trace
\[
T_r(x;z,w)=
\operatorname{Tr}_{V^{\otimes r}}
\bigl(D_{\rm color}^{\otimes r}W_r(x)\bigr),
\tag{6}
\]
where $D_{\rm color}$ has entries $z_0,z_1,\ldots,z_b,-w_1,\ldots,-w_f$, and $W_r(x)$ is the vacuum partial matrix element of the square R-matrix network at the two spectral sets $(x_i)$ and $(hx_i)$. There is no additional $r!$ normalization. The trace is first taken as a rational function of generic spectral parameters.

Use the source alphabet
\[
A=w-z-\frac{h-u}{1-u}z_0.
\]
For arbitrary formal $A$, one can first take $z_0=z=0,w=A$ and then extend plethystically. Write $\rho$ for the paper's shuffle representation:
\[
\rho(F_r)_{\lambda\nu}
=d_{\lambda/\nu}\operatorname{ev}_{\lambda/\nu}F_r.
\]
These conventions and the skew normalization are [Garbali–Gunna, Definition 5.9, Lemma 6.4, and Theorem 6.5](https://arxiv.org/html/2312.06138v2#S6.SS2).

The evaluation is the regularized whole-kernel evaluation. In each skew row set $x_{(i,j)}=h^{j-1}y_i$ with independent $y_i$, simplify the complete rational shuffle element, and only then set $y_i=u^{1-i}$. This is the row-first prescription of [their Section 3.3](https://arxiv.org/pdf/2312.06138v2). It is not a prescription for taking absolute values of individual singular vertex weights.

Put
\[
\gamma=\frac{u-h}{(1-h)(1-u)},
\qquad
\delta_\lambda=h^{-n(\lambda')}c'_\lambda,
\qquad
\mathsf L(A)=\sum_{r\ge0}\gamma^r\rho(T_r(A)).
\tag{7}
\]
The cited skew formula gives the exact similarity
\[
P_{\lambda/\nu}[A]
=\frac{\delta_\lambda}{\delta_\nu}\mathsf L(A)_{\lambda\nu},
\qquad
\Gamma(A)
=(b\delta)\mathsf L(A)(b\delta)^{-1}.
\tag{8}
\]
The factors $d_{\lambda/\nu}$ are already included in $\rho$; inserting them a second time would change (8).

Define the diagonal metric
\[
\mathsf W_\lambda=b_\lambda\delta_\lambda^2
=c_\lambda c'_\lambda h^{-2n(\lambda')},
\qquad
L^\sharp=\mathsf W^{-1}L^{\mathsf T}\mathsf W.
\tag{9}
\]
The transpose fixes parameter coefficients. This is a bilinear weighted transpose, with no Hermitian positivity assertion. Substituting (8) into (4), and commuting diagonal factors inside the trace, proves

\[
\boxed{
\mathcal T_N(A,B)
=\operatorname{Tr}\bigl(
q^{\mathsf D}\mathsf L(B)^\sharp
\mathsf R_N\mathsf L(A)
\bigr).
}
\tag{10}
\]

In particular, the exact prefactor for two raw degree-$r$ boards is
\[
\gamma^{2r}\frac{\mathsf W_\lambda}{\mathsf W_\nu}\,
\rho(T_r(A))_{\lambda\nu}
\rho(T_r(B))_{\lambda\nu}.
\tag{11}
\]
Equation (11) specifies how the hook factors belong to the paired kernel. They are not estimated separately.

## Cutoff on the active lines

Define the scalar line factor
\[
f_N(x)=\frac{1-u^Nx}{1-hu^{N-1}x}
\]
and the multiplication of a degree-$r$ shuffle kernel by
\[
\mathfrak d_N(F_r)(x_1,\ldots,x_r)
=F_r(x_1,\ldots,x_r)\prod_{a=1}^r f_N(x_a).
\tag{12}
\]
This operation is understood in the rationally enlarged shuffle space. Directly from the subset definition of the shuffle product,
\[
\mathfrak d_N(F*G)=\mathfrak d_N(F)*\mathfrak d_N(G):
\tag{13}
\]
every summand receives the same product of scalar factors on all its variables.

For every skew transition $\nu\subseteq\lambda$, equation (3) gives
\[
R_{N,\lambda}
=R_{N,\nu}\prod_{s\in\lambda/\nu}f_N(\chi_s),
\qquad \chi_{(i,j)}=h^{j-1}u^{1-i}.
\tag{14}
\]
This identity also holds when an endpoint is outside the cutoff. The first new box in row $N+1$ contributes the zero numerator $1-u^Nu^{-N}$; if the lower endpoint is already excluded, both cutoff eigenvalues vanish.

Consequently, without dividing by $\mathsf R_N$,
\[
\mathsf R_N\rho(F_r)=
\rho(\mathfrak d_NF_r)\mathsf R_N.
\tag{15}
\]
Write
\[
\mathsf L_N(A)=
\sum_{r\ge0}\gamma^r\rho(\mathfrak d_NT_r(A)).
\]
The complete paired kernel is therefore

\[
\boxed{
\mathcal T_N(A,B)
=\operatorname{Tr}\bigl(
q^{\mathsf D}\mathsf L(B)^\sharp
\mathsf L_N(A)\mathsf R_N
\bigr).
}
\tag{16}
\]

In (16), $R_{N,\nu}$ stays on the common bath partition. The cutoff modification on the active $r\times r$ board is just one scalar per spectral line, independent of its internal color. Thus the cutoff can be composed with the full mixed Cauchy/conic kernel while preserving the paired trace.

The ordinary source-joining identity and its cutoff version also remain exact:
\[
\mathsf L(A+B)=\mathsf L(A)\mathsf L(B),
\qquad
\mathsf L_N(A+B)=\mathsf L_N(A)\mathsf L_N(B).
\tag{17}
\]
For the first identity use the skew branching rule together with (8), so the endpoint factors telescope at each intermediate partition. The second follows from (13). This is the compatibility with merged endpoint shuffle insertion.

## Scalar estimate and algebraic pairing

For an allowed active box $(i,j)$, $i\le N$,
\[
f_N(\chi_{(i,j)})
=\frac{1-h^{j-1}u^{N-i+1}}
{1-h^ju^{N-i}},
\]
and hence, at strict radii $H,U<1$,
\[
\boxed{
\|f_N(\chi_{(i,j)})\|_{H,U}
\le\frac{1+H^{j-1}U^{N-i+1}}
{1-H^jU^{N-i}}
\le\frac{1+U}{1-H}.
}
\tag{18}
\]
The product of the active scalar factors therefore costs at most $((1+U)/(1-H))^r$ at a fixed allowed transition. This bounds only those factors, not the transition's hook metric or conic matrix element.

The weighted transpose in (9) gives a useful exact bulk identity before the cutoff modification:
\[
\mathsf L(B)^\sharp\mathsf L(A)
=\operatorname{Exp}\!\left[\frac{1-u}{1-h}AB\right]
\mathsf L(A)\mathsf L(B)^\sharp.
\tag{19}
\]
This follows by conjugating the Cauchy vertex-operator commutation relation for $\Gamma$ through (8). The finite-cutoff target is instead the product $\mathsf L(B)^\sharp\mathsf L_N(A)$ in (16); equation (19) alone does not replace it by a scalar.

For the completed native Ward packet, the same all-source identity permits the prescribed plethystic replacements $A\mapsto A/(1-u)$ and $B\mapsto-(1-q)B$, followed by its external Cauchy factor $\Pi_h$. These replacements act on the source alphabets; neither the conic lattice size $r$ nor the shared bath degree $n$ is replaced by the gauge cutoff $N$.

## Parameter inversion

There is an exact alternative presentation of the second board. Let $\iota$ mean simultaneous inversion $(h,u)\mapsto(h^{-1},u^{-1})$, with all contents inverted, and put
\[
\tau_\lambda=h^{n(\lambda')}u^{-n(\lambda)}
=\prod_{s\in\lambda}\chi_s.
\]
Direct inversion of the hook products in (1) gives
\[
b_\lambda^\iota=(h/u)^{|\lambda|}b_\lambda,
\qquad
\delta_\lambda^\iota=(-h^{-1})^{|\lambda|}
\tau_\lambda\delta_\lambda,
\qquad
\gamma^\iota=-\gamma.
\tag{20}
\]
Ordinary Macdonald $P_\lambda$, and therefore their skew coproduct coefficients, are invariant under this simultaneous inversion. Applying (8) at the two parameter choices yields, for the raw shuffle-representation board,
\[
\boxed{
\rho^\iota(T_r^\iota(A))_{\lambda\nu}
=h^r\frac{\tau_\nu}{\tau_\lambda}
\rho(T_r(A))_{\lambda\nu}.
}
\tag{21}
\]
Equivalently the prefactor is $\prod_{s\in\lambda/\nu}h/\chi_s$. The metric and line factor transform by
\[
\mathsf W_\lambda^\iota
=(hu)^{-|\lambda|}\tau_\lambda^2\mathsf W_\lambda,
\qquad
f_N^\iota(x^{-1})=(h/u)f_N(x).
\tag{22}
\]

These are rational algebraic folding identities. They do not identify the second board with the inverse R-matrix network, and do not transfer a coefficient norm from an inverted parameter chamber. The prescribed dual operation for the complete paired kernel remains (9).

## Remaining estimate

Equations (5), (10), and (16) give an exact all-source map from the mixed baseline matrix to the conic trace, including its hook normalization, common bath weight, and finite gauge cutoff. Equation (13) permits source merging before estimation, and (18) controls the added scalar cutoff factors.

The unresolved object is the complete weighted pairing $\mathsf L(B)^\sharp\mathsf L_N(A)$ inside the bath trace. Neither a norm for this paired operator nor a bound for the full mixed baseline matrix is established here. In particular, the scalar line estimate does not justify separate absolute estimates of the hook metric, individual vertices, or the two endpoint sums.

The complementary [finite-color fusion and projection bound](ward-native-colour-fusion.md) concerns the color space. The scalar line insertion proved here is not an identification with a fused Cartan R-matrix boundary.
