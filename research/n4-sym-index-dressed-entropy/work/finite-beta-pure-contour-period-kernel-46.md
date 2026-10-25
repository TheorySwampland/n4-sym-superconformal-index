# The pure-contour kernel and the complex period matrix

Date: 2026-10-25. The complete native continuum kernel on the new positive pure contour reduces to one explicit finite matrix. This matrix is nonsingular exactly when the complex band-period map is nonsingular modulo common translation. The filling-reality contraction from batch 45 does not establish that condition. The signed seam charges prevent importing the positive-charge coercivity argument from batch 39.

The reduction includes the full analytic source, the original regulator, the finite-part domain, and the global weak kernel. It gives a conditional native mass-space inverse and the precise finite determinant needed by the particle compactness argument. It does not claim that this determinant has already been proved nonzero on the constructed real-filling branch.

## Geometry, dimension, and gauge

Fix a sufficiently large stage \(M\), put \(h=M^{-1}\), and use the exact complete positive contour of [the pure-band construction](finite-beta-pure-band-positive-contour-45.md). Its actual logarithmic seams are

\[
 Z=(z_1,\ldots,z_J),\qquad J=2M-3,
 \qquad \sigma_j\in\{+1,-1\},
 \qquad \sum_{j=1}^J\sigma_j=1.
 \tag{1}
\]

The protected wrapped point \(0=1\) is regular. It is not another seam or another independent endpoint variable. There are \(J\) cyclic bands between actual seams. In this counting, the last outer piece and the first outer piece form one cyclic band through the regular wrapped point. Their periods sum to one, leaving \(J-1\) independent band periods.

Use \(d=z-q\) with the appropriate continued integer lift on each band. It is periodic, has derivative one in each open band, and has jumps \(-\sigma_j\). The physical density obeys

\[
 \rho\,dz=dt>0,\qquad \int_\Gamma\rho\,dz=1,
 \qquad \mu=\int_\Gamma d\rho\,dz.
 \tag{2}
\]

Common translation changes \(\mu\) by that translation and leaves every band period unchanged. Thus the augmented endpoint map

\[
 \boxed{
 \Psi(Z)=(m_1(Z),\ldots,m_{J-1}(Z),\mu(Z))
 }
 \tag{3}
\]

has \(J\) inputs and \(J\) outputs. Its Jacobian is nonsingular if and only if the \((J-1)\)-dimensional complex period map is nonsingular after quotienting common translation. One can equivalently pin one actual seam and differentiate the \(J-1\) independent periods in the remaining endpoint coordinates.

The complete density equation has a uniform resolvent on the small-slope reference graph from [complete filling](finite-beta-fast-mixture-complete-source-filling-45.md). It therefore defines a holomorphic endpoint family near the constructed configuration, without imposing reality of its periods. The periods and \(\mu\) in (3) belong to this holomorphic family. Their derivative is the complex derivative, not just the derivative of their imaginary parts in imaginary endpoint directions.

## Native flux factorization

Let \(u\) be a physical displacement and write

\[
 q=\rho u,\qquad \overline q=\int_\Gamma q\,dz.
 \tag{4}
\]

The trace-zero condition is \(\overline q=0\). To distinguish the conditional color from this flux, only \(d\) will occur below. Define

\[
 \mathsf Hq(z)=\operatorname{PV}\int_\Gamma
       \cot\pi(z-w)q(w)\,dw,\qquad
 \mathcal T=-2\pi D_z\mathsf H,
 \tag{5}
\]

and retain the complete source operator

