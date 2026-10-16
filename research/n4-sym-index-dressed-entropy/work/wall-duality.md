# Chiral-wall hyperbolic duality

Date: 2026-10-17. The light determinant at the first chiral wall is exactly a round-sphere hyperbolic gamma function times an explicit modular remainder. Its quadratic factor changes the conditional core level from \(N\) to \(N-3/2\). The resulting three-flavor hyperbolic model has a rank-one chiral dual for \(n=N-1\ge3\). The trace constraint can also be retained, and a separate contour-shift identity gives a finite quadrature with one unoccupied root.

These statements concern a specified completed hyperbolic integral. They alone do not identify the full elliptic wall contribution with that integral, control its finite-\(\tau\) defect uniformly in rank, or establish an actual-index lower bound.

Subsequent results prove the complete Laurent insertion map and a bounded magnetic functional in [wall-insertion.md](wall-insertion.md), all-mode periodic control in [wall-symbol.md](wall-symbol.md), and a full semilinear upper bound on the specified completed contour in [wall-transport.md](wall-transport.md). The pure hyperbolic compact comparison is proved in [wall-contour.md](wall-contour.md), using [wall-minor.md](wall-minor.md). The compact elliptic boundary estimate remains open. The scope statements below describe what the present initial reduction proves on its own.

## Wall coordinate

Use the equal-angular ray and equal flavor

\[
\tau=b(-1/\sqrt3+i),\qquad b=\frac{\beta}{2\pi},\qquad
\Delta=\frac{1+2\tau}{3}.
\tag{1}
\]

Fix one external holonomy \(t=1/3+s\). Put \(n=N-1\), retain the original trace constraint by setting \(c=-t/n\), and write the core holonomies as

\[
u_j=c-i\tau\lambda_j,\qquad \sum_{j=1}^n\lambda_j=0.
\tag{2}
\]

The three light factors have argument

\[
\chi_j=\Delta-t+u_j=\tau(w_0-i\lambda_j),\qquad
w_0=\frac23+\frac{c-s}{\tau},\qquad \mu=iw_0.
\tag{3}
\]

Thus the scaled mass depends on the displacement from the conditional core center, \(s-c\), rather than on \(s\) alone. The wall model keeps \((s-c)/\tau\) bounded. For real original core coordinates, the \(\lambda\)-line has angle \(-\pi/6\).

## Exact light factor

Let \(\Gamma_{\mathrm e}(x;\tau,\tau)\) denote the additive elliptic gamma. Define

\[
\begin{aligned}
Q_\tau(x)&=-\frac{B_3(x)}{6\tau^2}
+\frac{B_2(x)}{2\tau}-\frac5{12}B_1(x)+\frac\tau{12},\\
\psi(v)&=\exp\left[v\log(1-e^{-2\pi iv})
-\frac{\operatorname{Li}_2(e^{-2\pi iv})}{2\pi i}\right],\\
H(w)&=\exp\left[\frac{\pi i}{2}(w-1)^2-\frac{\pi i}{12}\right]\psi(w-1).
\end{aligned}
\tag{4}
\]

Branches are first fixed in a domain where the displayed series converge and then continued meromorphically. Direct differentiation and the shift relation for \(\psi\) give

\[
\frac{d}{dw}\log H(w)=\pi(w-1)\cot\pi(w-1),\qquad
H(w+1)=2\sin(\pi w)H(w),\qquad H(1)=1.
\tag{5}
\]

