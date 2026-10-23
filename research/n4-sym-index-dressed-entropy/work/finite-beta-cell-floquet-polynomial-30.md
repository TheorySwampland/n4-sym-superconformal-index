# Polynomial control of the full cell spectrum

Date: 2026-10-23. A coefficient-space pencil computes the complete interacting Bloch spectrum of any regular two-color cotangent cell without evaluating its roots. It proves that the entire grouped four-site coupling path has no collective instability, at any real Bloch frequency. It also proves that every repetition of the five-site cell and either classified six-site cell has only the translation zero mode. The five-site cell nevertheless has two optical eigenvalues in the right half-plane. Invertibility and spectral stability are different requirements.

These are frozen microscopic results. A general consequence supplies a rank-uniform inverse for the cotangent-plus-Gaussian Jacobian of each fixed cell whose Bloch pencil is nonsingular. The constant is not evaluated here, so the full modular source is not absorbed by this consequence. Variable-density matching, actual stationarity, and participation in the signed gauge integral remain open. The deduction awaits separate independent review.

The inputs are [the colored cell equation and four-site path](finite-beta-period-four-critical-cell-28.md), [the quadratic-color classification](finite-beta-quadratic-color-cell-classification-29.md), and [the physical Bloch normalization](finite-beta-grouped-cell-bloch-29.md). The [exact program](finite_beta_cell_floquet_polynomial_30.py) and [result](finite_beta_cell_floquet_polynomial_30.json) retain the algebra below. All frequency assertions follow from polynomials, without a frequency sample or a root search.

## Coefficient pencil

Let a cell have length \(l=n+k\), with monic simple disjoint nonzero-root polynomials \(A,B\) of degrees \(n,k\). At source coupling \(\lambda\), its stationary equation is

\[
z(AB)''-(l-1-\lambda k)A'B-(l-1+\lambda n)AB'=0.
\tag{1}
\]

Write \(D=z\partial_z\), and let \(a,b\) vary over polynomials of degrees below \(n,k\). The Sylvester map

\[
\mathsf H(a,b)=aB+Ab
\tag{2}
\]

is an isomorphism onto polynomials of degree below \(l\): its kernel would imply \(A\mid a\), hence \(a=b=0\). Define the square coefficient pencil

\[
\begin{aligned}
\mathsf L_\theta(a,b)
={}&(D+\theta)^2\mathsf H(a,b)\\
&-(l-\lambda k)\bigl[((D+\theta)a)B+(DA)b\bigr]\\
&-(l+\lambda n)\bigl[a(DB)+A((D+\theta)b)\bigr].
\end{aligned}
\tag{3}
\]

Every term has degree below \(l\). If \(J(\theta)\) denotes the complete Bloch Jacobian of the infinite repeated microscopic cell, then

\[
\boxed{
J(\theta)\sim \frac{4\pi^2}{l^2}\mathsf H^{-1}\mathsf L_\theta,
\qquad
\det(xI-J(\theta)/\pi^2)
=\frac{\det(x\mathsf H-4\mathsf L_\theta/l^2)}{\det\mathsf H}.
}
\tag{4}
\]

The similarity in (4) is not asserted to be unitary. It is appropriate for an exact spectrum and determinant, rather than an immediate Euclidean norm bound.

Here is a proof retaining the Bloch gauge. Put \(P=AB\), let \(w_i\) be its roots, and use centered logarithms \(w_i=e^{2\pi iq_i/l}\), with any common scale. At a root of color \(A\) or \(B\), respectively,

\[
\frac{D^2P(w_i)}{DP(w_i)}=d_i,
\qquad
d_i=l-\lambda k\quad\hbox{or}\quad l+\lambda n.
\tag{5}
\]

For a coefficient variation \(H=\mathsf H(a,b)\), the logarithmic root variation is

