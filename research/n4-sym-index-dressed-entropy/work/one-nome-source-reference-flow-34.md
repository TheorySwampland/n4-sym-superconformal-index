# Exact source flow and scalar reference

Date: 2026-10-23. The nome Ward flow closes after taking the complete power-sum source trace, but its characteristics preserve the original Haar letter. Thus this scalar equation is an exact change of reference, not an additional confinement theorem. A geometric source can also be absorbed into a two-parameter Macdonald reference with its full finite norm. This removes a chosen source mode exactly. Any subsequent bound that separately takes the absolute reference density and the absolute source kernel still fails at every mode where the actual Haar letter has real part above one.

These identities retain the complete source and the adjoint subtraction. They identify what further cancellation a useful reference change must preserve. The derivation is new and awaits separate review.

## Complete traced flow

Use the normalized operator of [the Whittaker trace](one-nome-whittaker-trace-31.md), with the differential identity from [the nome flow](one-nome-whittaker-flow-33.md). Set

\[
c_m=1-p^m,\qquad
Z_N(p,h)=\operatorname{Tr}(D_N(p)H_h),\qquad
H_hp_\nu=\Bigl(\prod_{m\in\nu}h_m\Bigr)p_\nu.
\tag{1}
\]

The trace is interpreted first in a sufficiently small source polydisk, or degreewise with an auxiliary activity. At fixed rank, the corresponding gauge integral then supplies its analytic continuation wherever the complete source series converges on the gauge torus. Write

\[
P_m=p_m\cdot,\qquad
L_m=mc_m\partial_{p_m},\qquad
a_m(p)=\frac{mp^{m-1}}{c_m}.
\]

The exact operator identity is

\[
\partial_pD_N
=\sum_{m\ge1}\frac{p^{m-1}}{c_m^2}L_m[P_m,D_N].
\tag{2}
\]

Taking its complete trace against \(H_h\) gives

\[
\boxed{
\partial_pZ_N
=\sum_{m\ge1}a_m(p)
\left[(h_m-1)\partial_{h_m}Z_N+Z_N\right].
}
\tag{3}
\]

Indeed, cyclicity in the graded source trace transforms the commutator into
\(H_hL_mP_m-P_mH_hL_m\). On a power-sum occupation with multiplicity \(n_m\), its diagonal multiplier is

\[
mc_m\left[(h_m-1)\partial_{h_m}+1\right]h_\nu.
\]

This formula is polynomial in \(h_m\), so no division by a possibly vanishing source mode is needed. One can justify cyclicity by finite degree truncation and then pass to the absolutely convergent source domain. The scalar series in (3) converges locally uniformly for \(|p|<1\).

Define the actual Haar letter

\[
f_m=\frac{h_m-p^m}{1-p^m}.
\tag{4}
\]

Along the characteristics of (3),

\[
\frac{dh_m}{dp}=-a_m(p)(h_m-1),\qquad
\frac{h_m-1}{1-p^m}=f_m-1
\tag{5}
\]

is constant. The scalar term integrates to \((p;p)_\infty^{-1}\). Consequently

\[
\boxed{
Z_N(p,h)=\frac1{(p;p)_\infty}
G_N(f),\qquad
G_N(f)=\int_{U(N)}
\exp\sum_{m\ge1}\frac{f_m}{m}
|\operatorname{Tr}U^m|^2\,dU.
}
\tag{6}
\]

This also follows directly from the finite Whittaker density. Including the complete Cartan subtraction gives

\[
\begin{aligned}
I_N(p,h)
&=\exp\left[-\sum_m\frac{h_m}{mc_m}\right]Z_N(p,h)\\
&=\exp\left[-\sum_m\frac{f_m}{m}\right]G_N(f).
\end{aligned}
\tag{7}
\]

Thus the full index is constant along (5). The scalar traced Ward equation does not propagate a known value to a new physical letter: doing so requires control transverse to these characteristics, where the original gauge moments reappear. The boundary-sensitive operator equation (2) can still contain useful information before that trace is taken.

## Exact Macdonald reference

Choose a scalar \(v\) with \(|v|<1\), and put

\[
\beta_m=\frac{1-v^m}{1-p^m},\qquad
g_m=\frac{h_m-v^m}{1-v^m}.
\tag{8}
\]