The zeta-regularized hyperbolic gamma of [Benini–Closset–Cremonesi, equations (A.5), (A.14), and (A.19)](https://arxiv.org/pdf/1108.5373) has the same logarithmic derivative in (5) and satisfies \(\Gamma_h(i;i,i)=1\). Equality of the logarithmic derivatives and this value, followed by meromorphic continuation, therefore give

\[
\boxed{H(w)=\Gamma_h(iw;i,i).}
\tag{6}
\]

Its poles are \(w=-m\), of order \(m+1\), and its zeros are \(w=2+m\), for \(m\ge0\). This also identifies the normalization, rather than only matching the pole divisor.

The exact modular identity gives

\[
\boxed{
\Gamma_{\mathrm e}(\tau w;\tau,\tau)
=e^{2\pi iQ_\tau(\tau w)}
e^{-\frac{\pi i}{2}(w-1)^2+\frac{\pi i}{12}}
\Gamma_h(iw;i,i)\,E_\tau(w),
}
\tag{7}
\]

where

\[
E_\tau(w)=
\frac{1-e^{2\pi iw}}{\theta_0(w;-1/\tau)}
\prod_{\ell\ge1}
\frac{\psi(\ell/\tau+w)}{\psi(\ell/\tau-w)}.
\tag{8}
\]

To obtain (7), isolate the \(\ell=0\) numerator in the modular product, use \(\theta_0(w-1/\tau;-1/\tau)=-e^{-2\pi iw}\theta_0(w;-1/\tau)\), and use \(\psi(w)=(1-e^{-2\pi iw})\psi(w-1)\). The source identity and conventions are [González Lezcano–Hong–Liu–Pando Zayas, equations (138), (144), and (145)](https://arxiv.org/html/2007.12604v3#A1.SS2). Equation (7) initially uses the local branch continued from the central modular chamber; it then extends meromorphically across the light wall.

The apparently singular quotient in (8) equals

\[
\prod_{\ell\ge1}
\bigl[(1-h^\ell e^{2\pi iw})(1-h^\ell e^{-2\pi iw})\bigr]^{-1},
\qquad h=e^{-2\pi i/\tau},\quad |h|=e^{-3\pi^2/\beta}.
\tag{9}
\]

For each fixed \(M\), on \(|\operatorname{Im}w|\le M\) and sufficiently small \(\beta\), the convergent logarithmic series in (8) has the form

\[
\log E_\tau(w)=A_\tau(w)+wB_\tau(w),\qquad
\|A_\tau\|_M+\|B_\tau\|_M
\le C_M(1+|\tau|^{-1})e^{-3\pi^2/\beta},
\tag{10}
\]

with \(A_\tau,B_\tau\) one-periodic. Thus extracting the exact light determinant avoids a shrinking strip near its first pole. It does not make the full many-body remainder uniformly small at fixed \(\beta\) as \(N\to\infty\).

## Gaussian level

The exact polynomial normalization of [clump-contour.md, equation (35)](clump-contour.md) gives the conditional core Gaussian \(e^{-\pi iN\sum_j\lambda_j^2}\), before extracting the light \(\psi\)-factors. For one light flavor, (7) contributes

\[
-\frac{\pi i}{2}(w_0-i\lambda-1)^2+\frac{\pi i}{12}
=\frac{\pi i}{2}\lambda^2-\pi(w_0-1)\lambda
-\frac{\pi i}{2}(w_0-1)^2+\frac{\pi i}{12}.
\tag{11}
\]

Three copies therefore produce

\[
K=N-\frac32=n-\frac12,
\qquad
\exp\left\{n\left[-\frac{3\pi i}{2}(w_0-1)^2+\frac{\pi i}{4}\right]\right\}
\tag{12}
\]

as the bare level and scalar correction. The linear term vanishes on (2); in a \(U(n)\) extension it instead shifts the FI parameter. The scalar in (12), the external classical action, and all remaining modular products must be retained when comparing with an elliptic contribution.

Write \(\Gamma_h(z)=\Gamma_h(z;i,i)\) and

\[
D_n(x)^2=\prod_{j<k}4\sinh^2\!\pi(x_j-x_k)
=\prod_{j<k}\Gamma_h(\pm(x_j-x_k))^{-1}.
\tag{13}
\]

The normalized hyperbolic model to be analyzed is

\[
Z_n(\mu;L)=\frac1{n!}\int_{\mathcal C_e^n}
e^{-\pi iK\sum_jx_j^2-\pi iL\sum_jx_j}
D_n(x)^2\prod_j\Gamma_h(x_j+\mu)^3\,d^nx.
\tag{14}
\]

Here \(L=2\xi\) in the FI convention of Benini–Closset–Cremonesi. The measure factor \((\sqrt{-\omega_1\omega_2})^{-n}\) in their definition equals one at \(\omega_1=\omega_2=i\).

## Rank-one identity

For \(n\ge3\), the effective levels at the two ends are

\[
k_+=K+\frac32=n+1,\qquad k_-=K-\frac32=n-2.
\tag{15}
\]

This is the minimally chiral \([n+1,n-2]_b\) case, with magnetic rank \(K+3/2-n=1\). It is not the maximally chiral case. There is no mass-balancing condition for this nonzero-level identity, and no meson or monopole determinant occurs here because only one electric chirality is present and both effective levels are nonzero.

Let \(\zeta=e^{\pi i/12}\) and

\[
\begin{aligned}
A_n(\mu,L)={}&-3\left(n-\frac12\right)\mu^2
+3(2n-3)i\mu-\left(n^2-3n+\frac{11}{2}\right)\\
&+\frac12L^2+3L(\mu-i).
\end{aligned}
\tag{16}
\]

Then the exact identity is

\[
\boxed{
Z_n(\mu;L)=\zeta^{n(n-1)}e^{\frac{\pi i}{2}A_n(\mu,L)}
\int_{\mathcal C_m}
e^{\pi iK y^2-\pi i(3i-L)y}
\Gamma_h(i-\mu-y)^3\,dy.
}
\tag{17}
\]

The magnetic fields are antifundamental, as the sign of \(y\) in their determinant shows. Equation (17) follows by inverting the corrected equation (5.18) of [Benini–Closset–Cremonesi](https://arxiv.org/pdf/1108.5373), applied to its rank-one theory with three antifundamentals, level \(-K\), equal mass \(i-\mu\), and FI variable \(3i-L\). In that substitution the source contact term is \(\zeta^{-n(n-1)}e^{-\pi iA_n/2}\), which fixes both signs in (17).

At \(n=2\), one effective level vanishes and the boundary identity (5.17), including a monopole factor, must replace (17). At \(n=1\), the maximally chiral formula gives magnetic rank two. Neither exceptional case is needed for the large-rank application.

## Contour and trace

The source identities use contours that pass above poles of \(\Gamma_h(x+\mu)\), below poles of \(\Gamma_h(\nu-x)\), and approach Gaussian decay sectors at infinity. Their precise definition is in [van de Bult, Definition 5.3.17 and Theorem 5.5.11](https://pure.uva.nl/ws/files/4364984/53985_vdbult_tekst.pdf). Meromorphic continuation includes the corresponding contour deformations; it does not authorize dropping crossed residues.

A concrete starting domain for (17) is \(\mu=ir\), \(0<r<1\), with

\[
\mathcal C_e=e^{-i\theta}\mathbb R,
\qquad \mathcal C_m=e^{i\theta}\mathbb R,
\qquad 0<\theta<\frac\pi4.
\tag{18}
\]

Electric poles are \(-\mu-im\); magnetic poles are \(i-\mu+im\), for \(m\ge0\). No pole crosses during the indicated rotations from the real axis. The same remains true in a sufficiently small complex neighborhood of each compact subinterval of \(i(0,1)\). The asymptotic quadratic coefficients (15) are positive for \(n\ge3\), so the tilted electric integral converges absolutely despite the Vandermonde's linear exponential growth. The choice \(\theta=\pi/6\) matches the direction inherited from (1).

Define the trace-projected normalization initially by

\[
Z_n^{\mathrm{tr}}(\mu)=\frac1{n!}\int_{\mathbb R^n}
\delta\!\left(\sum_jx_j\right)e^{-\pi iK\sum_jx_j^2}
D_n(x)^2\prod_j\Gamma_h(x_j+\mu)^3\,d^nx,
\tag{19}
\]

with a Gaussian Abel prescription, or equivalently with the rotated trace hyperplane of (18). Fourier projection gives \(Z_n^{\mathrm{tr}}=\frac12\int dL\,Z_n(\mu;L)\). For a direct absolutely convergent proof when \(n\ge4\), take \(L=2e^{i\theta}v\), \(v\in\mathbb R\), so that its pairing with \(x=e^{-i\theta}u\) is the ordinary real Fourier pairing. On the magnetic side the worst joint quadratic form is

\[
(\xi+y)^2+(n-3)y^2,\qquad \xi=L/2,
\tag{20}
\]

which is positive definite after the common upward rotation. Fubini and the FI Gaussian integral are then valid. Explicitly,

\[
\frac12\int dL\,
e^{\pi iL^2/4+\pi iL[y+\frac32(\mu-i)]}
=e^{i\pi/4}
e^{-\pi i[y+\frac32(\mu-i)]^2}.
\tag{21}
\]

It follows that

\[
\boxed{
\begin{aligned}
Z_n^{\mathrm{tr}}(\mu)
={}&\zeta^{n(n-1)}e^{i\pi/4}
\exp\left\{\pi i\left[
-\frac32(n+1)\mu^2+3ni\mu-\frac12(n^2-3n+1)
\right]\right\}\\
&\times\int_{\mathcal C_m}
e^{\pi i(n-\frac32)y^2-3\pi i\mu y}
\Gamma_h(i-\mu-y)^3\,dy.
\end{aligned}
}
\tag{22}
\]

The FI projection changes the magnetic Gaussian coefficient from \(n-1/2\) to \(n-3/2\). The normalized integral with the induced measure on \(H_n=\{\sum_jx_j=0\}\) is \(\sqrt n\,Z_n^{\mathrm{tr}}\); the unnormalized induced-measure integral is \(n!\sqrt n\,Z_n^{\mathrm{tr}}\). This distinction matters when comparing with the core normalization in [clump-contour.md](clump-contour.md). The proof above is deliberately stated for \(n\ge4\); the rank-three null direction in (20) needs an additional linear-decay check.

For \(\mu\) in a compact pole-free neighborhood of \(i[r_0,r_1]\), \(0<r_0<r_1<1\), ordinary Gaussian expansion on \(\mathcal C_m\) gives the uniform large-rank formula

\[
\int_{\mathcal C_m}
e^{\pi i(n-\frac32)y^2-3\pi i\mu y}
\Gamma_h(i-\mu-y)^3\,dy
=\frac{e^{i\pi/4}}{\sqrt{n-\frac32}}
\Gamma_h(i-\mu)^3\,[1+O(n^{-1})].
\tag{23}
\]

The gamma factor on the right is nonzero in this domain. Thus the completed hyperbolic trace core is eventually nonzero, and its normalized induced-measure integral has logarithmic modulus \(O(n)\). The apparent \(n^2\) contact term in (22) is a phase. This is a statement about the hyperbolic model with the stated contour, not about its elliptic deformation.

## Finite quadrature

There is an additional exact identity for Laurent-polynomial insertions, retaining the light determinant. Allow three masses \(\mu_a\) near \(ir\), \(0<r<1\), put \(N=n+1\), and define

\[
\begin{aligned}
w_L(x)&=e^{-\pi i(N-\frac32)x^2-\pi iLx}
\prod_{a=1}^3\Gamma_h(x+\mu_a),\\
z&=e^{2\pi x},\qquad a_a=e^{-2\pi\mu_a},\\
C_N&=(-1)^{N+1}\exp\left[\pi\left(L+\sum_a\mu_a\right)\right].
\end{aligned}
\tag{24}
\]

The hyperbolic-gamma shift gives

\[
\boxed{\frac{w_L(x+i)}{w_L(x)}
=C_Nz^{N-3}\prod_{a=1}^3(z-a_a).}
\tag{25}
\]

On \(\mathcal C_e=e^{-i\theta}\mathbb R\), with the masses in the above neighborhood, every pole \(-\mu_a-im\) is below the contour: its signed normal coordinate is \(-\operatorname{Re}\mu_a\sin\theta-(\operatorname{Im}\mu_a+m)\cos\theta<0\). Translating \(\mathcal C_e\) upward by \(i\) increases its normal offset by \(\cos\theta>0\), so no pole crosses. For \(N\ge4\), Gaussian decay at both ends kills the connecting segments even after multiplication by any fixed Laurent polynomial in \(z\). Therefore the linear functional

\[
\mathcal L_L[F]=\int_{\mathcal C_e}w_L(x)F(e^{2\pi x})\,dx
\tag{26}
\]

annihilates every Laurent multiple of

\[
Q_L(z)=z^{N-3}\prod_{a=1}^3(z-a_a)-C_N^{-1}.
\tag{27}
\]

For generic parameters let \(z_1,\ldots,z_N\) be its distinct roots. They are nonzero. Laurent-polynomial division modulo \(Q_L\) and Lagrange interpolation give the exact quadrature

\[
\mathcal L_L[F]=\sum_{j=1}^NW_j(L)F(z_j),\qquad
W_j(L)=\mathcal L_L\left[
\frac{Q_L(z)}{(z-z_j)Q_L'(z_j)}\right].
\tag{28}
\]

The weights are complex integrals; (28) does not bound their total absolute value. Multiple roots require the corresponding confluent interpolation, rather than the displayed simple-root formula.

In the distinct-root case, since \(D_n(x)^2=\prod_{j<k}(z_j-z_k)^2/(z_jz_k)\), applying (28) to each coordinate gives, for every symmetric Laurent polynomial \(F\),

\[
\frac1{n!}\int_{\mathcal C_e^n}
\prod_{j=1}^nw_L(x_j)D_n(x)^2F(z_1,\ldots,z_n)\,d^nx
=\sum_{\substack{S\subset\{1,\ldots,N\}\\|S|=n}}
\left(\prod_{j\in S}W_j\right)
\prod_{\substack{j<k\\j,k\in S}}
\frac{(z_j-z_k)^2}{z_jz_k}\,F((z_j)_{j\in S}).
\tag{29}
\]

Repeated selections of a node vanish because of the squared Vandermonde, and the \(n!\) permutations cancel the Weyl normalization. At \(n=N-1\), each term omits exactly one root. At a multiple root, confluent interpolation includes derivatives that can survive on coincident Vandermonde nodes; (29) then requires grouped analytic continuation rather than literal repeated-node substitution.

Newton's identities provide useful low-mode information without estimating root separations:

\[
\sum_{j=1}^Nz_j^m=\sum_{a=1}^3a_a^m\quad(1\le m<N),
\qquad
\sum_{j=1}^Nz_j^{-m}=0\quad(1\le m<N-3).
\tag{30}
\]

For an occupied set omitting \(z_*\), subtract \(z_*^{\pm m}\) from these expressions. This is a rank-independent low-mode formula, not a bound on the full weighted sum.

The simple-root representation is not uniform on the full FI line. For equal masses \(a_a=a\),

\[
Q_L'(z)=z^{N-4}(z-a)^2[Nz-(N-3)a].
\tag{31}
\]

A double root occurs at \(z=a(1-3/N)\) when

\[
C_N^{-1}=-\frac{27a^N}{N^3}(1-3/N)^{N-3}.
\tag{32}
\]

For example, at \(\mu=2i/3\) and \(N\) divisible by six, (32) lies on the real \(L\)-line at

\[
L=\frac{3\log N-\log27-(N-3)\log(1-3/N)}{\pi}.
\tag{33}
\]

The integral functional remains regular there, while individual simple-root terms can become singular and cancel. A uniform FI argument must allow grouped roots or confluent interpolation.

One possible next route is an explicit formula of the form \(W_j=A(z_j)/Q_L'(z_j)\), with a controlled function \(A\). Substitution into (29) cancels the occupied-set Vandermonde against the product of derivatives. For the set omitting \(z_k\), its coefficient becomes

\[
(-1)^{N(N-1)/2}
\frac{\prod_{j\ne k}A(z_j)z_j^{-(N-2)}}{Q_L'(z_k)}.
\tag{34}
\]

An explicit controlled \(A\), rather than its tautological values \(W_jQ_L'(z_j)\) at the roots, has not been obtained. Equation (34) records a possible cancellation mechanism, not a bound, and grouped terms would still be required near (32).

## Remaining step

Equations (7), (17), (22), and (29) remove four local ambiguities: the light special function, the bare level, the rank-one dual normalization, and the existence of a finite quadrature for Laurent insertions. Applying them to the original index still requires all of the following.

* Identify the relevant elliptic compact contribution with the specified hyperbolic contour, retaining any crossed residues and the external scalar action.
* Control the exact finite-\(\tau\) insertion. It contains the heavy core interaction and the linear-times-periodic terms in (10); it is not automatically a Laurent polynomial covered by (29).
* Bound the complex quadrature weights, or use a dual insertion identity that retains cancellation. A finite number of nodes alone gives no useful total-variation estimate.
* Perform the FI projection with the insertion present. Direct coordinate shifts inside the trace hyperplane are not justified by the one-body \(U(n)\) argument.

No lower bound for the full wall sector or the full superconformal index is asserted here.
