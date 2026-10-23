# One-nome torsion Bethe family

At the commensurate specialization used in [the Jacobian calculation](one-nome-jacobian-31.md), every rank \(N=3K\ge3\) has three explicit families of solutions to the reduced Bethe equations, each of complex dimension \(2K-1\). Generic members have distinct eigenvalues and no chiral theta zero or pole. Their Jacobians vanish because the families have positive dimension. The isolated cyclic configuration whose individual contribution has positive \(N^2\) rate belongs to none of these families.

This identifies actual finite-rank continuous sectors that a complete signed resummation must retain. It does not evaluate their periods or the full index pressure.

## Torsion specialization

Keep

\[
\omega=\frac{-5/4+3i\theta/(2\pi)}{51},\qquad
T=1+50\omega,\qquad
\Delta=\frac23+17\omega,\qquad \theta>0.
\tag{1}
\]

The physical pair operator is

\[
S(z)=e^{6\pi iz}
\prod_{D\in\{\Delta,\Delta,-2\Delta\}}
\frac{\theta_0(D-z;\omega)}{\theta_0(D+z;\omega)}
=-\left[\frac{\theta_0(z+1/3;\omega)}{\theta_0(z-1/3;\omega)}\right]^3.
\tag{2}
\]

The first expression is equation (2.9) of [Aharony, Mamroud, Nowik, and Weissman](https://arxiv.org/html/2402.03977v2), with the three Bethe representatives kept in the sum-zero convention. The second follows from theta quasi-periodicity and \(-2\Delta=-34\omega-4/3\); it is derived in the companion Jacobian note. The exact reduced equations are

\[
Q_i:=\prod_{j=1}^N S(u_i-u_j)=(-1)^{N-1}.
\tag{3}
\]

Thus the construction uses the reduced condition that survives the central-orbit projector, rather than only \(Q_i/Q_N=1\).

## Theta section and translation

Let \(E=\mathbb C/(\mathbb Z+\omega\mathbb Z)\). Define

\[
\mathcal H_N=\left\{Q\text{ entire}:\quad Q(z+1)=Q(z),\quad
Q(z+\omega)=(-1)^N e^{-2\pi iNz}Q(z)\right\}.
\tag{4}
\]

A section with distinct zeros can be written, up to a nonzero scalar, as

\[
Q(z)=\prod_{j=1}^N\theta_0(z-u_j;\omega),\qquad \sum_j u_j=0,
\tag{5}
\]

after choosing representatives of its zero divisor. Conversely, (5) has the automorphy (4). The divisor of a section of (4) has sum zero in \(E\), so changing the individual lifts by periods makes the sum in (5) exactly zero.

For completeness, \(\dim\mathcal H_N=N\) follows directly from a Fourier expansion. Put \(p=e^{2\pi i\omega}\) and write \(Q(z)=\sum_{n\in\mathbb Z}c_ne^{2\pi inz}\). Then

\[
c_{n+N}=(-1)^N p^n c_n.
\tag{6}
\]

The coefficients \(c_0,\ldots,c_{N-1}\) are arbitrary, and their continuations converge because the powers of \(p\) grow quadratically along each residue class.

Assume \(N=3K\), put \(\zeta=e^{2\pi i/3}\), and define

\[
(AQ)(z)=Q(z+1/3),\qquad
P_j=\frac13\sum_{a=0}^2\zeta^{-ja}A^a,\qquad j=0,1,2.
\tag{7}
\]

The operator \(A\) preserves (4), since \(e^{-2\pi iN/3}=1\), and \(A^3=1\). Let \(V_j=P_j\mathcal H_N\), so \(A|_{V_j}=\zeta^j\). Equation (6) shows that \(V_j\) consists of Fourier modes \(n\equiv j\pmod3\). Therefore

\[
\mathcal H_N=V_0\oplus V_1\oplus V_2,\qquad \dim V_j=K.
\tag{8}
\]

## Exact continuous family

For each \(j=0,1,2\), take a section in

\[
\mathcal L_j:=\mathbb P(\ker P_j)
=\mathbb P\left(\bigoplus_{k\ne j}V_k\right),\qquad
\dim\mathcal L_j=2K-1.
\tag{9}
\]

Restrict to sections with simple zeros and no common zero of any two of \(Q,AQ,A^2Q\). This removes a proper closed set, as proved below. At a zero \(u_i\), \(P_jQ=0\) gives

\[
\zeta^{-j}(AQ)(u_i)+\zeta^{-2j}(A^2Q)(u_i)=0,\qquad
\left[\frac{(AQ)(u_i)}{(A^2Q)(u_i)}\right]^3=-1.
\tag{10}
\]

Equations (2) and (5), on the other hand, imply exactly

\[
Q_i=(-1)^N
\left[\frac{Q(u_i+1/3)}{Q(u_i-1/3)}\right]^3
=(-1)^N
\left[\frac{(AQ)(u_i)}{(A^2Q)(u_i)}\right]^3.
\tag{11}
\]

Thus (10) proves (3). The shifted values in (11) are nonzero, so no zero-over-zero interpretation is used. The corresponding physical theta factors are finite and nonzero.

The same conditions exclude singularities of the physical gamma integrand at every coherent nome shift. With nomes \((p,p^{50})\), vector gamma zeros and poles project to \(u_i-u_j=0\) in \(E\), while chiral gamma zeros and poles project to \(u_i-u_j=\pm1/3\). Distinct roots and (13) exclude these divisors. Shifting any eigenvalue by an integer multiple of \(\omega\) does not change this conclusion. Thus the continuous-family degeneracy is in the Bethe map; the individual physical integrand values are finite and nonzero.

The map from a projective section with simple zeros to its unordered zero divisor is locally one-to-one. Permutations and the finite common-translation ambiguity do not change the dimension \(2K-1\). At a smooth point of these actual families, the kernel of the reduced Bethe Jacobian has dimension at least \(2K-1\), so its rank is at most

\[
(N-1)-(2K-1)=K.
\tag{12}
\]

## Nonempty admissible set

Choose distinct \(r,s\ne j\) and write \(Q=F+G\), with \(F\in V_r\), \(G\in V_s\). Since \(\zeta^r\ne\zeta^s\),

\[
Q(z)=AQ(z)=0\quad\Longleftrightarrow\quad F(z)=G(z)=0.
\tag{13}
\]

The same holds for any two of \(Q,AQ,A^2Q\).

For \(K\ge2\), each eigensection space is base-point free. An elementary proof uses translation by \(1/N\), which preserves (4), commutes with \(A\), and hence preserves every \(V_r\). If a point were a common zero of all sections in \(V_r\), its \(N\) distinct translates by \(1/N\) would also be common zeros. Every nonzero degree-\(N\) section would then have exactly that zero divisor, making all sections proportional and contradicting \(\dim V_r=K\ge2\). Thus one can choose \(F\ne0\), then choose \(G\) outside the finitely many hyperplanes imposing a zero at a zero of \(F\). Their zero divisors are disjoint.

For \(K=1\), each eigensection has one orbit of three zeros. If different eigensections shared a zero, their entire zero divisors would agree. Their ratio would then be a nonzero holomorphic function on \(E\), hence constant, contradicting their different \(A\)-eigenvalues. Their zero divisors are disjoint in this case too.

For such a pair \(F,G\), the meromorphic function \(F/G\) has finitely many critical values. Choosing a nonzero \(c\) away from those values makes the zeros of \(F+cG\) simple. Equation (13) excludes shifted zero collisions. This proves that (9) contains a nonempty open set where the Bethe equations and dimension statement are well-defined.

The three admissible families are disjoint. Two of the projective spaces in (9) intersect only in a pure eigenspace \(\mathbb P(V_r)\); there \(AQ=\zeta^rQ\), so every zero is a forbidden common shifted zero. Such intersections belong to the singular boundary that must be treated separately in a full residue calculation.

## Separation from the positive cyclic term

The positive-action configuration has zero divisor

\[
u_k=\bar u+\frac{kT}{N},\qquad k=0,\ldots,N-1.
\tag{14}
\]

Let \(Q_*\) be its section in (4), and define

\[
(BQ)(z)=e^{2\pi i50z}Q(z+T/N).
\tag{15}
\]

Since \(T=1+50\omega\), \(B\) preserves (4). The divisor (14) is invariant under translation by \(T/N\), so \(BQ_*=bQ_*\) for some \(b\ne0\). But

\[
AB=\zeta^{50}BA=\zeta^2BA.
\tag{16}
\]

Thus \(B\) cyclically permutes \(V_0,V_1,V_2\). A nonzero \(B\)-eigenvector must have a nonzero component in all three: if one vanished, (16) would force the others to vanish. Hence

\[
P_jQ_*\ne0\quad(j=0,1,2).
\tag{17}
\]

The positive cyclic contribution lies outside every family (9). This is exact at every rank divisible by three and does not rely on the asymptotic determinant bound.

## Scope for the complete sum

The construction holds for every \(\theta>0\) in (1), including the target \(\theta=1.3\) and the confined control \(\theta=2\). This is a subsequence result about additional sectors, \(3\mid N\); the separate cyclic-term and Jacobian results hold along all sufficiently large ranks.

An isolated-root formula with \(H_N^{-1}\) cannot be applied directly to (9), where \(H_N=0\). A complete Bethe representation must retain the appropriate periods or resolve these families before summation. This does not prove that these sectors cancel the positive cyclic term or exhaust the non-isolated solution space. It makes explicit why evaluating isolated standard roots and their coherent nome shifts is insufficient for a complete signed-index argument at this specialization.

There is a further exact algebraic handle. At an admissible zero of an arbitrary \(Q=a+b+c\), with \(a\in V_0,b\in V_1,c\in V_2\), the reduced Bethe condition is equivalent to \(abc=0\). The companion [Hesse classification](one-nome-hesse-classification-31.md) uses this identity and a threefold cover to classify the admissible reduced roots at every rank. That additional result still requires a separate treatment of the coherent nome shifts and the periods of the continuous components before any full-pressure conclusion.
