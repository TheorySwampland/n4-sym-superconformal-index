# Caloron orientation and cubic overlap

## Result

The higher-rank orientation source separates exactly from the antisymmetric core source in the quartic ADHM functional of [caloron-lifting.md](caloron-lifting.md). Its inverse and per-cell contraction can be obtained from finite chains without a boundary assumption. For the first nontrivial embedding, $N=3$, the orientation Grassmann integral is also explicit.

A single scalar contraction between the cubic insertions has a nonzero color channel in the commutant of the embedded $SU(2)$. Its scalar propagator is exactly the free periodic propagator. In the local BPST approximation, the remaining core Grassmann overlap is

\[
\boxed{
[\xi^8t^8]\,\mathcal K^2
P_{12}(x)P_{34}(y)
=256\left(96r^4+32r^2\tau^2+3\tau^4\right).
}
\tag{1}
\]

The definitions and normalization of $P$ are given below. This is a computed nonzero insertion channel, not the complete correlator. The term with no scalar contraction still has to be combined with it, and fewer powers of the thermal quartic do not by themselves establish the leading total small-size behavior. The BPST polynomial requires both insertion distances from the caloron center to be small compared with $\beta$; it is not a uniform insertion profile at the target separation $\tau\sim\beta$.

The identification of the periodic-chain action with the full thermal field action retains the scope stated in the lifting note. No determinant estimate, collective-coordinate integral, or rank-uniform endpoint conclusion is supplied here.

## Orientation source

Keep the chain conventions of the lifting note and add the embedding coordinates

\[
\mu^A_{u,i}=s_i\nu_u^A,\qquad
\bar\mu^A_{i,u}=s_i\bar\nu_u^A,
\qquad u=3,\ldots,N,
\qquad s_i=(-1)^i.
\tag{2}
\]

They obey the fermionic ADHM constraints because these color directions are orthogonal to $w_i$. Their scalar source is

\[
\Lambda_{\nu,ij}^{AB}=s_is_jF^{AB},
\qquad
F^{AB}=\frac1{2\sqrt2}
\sum_{u=3}^{N}
\left(\bar\nu_u^A\nu_u^B-\bar\nu_u^B\nu_u^A\right).
\tag{3}
\]