\[
 \boxed{
 \mathcal E q
 =-(2h_\delta'+v_\delta'')*q
   -d\,h_\delta''*q+h_\delta''*(dq).
 }
 \tag{6}
\]

On each open band the exact material linearization is

\[
 \mathcal L u=\mathcal T_{\rm reg}q+\mathcal E q
                         -2\pi i\overline q.
 \tag{7}
\]

Here \(\mathcal T_{\rm reg}\) removes the explicit seam delta terms. Formula (7) follows from transporting the color label together with the mass:

\[
 \delta\rho=-q',\qquad
 \delta(d\rho)=q-(dq)',\qquad
 \delta\mu=\overline q.
 \tag{8}
\]

It is the same transport identity as in [coarse flux factorization](finite-beta-coarse-flux-boundary-injectivity-39.md), with the new signed jumps retained.

The full density has nonzero logarithmic coefficients

\[
 a_j=-\frac{i\sigma_j}{\pi}\mathfrak a(z_j),\qquad
 \mathfrak a(z)=1+\frac{(h_\delta'*\rho)(z)}{2\pi i},
 \qquad \mathfrak a=1+o_M(1).
 \tag{9}
\]

Let \(\ell_j=-\pi\mathsf H b_j\) be the native mean-zero seam logarithm, where \(b_j\) is the periodic sawtooth cut at \(z_j\). Then

\[
 \mathcal T\ell_j=2\pi^2(\delta_{z_j}-1),\qquad
 \int_\Gamma\ell_j\,dz=0,
 \qquad
 \rho=\sum_j a_j\ell_j+b,\quad b\in W^{1,2}(\Gamma).
 \tag{10}
\]

The variable analytic logarithmic multiplier causes no difficulty: after subtracting its value at the seam, its contribution is
\(O((z-z_j)\log(z-z_j))\), which belongs to \(W^{1,2}\).

For seam displacements \(U_j\), the physical finite-part condition is

\[
 \boxed{
 c_j:=\operatorname{FP}_{z_j}(q-U_j\rho)=0.
 }
 \tag{11}
\]

Continuity of \(u\) alone does not imply (11). A nonzero \(c_j\) gives a displacement correction of order \(1/\log|z-z_j|\).

## An explicit finite matrix

All quantities in the following construction can be computed on the small-slope reference graph through the same complex endpoints and then continued to the positive arcs. The kernel fluxes are piecewise analytic with logarithmic endpoints, so this is a continuation of the homogeneous flux problem. It does not move arbitrary forcing to a real contour.

Let \(P_0\) remove the contour mean and let

\[
 \mathcal V=\frac1{2\pi}\mathsf H\mathcal P,\qquad
 D_z\mathcal P f=f,\qquad \int_\Gamma\mathcal P f\,dz=0,
 \tag{12}
\]

on mean-zero regular forcing. Thus \(\mathcal T\mathcal V=I\). On the reference graph,

\[
 \|\mathcal V\|_{2\to2}
       \le\frac{1+o_M(1)}{4\pi^2}.
 \tag{13}
\]

The complete source majorants and \(\|d\|_\infty\le1+o_M(1)\) give

\[
 \|\mathcal E\|_{2\to2}
 \le\frac{4\pi(1.02)+4\pi^2(3.3)}{400}
       +\frac{8\pi^2(1.02)}{400}+o_M(1)<0.60.
 \tag{14}
\]

The graph slope and its height tend to zero, so its Cauchy and analytic convolution norms differ from the real-circle norms by \(o_M(1)\). In particular, for sufficiently large \(M\),

\[
 \|\mathcal V P_0\mathcal E\|<0.02,\qquad
 \boxed{\mathcal R=(I+\mathcal V P_0\mathcal E)^{-1}.}
 \tag{15}
\]

No source mode is removed in this convergent resolvent.

Set

\[
 q_0[U]=\sum_{j=1}^J a_jU_j\ell_j,\qquad
 q_U=\mathcal Rq_0[U],\qquad
 r_U=(\mathcal R-I)q_0[U].
 \tag{16}
\]

This is the unique mean-zero flux with the prescribed logarithmic coefficients satisfying the projected interior homogeneous equation. Write \(\operatorname{ev}r=(r(z_j))_j\). Define

\[
 (B_0U)_j=b(z_j)U_j+
      \sum_{k\ne j}a_k\ell_k(z_j)(U_j-U_k),
 \tag{17}
\]

and

\[
 \boxed{
 B_{\rm eff}=B_0-\operatorname{ev}(\mathcal R-I)q_0.
 }
 \tag{18}
\]

The last \(q_0\) in (18) denotes the linear map \(U\mapsto q_0[U]\). Direct subtraction of the endpoint logarithms gives

\[
 \operatorname{FP}_{z_j}(q_U-U_j\rho)
                =-(B_{\rm eff}U)_j.
 \tag{19}
\]

Thus (18) is an explicit \(J\times J\) complete-source matrix. Its entries are defined by a convergent linear resolvent and ordinary finite-part evaluation. It has no artificial row at zero.

If the analytic source is set to zero and the endpoints are real, then \(a_j=-i\sigma_j/\pi\), \(b=1\), \(\mathcal R=I\), and

\[
 \boxed{
 B_{\rm eff}=I-\frac{i}{\pi}K,\qquad
 (KU)_j=\sum_{k\ne j}\sigma_k
 \log|2\sin\pi(x_j-x_k)|(U_j-U_k).
 }
 \tag{20}
\]

Equivalently,

\[
 K_{jj}=\sum_{k\ne j}\sigma_k L_{jk},\qquad
 K_{jk}=-\sigma_kL_{jk}\ (j\ne k),\qquad
 L_{jk}=\log|2\sin\pi(x_j-x_k)|.
 \tag{21}
\]

The matrix \(K\) is real, but generally not symmetric in a positive inner product supplied by this calculation. The diagonal sign matrix makes it symmetric in an indefinite form, which is insufficient for the old \(I+iB\) coercivity proof.

The physical value \(\delta=0\) does **not** set the analytic source to zero. At that value, the determinant target is still (18), with the full \(h_0,v_0,\mathcal R\), and the actual displaced endpoints.

## The finite part of a period variation

Take an arbitrary holomorphic endpoint variation \(U\) of the complete density family. A primitive of its Eulerian density derivative defines a flux \(q\) with

\[
 \delta\rho=-q',\qquad \int_\Gamma q\,dz=0.
 \tag{22}
\]

The additive constant is fixed by the second condition. Its logarithmic coefficients are \(a_jU_j\). Define its finite-part vector \(c\) by (11), without setting it to zero.

The exact transport law now has a correction:

\[
 \boxed{
 \delta(d\rho)=q-(dq)'
                   -\sum_j\sigma_jc_j\delta_{z_j},
 \qquad
 \delta\mu=-\sum_j\sigma_jc_j.
 }
 \tag{23}
\]

For regular endpoint values this is ordinary integration by parts: the moving-interface term uses \(\rho U_j\), whereas differentiating \(dq\) uses \(q(z_j)\). Their difference is \(-\sigma_j(q-U_j\rho)\). Subtract the common logarithm before taking the endpoint limit to obtain (23) in the logarithmic case. This derivation never multiplies an endpoint delta by the divergent density.

For the band from seam \(j\) to seam \(j+1\), endpoint differentiation gives

\[
 \delta m_j=c_j-c_{j+1}.
 \tag{24}
\]

Therefore define the constant invertible map

\[
 \boxed{
 Qc=(c_1-c_2,\ldots,c_{J-1}-c_J,
                  -\sum_j\sigma_jc_j).
 }
 \tag{25}
\]

Its kernel is zero: the first \(J-1\) components make \(c\) constant, and the last uses \(\sum\sigma_j=1\). Equations (23)–(24) give the exact identity

\[
 \boxed{Qc=D\Psi(Z)U.}
 \tag{26}
\]

The physical centroid in (25) is important. A folded coordinate centroid without its conditional integer lift would have a different boundary term.

## Complete-source matrix factorization

Put

\[
 (\mathcal H_{\rm seam}c)(z)
       =\sum_j\sigma_jc_jh_\delta'(z-z_j).
 \tag{27}
\]

Differentiate the complete stationary force using (22)–(23). Its regular interior part is

\[
 \mathcal T_{\rm reg}q+\mathcal E q
       +2\pi i\sum_j\sigma_jc_j
       +\mathcal H_{\rm seam}c=0.
 \tag{28}
\]

The constant term disappears under \(P_0\). Hence

\[
 q=\mathcal Rq_0[U]
              -\mathcal R\mathcal V\mathcal H_{\rm seam}c.
 \tag{29}
\]

The mean of \(\mathcal H_{\rm seam}c\) is zero; inserting \(P_0\) before it gives the same expression. Taking the finite parts in (29) and using (19), define

\[
 D=\operatorname{ev}\mathcal R\mathcal V\mathcal H_{\rm seam}.
 \tag{30}
\]

Then

\[
 c=-B_{\rm eff}U-Dc.
\]

Together with (26), this proves

\[
 \boxed{
 B_{\rm eff}=-(I+D)\,Q^{-1}D\Psi(Z).
 }
 \tag{31}
\]

The finite factor \(I+D\) is invertible. Here is a proof that does not estimate its entries by an uncontrolled sum over seams. Suppose \((I+D)c=0\), set \(U=0\), and let
\(q=-\mathcal R\mathcal V\mathcal H_{\rm seam}c\).
Then \(q\in W^{1,2}\), has zero mean, and its seam values are \(q(z_j)=c_j\). Thus (23) reduces exactly to \(\delta(d\rho)=d\,\delta\rho\), with \(\delta\rho=-q'\); the endpoints are fixed. Equation (28) is the homogeneous derivative of the complete normalized density equation at fixed endpoints. That density equation has the established resolvent, so \(\delta\rho=0\). Hence \(q\) is constant, its zero mean makes it zero, and \(c=0\). Finite dimensionality proves invertibility.

Consequently,

\[
 \boxed{
 \det B_{\rm eff}\ne0
 \quad\Longleftrightarrow\quad
 \det D\Psi(Z)\ne0
 \quad\Longleftrightarrow\quad
 \det Dm\big|_{\text{translation quotient}}\ne0.
 }
 \tag{32}
\]

This is an equality of determinant conditions, not merely a dimension count or an analogy with the period map.

## Global weak kernel and native inverse

At fixed \(M\), the positive contour is a Lipschitz Jordan contour on the cylinder, its density is nonzero, and its endpoint growth is logarithmic. The native Cauchy operator is bounded on arclength \(L^p\), \(1<p<\infty\). The logarithmic regularity and localization argument of [the global weak Green identity](finite-beta-coarse-weak-green-injectivity-39.md) applies with the actual coefficients \(a_j\): a mass-\(L^2\) weak kernel has

\[
 q=\sum_j a_jU_j\ell_j+r,\qquad r\in W^{1,2}(\Gamma).
 \tag{33}
\]

The essential boundary identity is now

\[
 \boxed{
 \int_\Gamma q\,\mathcal L\varphi\,dz
             =-2\pi^2\sum_j a_jc_j\varphi(z_j).
 }
 \tag{34}
\]

It follows by the same native Green calculation: the complete source is symmetric for the bilinear contour transpose, distinct logarithm cross terms cancel, and the transported seam deltas cancel the corresponding logarithmic delta terms of a test flux. The signs of the charges never enter this cancellation as a positivity assumption.

Use \(\varphi(z)=e^{2\pi inz}\), \(0\le n<J\). The resulting matrix is a Vandermonde matrix in the distinct points \(e^{2\pi iz_j}\). Since every \(a_j\ne0\), the global weak equation forces every \(c_j=0\). Thus the finite-part condition needed by (18) is derived from the weak equation.

Conversely, a vector in \(\ker B_{\rm eff}\) gives the flux (16) with zero finite parts and projected interior force equal to a constant. Pair it with the density. Translation invariance gives

\[
 (\mathcal T_{\rm reg}+\mathcal E)\rho=2\pi i,
 \tag{35}
\]

and the finite-part Green terms vanish. Its zero flux mean makes that constant zero. Hence it gives a genuine global weak kernel. We have therefore proved

\[
 \boxed{
 \ker(\mathcal L|_{L^2_0(dt)})
       \simeq\ker B_{\rm eff}
       =\ker D\Psi(Z),
 }
 \tag{36}
\]

with the last equality understood through (31) and the endpoint displacement coordinates. In particular (32) is exactly the required coarse weak-injectivity condition.

For clarity, surjectivity also follows under this condition. On
\(\mathbb C^J\oplus W^{1,2}_0(\Gamma)\), use the operator

\[
 (U,r)\longmapsto
 \left(
 \mathcal T r+P_0\mathcal E(q_0[U]+r),
 \ -B_0U+\operatorname{ev}r
 \right).
 \tag{37}
\]

The regular block \(\mathcal T\) is an isomorphism. The finite block \(B_0\), whether singular or not, is square and has Fredholm index zero. The source part is compact, because \(W^{1,2}\) embeds compactly into \(L^2\) and the other summand is finite dimensional. Thus (37) has index zero. Under (32), (36) makes its kernel trivial, and it is invertible.

The Green identity supplies the physical compatibility condition. For any \(f\in L^2(dt)\) with \(\int f\,dt=0\), one obtains a unique trace-zero solution and a fixed-stage bound

\[
 \boxed{
 \mathcal L u=f,\qquad
 \|u\|_{L^2(dt)}\le C_{M,\delta}\|f\|_{L^2(dt)}.
 }
 \tag{38}
\]

The inverse is compact on mass \(L^2\), since its flux consists of finitely many logarithmic coefficients and a bounded \(W^{1,2}\) remainder, and \(|\rho|\) is bounded away from zero. This is the native inverse needed in a particle compactness argument. It introduces no analytic-extension hypothesis on the forcing.

## What is and is not settled

The actionable spectral target at a fixed stage is the \(J\times J\) matrix (18), or equivalently the \((J-1)\times(J-1)\) complex period Jacobian after pinning one actual seam. All source modes and the actual \(\delta\) remain in the target.

The imaginary-interface contraction proves invertibility of a real derivative used to impose reality of the periods. That statement is weaker than (32). Even nonvanishing of a holomorphic determinant somewhere else would not by itself show that a nearby physical real-filling branch contains a nonsingular point. For example, put \(w=z_1+i z_2\), \(v=z_2\), and

\[
 F(z_1,z_2)=(w,(-i+v)w).
 \tag{39}
\]

At the origin, \(\operatorname{Re}DF=I\), while \(\det DF=w\). In a small neighborhood, \(F\in\mathbb R^2\) forces \(w=0\): its first component makes \(w\) real, and the imaginary part of its second is \((-1+\operatorname{Im}v)w\). Thus the local real-filling locus lies entirely in the singular set even though the holomorphic determinant is not identically zero.

No analogous degeneracy has been proved for the physical period map, but neither has its exclusion. The new completed result is the exact reduction (31)–(38). The [actual pure-band particle estimate](finite-beta-pure-band-particle-inverse-46.md) uses this condition to remove its lower-order Gårding term and perform the rank-uniform Newton correction, with the [all-rank weighted quantile residual](finite-beta-pure-band-quantile-residual-46.md). A proof of \(\det B_{\rm eff}\ne0\) on the selected complete pure contour remains the finite spectral obligation. A bare signed-matrix computation or the filling-reality contraction cannot be substituted for it.