Then, without a source truncation,

\[
f_m=1-\beta_m+\beta_mg_m.
\tag{9}
\]

The reference letter \(1-\beta_m\) is the exact single-scalar Macdonald face. Its normalized \(SU(N)\) index is

\[
I_N^{\mathrm{ref}}(p,v)
=\frac{(v;p)_\infty}
{(v;v)_N(pv^N;p)_\infty}.
\tag{10}
\]

For fixed strict \(p,v\), this is nonzero and converges to
\((v;p)_\infty/(v;v)_\infty\). It need not have a positive gauge density.

Let \(D_N^{p,v}\) be the normalized finite Macdonald Gram operator in the stable pairing with power-sum factor \((1-p^m)/(1-v^m)\). Its eigenvalue on \(P_\lambda(\cdot;p,v)\) is

\[
\boxed{
R_{N,\lambda}(p,v)
=\prod_{i=1}^{N}
\frac{(v^{N-i+1};p)_{\lambda_i}}
{(pv^{N-i};p)_{\lambda_i}},
\quad \ell(\lambda)\le N,
}
\tag{11}
\]

and is zero when \(\ell(\lambda)>N\). The normalization is that of [the stable Macdonald representation](macdonald-ward.md) and [the finite insertion formula](slab.md#macdonald-insertion). In particular, at \(v=0\), (11) retains the Whittaker bottom-part factor \((p;p)_{\lambda_N}^{-1}\).

The complete index becomes

\[
\boxed{
I_N(p,h)
=I_N^{\mathrm{ref}}(p,v)
\exp\left[-\sum_m\frac{\beta_mg_m}{m}\right]
\operatorname{Tr}(D_N^{p,v}H_g).
}
\tag{12}
\]

Expansion of the remaining exponential in the normalized finite Macdonald pairing proves (12) in its small-source domain. The exact integral then continues the identity. Both the reference mass and the extra adjoint subtraction are necessary.

Taking \(v=h_1\), when \(|h_1|<1\), removes the first residual mode: \(g_1=0\). It does not remove the first-mode interaction from the reference density. At the physical \(\theta=1.3\) target, numerical evaluation gives

\[
v\approx0.2378972158+0.8165455647i,
\qquad |v|\approx0.850495,
\qquad |g_5|\approx0.787356.
\]

These numbers illustrate the exact reorganization; they are not a new interval certificate or a large-rank estimate. Removing the first residual mode introduces a slower residual geometric scale than in the original Whittaker source.

A different natural choice is \(v=x\) on the physical equal-flavor slice \(x^3=pq\). Direct substitution gives the simpler complete residual source

\[
\boxed{
g_m=\frac{2x^m-x^{2m}-q^m}{1-q^m}.
}
\tag{13}
\]

This absorbs one actual scalar rather than the entire first mode. Equations (11)–(13) preserve the two-parameter finite norm and every elliptic level.

## Limitation of an absolute reference comparison

The positive power-sum metric associated with (11) has mode variance \(|\beta_m|^{-1}\). Separately taking the modulus of the reference density and the absolute source kernel therefore gives the Haar exponential coefficient

\[
\alpha_m(v)=1-\operatorname{Re}\beta_m+|\beta_mg_m|.
\tag{14}
\]

The usual complete Haar-moment estimate can bound that integral uniformly in rank when every \(\alpha_m(v)<1\), with a summable margin. But (9) implies the exact inequality

\[
\boxed{\alpha_m(v)\ge\operatorname{Re}f_m.}
\tag{15}
\]

Hence no scalar reference can make this sufficient criterion work at a mode with \(\operatorname{Re}f_m\ge1\). At the physical target, the already established first mode has \(\operatorname{Re}f_1>1\). Setting \(g_1=0\) moves its difficulty into \(1-\operatorname{Re}\beta_1\); it does not remove it.

This is a limitation of the separated absolute estimate, not of the exact reference identity (12). A useful Macdonald reference must retain its signed thermal/source contraction, a controlled boundary commutator, or a transported complex equilibrium. Its bounded diagonal finite norms alone do not bound the change of basis in the positive power-sum Hilbert space.