This uses the same $\Lambda$ normalization as [Dorey et al., hep-th/9901128v3, equations (2.73)–(2.75) and (3.2)](https://arxiv.org/pdf/hep-th/9901128). Cross terms between core and embedding coordinates in $\bar{\mathcal M}^A\mathcal M^B$ vanish by their disjoint color support. The orientation source is symmetric in chain indices, while the core source is antisymmetric.

For a finite chain, write $\Omega=L^{-1}\Lambda_\nu$ and $R_i=\sum_j\Omega_{ij}$. On symmetric matrices,

\[
(L\Omega)_{ij}=(d_i-d_j)^2\Omega_{ij}
+\rho^2(R_i+R_j),\qquad d_i=i\beta.
\tag{4}
\]

The diagonal equation fixes every row sum exactly:

\[
R_i=\frac{F}{2\rho^2}.
\]

Consequently the finite-chain solution is

\[
\Omega_{ij}=\frac{s_is_j-1}{(d_i-d_j)^2}F
\quad(i\ne j),\qquad
\Omega_{ii}=\frac{F}{2\rho^2}-\sum_{j\ne i}\Omega_{ij}.
\tag{5}
\]

In the infinite Toeplitz limit, with $n=i-j$, this becomes

\[
\Omega_n=\frac{(-1)^n-1}{n^2\beta^2}F\quad(n\ne0),
\qquad
\Omega_0=\left(\frac1{2\rho^2}+\frac{\pi^2}{2\beta^2}\right)F.
\tag{6}
\]

The nonzero coefficients are absolutely summable. More directly, for a chain of length $J$, equation (5) gives

\[
\frac1J\epsilon_{ABCD}\operatorname{tr}
(\Lambda_\nu^{AB}L^{-1}\Lambda_\nu^{CD})
=\left[
\frac1{2\rho^2}
+\frac4J\sum_{\substack{i\ne j\\i-j\ {\rm odd}}}
\frac1{(d_i-d_j)^2}
\right]\mathcal E,
\quad
\mathcal E=\epsilon_{ABCD}F^{AB}F^{CD}.
\tag{7}
\]

Using $\sum_{n\ne0,\,n\text{ odd}}n^{-2}=\pi^2/4$ proves the per-cell action

\[
\boxed{
S_{4,\nu}=a_\nu\mathcal E,
\qquad
a_\nu=\frac{\pi^2}{g_{\rm YM}^2}
\left(\frac1{2\rho^2}+\frac{\pi^2}{\beta^2}\right).
}
\tag{8}
\]

The operator $L$ preserves transposition. Thus $L^{-1}\Lambda_{\rm core}$ remains antisymmetric and $L^{-1}\Lambda_\nu$ remains symmetric. Their trace pairing vanishes at every finite chain length. In particular, the quartic functional separates as

\[
S_4=a_c\mathcal K+a_\nu\mathcal E,
\qquad
a_c=-\frac{32\pi^6}{3g_{\rm YM}^2}
\left(\frac\rho\beta\right)^4,
\quad
\mathcal K=\epsilon_{ABCD}B^{AB}B^{CD}.
\tag{9}
\]

## Rank-three saturation

For $N=3$ there is one color orientation pair $\nu^A,\bar\nu^A$ for each flavor. Choose the ordered top form

\[
\nu^1\nu^2\nu^3\nu^4
\bar\nu^1\bar\nu^2\bar\nu^3\bar\nu^4.
\]

With (3), direct exterior algebra gives

\[
[\nu^4\bar\nu^4]\,\mathcal E^2=24,
\qquad
[\nu^4\bar\nu^4]\,\mathcal E F^{12}F^{34}=1.
\tag{10}
\]

Therefore, with matching Berezin orientation,

\[
\int d^8\nu\,e^{-a_\nu\mathcal E}=12a_\nu^2,
\qquad
\int d^8\nu\,F^{12}F^{34}e^{-a_\nu\mathcal E}=-a_\nu.
\tag{11}
\]

These statements concern the displayed ADHM coordinates. Zero-mode Jacobians must still accompany them in a thermal measure.

## Cubic color channel

At zero orientation coordinates, the scalar mean is supported in the traceless embedded $2\times2$ block. Its cubic trace vanishes. A nonzero term in the classical cubic profile therefore needs at least two orientation coordinates: one mixed off-diagonal scalar block cannot contribute to a trace, and a diagonal correction first appears at orientation degree two. Each leading cubic profile has total Grassmann degree six, so it can contain at most four core coordinates.

This agrees with the vacuum instanton profile structure of the dimension-three half-BPS multiplet: the maximal-core term is $\zeta^4(\bar\nu\nu)_6$ in [Green–Kovacs, hep-th/0212332, equation (4.18)](https://arxiv.org/pdf/hep-th/0212332). This source is used for the local BPST structure, not for thermal protection.

For the term with one scalar contraction, let $A=Z_{\rm core}(x)$ and $B=Z^\dagger_{\rm core}(y)$. With $P_2$ the projector onto the embedded block,

\[
A^2=\frac{\operatorname{tr}_2A^2}{2}P_2,
\qquad
B^2=\frac{\operatorname{tr}_2B^2}{2}P_2.
\]

The traceless cubic gradients lie in the single commutant direction $P_2-2\mathbf1_N/N$. The background covariant derivative acts on this direction as the ordinary derivative, so its scalar propagator is exactly the free periodic scalar kernel $\Delta_0(x,y)$. The completeness identity

\[
\sum_a\operatorname{tr}(A^2T^a)\operatorname{tr}(B^2T^a)
=\frac12\left[\operatorname{tr}(A^2B^2)
-\frac1N\operatorname{tr}A^2\operatorname{tr}B^2\right]
\]

then gives the exact orientation-free one-contraction channel

\[
\boxed{
\nu_N^2\frac{9(N-2)}{4N}\,
\Delta_0(x,y)\,
\operatorname{tr}_2A^2\operatorname{tr}_2B^2.
}
\tag{12}
\]

Here scalar components have covariance $\delta^{ab}\Delta_0$ and $\operatorname{tr}(T^aT^b)=\delta^{ab}/2$. The coefficient $\nu_N$ is understood in this same field convention; any conversion from the unrescaled ADHM scalar is absorbed consistently into the scalar profile and vacuum normalization. The factor vanishes at $N=2$, as required. This color and propagator reduction applies to the actual embedded thermal profiles; it does not require their BPST approximation.

## Local core overlap

For $\rho/\beta\ll1$ and both insertion distances from the caloron center much smaller than $\beta$, write the leading BPST trace profiles as

\[
\operatorname{tr}_2Z_{\rm core}(x)^2=h(x)P_{12}(x),
\qquad
\operatorname{tr}_2(Z^\dagger_{\rm core}(y))^2=h(y)P_{34}(y),
\tag{13}
\]

where $h(v)$ contains the scalar normalization and the usual factor $\rho^4/[(v-a)^2+\rho^2]^4$. Define

\[
P_{AB}(v)=\zeta^A_1(v)\zeta^A_2(v)
\zeta^B_1(v)\zeta^B_2(v),
\qquad
\zeta^A(v)=\xi^A+(v-a)_\mu\sigma_\mu t^A.
\tag{14}
\]

Thus a spinor square in (14) means $\zeta_1\zeta_2$, without a factor two. The standard four-core structure can also be read from the $Q_2$ profile in the cited source, equation (D.6); its overall field convention is absorbed in $h$.

At zero external spatial separation, set $x^0-y^0=\tau$ and rotate the common spatial displacement from the center to the third axis, of magnitude $r$. The shift $\xi^A\mapsto\xi^A+c\,t^A$ leaves $B^{AB}$ and $\mathcal K$ invariant, so the temporal center coordinate drops out of the Grassmann polynomial. One may consequently use

\[
X=\operatorname{diag}(\tau+ir,\tau-ir),
\qquad
Y=\operatorname{diag}(ir,-ir)
\tag{15}
\]

in $\zeta(x)=\xi+Xt$ and $\zeta(y)=\xi+Yt$. In the same ordered sixteen-core-coordinate convention as the lifting note, exact exterior multiplication gives (1). If each spinor square is instead defined as $2\zeta_1\zeta_2$, the complete polynomial in (1) acquires a factor sixteen.

For $N=3$, the orientation-free channel (12) therefore has the following explicit contribution from the $\mathcal K^2$ term of the action exponential:

\[
\nu_3^2\frac34\Delta_0(x,y)h(x)h(y)
\times\frac{a_c^2}{2}
\times12a_\nu^2
\times256(96r^4+32r^2\tau^2+3\tau^4).
\tag{16}
\]

Collective-coordinate measures and nonzero-mode determinants are not included in (16). The polynomial is nonzero for separated real Euclidean insertions. This does not establish a nonzero complete leading coefficient: the no-contraction profile term has a compatible $\mathcal K^2$ overlap, including the orientation integral in the second part of (11), and can interfere with (16).

The one-contraction term is the first explicitly evaluated channel, not a proved dominant small-$\rho$ contribution. The terms with two and three scalar contractions require $\mathcal K^3$ and $\mathcal K^4$, but their smaller number of scalar profiles changes their size dependence and can compensate the extra action powers. At separations of order $\beta$, images in the thermal insertion profiles can already be comparable with their BPST parts. Equation (1) must therefore not be substituted directly at the prescribed bounce point.

The reproducible calculation is [caloron-orientation.py](caloron-orientation.py). It verifies both identities in (10) and the polynomial (1) by exact Grassmann arithmetic, retaining symbolic $r$ and $\tau$.

## Measure diagnostic

There are $8(N-2)$ embedding coordinates. Saturation of their quartic action selects the power $a_\nu^{2N-4}$, so the orientation integral alone changes from its zero-temperature value by

\[
\left(1+\frac{2\pi^2\rho^2}{\beta^2}\right)^{2N-4}.
\tag{17}
\]

Its small-size logarithm begins with $4\pi^2(N-2)\rho^2/\beta^2$. This is an exact consequence of the quartic coefficient and Grassmann degree in the chosen coordinates, not the complete thermal measure. Operator insertions change the saturation power as illustrated by (11).

The subsequent [determinant calculation](caloron-determinant.md) obtains the full one-loop nonzero-mode factor and combines it with (17). Its rank-leading quadratic term cancels, leaving $\exp[-NF(x)]$ with $x=\pi\rho/\beta$ and $F(x)=4x^2-2\log(1+2x^2)>0$ for real $x>0$. The [spectator Gram calculation](caloron-gram.md) shows that the spectator zero-mode Jacobians do not add a thermal factor. These statements concern the displayed weak-coupling factors; the full correlator, remaining normalization, moduli contour, and strong 't Hooft sequence are not controlled.