\[
\dot q_i=-\frac{l}{2\pi i}\frac{H(w_i)}{w_iP'(w_i)}.
\tag{6}
\]

At zero frequency, differentiation of (1) at its roots gives (4). Moving-node terms vanish because (1) is identically zero at the base cell. In the evaluation coordinate \(H(w_i)/(w_iP'(w_i))\), the operator \(D\) on degree-below-\(l\) interpolation polynomials has entries

\[
\mathsf D_{ij}=\frac{w_j}{w_i-w_j}\quad(i\ne j),
\qquad \mathsf D_{ii}=\frac{d_i-1}{2}.
\tag{7}
\]

The change from \(\mathsf L_0\) to \(\mathsf L_\theta\) is \(2\theta DH+\theta^2H-d_i\theta H\) at root \(i\). Thus it adds the off-diagonal entry \(2\theta w_j/(w_i-w_j)\) and the diagonal \(-\theta(1-\theta)\). Multiplication by \(4\pi^2/l^2\), followed by the gauge

\[
E(\theta)=\operatorname{diag}(e^{2\pi i\theta q_i/l}),
\tag{8}
\]

is exactly the absolutely convergent cotangent-derivative sum. Explicitly, if \(s=\theta(1-\theta)\),

\[
\begin{gathered}
J(\theta)=\pi^2E(\theta)
\left[D_0+\theta C-\frac{4s}{l^2}I\right]E(\theta)^{-1},\\
(D_0)_{ij}=-\frac8{l^2}\frac{w_iw_j}{(w_i-w_j)^2},\qquad
C_{ij}=\frac8{l^2}\frac{w_j}{w_i-w_j}\quad(i\ne j),\\
(D_0)_{ii}=-\sum_{j\ne i}(D_0)_{ij},\qquad C_{ii}=0.
\end{gathered}
\tag{9}
\]

The identity is exact for a finite ring of \(K\) repeated cells at every frequency \(\theta=j/K\). It follows either from cotangent multiplication or by summing its periodic partial fractions. Hence (4) also computes every finite-ring eigenvalue.

There is an algebraic interpretation. A coefficient variation of a repeated cell \(A(z^d),B(z^d)\) in residue class \(r\bmod d\) has the form \(z^ra(z^d),z^rb(z^d)\). Differentiating its stationary equation gives

\[
d^2z^{r-1}\mathsf L_{r/d}(a,b)(z^d).
\tag{10}
\]

Terms containing \(1/d\) cancel by the product rule. Thus collective resonances of arbitrarily many cells are fractional-degree versions of the original polynomial linearization.

## Universal long-wave mode

Assume the isolated cell has only its translation kernel. Its Jacobian is complex symmetric with left and right null vector \(\mathbf1\). Differentiating (9), the gauge commutator contributes zero between these null vectors. For each unordered pair,

\[
\frac{w_j}{w_i-w_j}+\frac{w_i}{w_j-w_i}=-1.
\]

Consequently its simple acoustic eigenvalue obeys

\[
\boxed{
\lambda_{\rm ac}(\theta)
=-\frac{4\pi^2}{l}\theta+O(\theta^2).
}
\tag{11}
\]

The coefficient does not depend on the colors, root positions, or source coupling. Reversal of the repeated-cell convolution gives \(J(1-\theta)=J(\theta)^T\), so the other endpoint has the same expansion in \(1-\theta\). In particular the characteristic polynomial is a polynomial in \(s\), because (4) is polynomial in \(\theta\) and invariant under \(\theta\mapsto1-\theta\).

For physical scaling \(N=lK\), a fixed nonzero Fourier integer \(j\) therefore has

\[
N\lambda_{\rm ac}(j/K)\longrightarrow-4\pi^2|j|.
\tag{12}
\]

The physical Gaussian derivative adds \(2\pi i\). The resulting low-frequency symbol is \(-4\pi^2|j|+2\pi i\); its nonzero limit is independent of the microscopic cell. Optical nonnormality still matters for quantitative constants and for matching a variable cell.

## The entire grouped four-site path

Use the explicit regular path

\[
\begin{gathered}
A=z^2-2z+b_\lambda,\qquad
B=z^2-2r_\lambda z+r_\lambda^2b_\lambda,\\
r_\lambda=\frac{2\lambda+3}{2\lambda-3},\qquad
b_\lambda=\frac{2(9-4\lambda^2)}{9-8\lambda^2},
\qquad0\le\lambda\le1.
\end{gathered}
\tag{13}
\]

Set \(w=1-\lambda^2\). Write

\[
\det(xI-J(\theta)/\pi^2)=x^4+A_3x^3+A_2x^2+A_1x+A_0.
\]

The coefficient pencil gives

\[
\begin{aligned}
A_3={}&s+2w+\tfrac12,\\
A_2={}&\frac{162s^2+864sw+216s+368w^2+488w+35}{432},\\
A_1={}&\frac{162s^3+1620s^2w+405s^2+2208sw^2+2928sw+210s
+256w^3+672w^2+480w+50}{2592},\\
A_0={}&\frac{s}{20736}\bigl[
81s^3+(1296w+324)s^2
+(3456w^2+4752w+540)s\\
&\hspace{35mm}+2048w^3+5376w^2+3840w+400\bigr].
\end{aligned}
\tag{14}
\]

Every displayed coefficient is positive for \(s>0\), \(w\ge0\). More strongly, both

\[
A_3A_2-A_1,
\qquad
A_3A_2A_1-A_1^2-A_3^2A_0
\tag{15}
\]

have strictly positive rational coefficients as polynomials in \(s,w\). Their complete expansions are retained in the program result; the second has 28 monomials and positive constant term \(2750/6718464\).

These identities prove spectral stability without estimating root moduli. A nonzero imaginary root \(x=iy\) would require \(y^2=A_1/A_3\), and its real equation would contradict the second inequality in (15). The determinant excludes zero when \(s>0\). At \(\lambda=0\), the repeated pattern is a real uniform lattice, whose cotangent Jacobian is a negative weighted Laplacian, strictly negative at every nonzero Bloch frequency. Continuous variation of \(\lambda\) cannot move an eigenvalue across the imaginary axis. At \(s=0\), the cubic optical factor satisfies the first inequality in (15), so the same argument excludes an optical crossing there.

Thus the whole path, including arbitrarily many interacting copies, has only translation at zero frequency and otherwise has spectrum in the open left half-plane. This extends the physical-endpoint result of batch 29 to every coupling. It does not assert that its original real slice is a descending contour.

## Five-site and six-site repetition

For the physical five-site cell, normalize

\[
A=z^2+az+1,\qquad
B=z^3-\tfrac72az^2+7z-\tfrac{1029}{26}a,
\qquad49a^2=52.
\tag{16}
\]

The two signs of \(a\) are equivalent by common scaling. The exact determinant is

\[
\boxed{
\det(J(\theta)/\pi^2)
=-\frac{4s}{791015625}
(20736s^4+207360s^3+861408s^2+2749264s+3105375).
}
\tag{17}
\]

It never vanishes for \(0<\theta<1\). Since the isolated cell is nondegenerate, every finite repetition has only common translation in its kernel.

It is nevertheless spectrally unstable. The optical characteristic polynomial at zero frequency is

\[
x^4+\frac{1012500}{1265625}x^3
+\frac{307950}{1265625}x^2
+\frac{97111}{1265625}x
+\frac{24843}{1265625}.
\tag{18}
\]

For its coefficients \(c_3,c_2,c_1,c_0\),

\[
c_3c_2-c_1>0,\qquad
c_3c_2c_1-c_1^2-c_3^2c_0
=-\frac{5629110361}{1601806640625}<0.
\tag{19}
\]

There are exactly two right-half-plane roots. An elementary count avoids a numerical root test. There is no imaginary root by the same substitution as above, and positive coefficients exclude a positive real root. If all four roots were in the left half-plane, the polynomial could be grouped into \((x^2+ux+v)(x^2+wx+z)\) with \(u,w,v,z>0\). Its last expression in (19) would then equal

\[
uw\bigl[(v-z)^2+(u+w)(uz+wv)\bigr]>0,
\]

a contradiction. Four right-half-plane roots would contradict their negative real sum. Complex conjugation therefore leaves exactly two. This does not contradict the previous finite-cell inverse or the nonsingularity of (17).

For either classified physical six-site cell, use

\[
\begin{gathered}
A=z^2+az+1,\qquad45a^4-84a^2+16=0,\\
B=z^4-3az^3+\frac{15a^2-8}{2}z^2
+\frac{-45a^3+54a}{2}z+\frac{315a^2-378}{2}.
\end{gathered}
\tag{20}
\]

Then \(\det(J/\pi^2)=sQ(s,a^2)/830376562500\), where

\[
\begin{aligned}
Q(s,a^2)={}&1562500s^5+34375000s^4
+(227875000+37968750a^2)s^3\\
&+(481950000+779625000a^2)s^2
+(4187143125a^2-24678000)s\\
&+5130505170a^2-567290304.
\end{aligned}
\tag{21}
\]

Both \(a^2=(14\pm2\sqrt{29})/15\) exceed \(1/5\). Every coefficient of (21) is positive already at \(a^2=1/5\), and every coefficient is nondecreasing in \(a^2\). Thus both six-site cells have no additional zero frequency under any repetition. No stability claim for their full spectrum is needed here.

## Rank-uniform bare inverse

Here is a qualitative consequence usable beyond these small cells. Fix a regular cell such that \(J(0)\) has only its translation kernel and \(J(\theta)\) is invertible on \(0<\theta<1\). Let \(\mathsf G_N\) be the physical cotangent Jacobian of its \(K\)-fold repetition, scaled to \(N=lK\) particles, plus the actual Gaussian derivative \(2\pi iI\) on the trace-zero section. Then there are constants \(C,N_0\), depending on that fixed cell, for which

\[
\boxed{\|\mathsf G_N^{-1}\|_{\infty\to\infty}\le C,
\qquad N\ge N_0,\quad l\mid N.}
\tag{22}
\]

To prove this, separate the simple acoustic eigenprojection near each endpoint from the uniformly invertible optical part. Formula (11) gives, for sufficiently small positive \(\theta\),

\[
\operatorname{Re}\lambda_{\rm ac}(\theta)
\le-\frac{2\pi^2}{l}\theta.
\]

The analytic spectral projections are bounded on this fixed neighborhood. Hence the nonzero-frequency inverse of \(NJ(j/K)+2\pi iI\) has entrywise norm at most \(C/[1+\min(j,K-j)]\), uniformly in \(K\). On the remaining compact frequency interval, ordinary inverse continuity gives the stronger \(O(N^{-1})\) bound. The zero-frequency optical inverse is also \(O(N^{-1})\); its constant mode is omitted by the trace condition. Parseval and Cauchy–Schwarz on each inverse discrete-Fourier entry now use the convergent sum \(\sum_{j\ge1}j^{-2}\), proving (22).

Compactness makes the constants uniform along the entire four-site path, using (14)–(15) and its pole-free centered logarithms. The same conclusion applies separately to the five-site cell and both six-site cells, despite the five-site optical instability.

The modular-source perturbation requires a quantitative product bound with \(C\), not mere finiteness. The explicit physical-endpoint bound from batch 29 remains the available result that absorbs that source. This note supplies a general coefficient-space spectral mechanism and further all-repetition building blocks; it does not close the variable-density or signed-cycle steps of the original entropy problem.
