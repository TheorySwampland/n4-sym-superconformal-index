# Exact coherent nome-shift trace

The complete nome-shift sum attached to the cyclic standard configuration is an exact fifty-state spin partition function with periodic pair weights and no one-site field. Its SU constraint has a precise rank-dependent projection. When \(\gcd(N,50)=1\), the constraint can be replaced by fixing one spin; at every rank, a finite Fourier transform gives an exact sum over edge flows with uniform divergence.

The construction retains every signed shift term and its normalization. It does not replace the sum by its largest term or its modulus, and it does not yet bound the signed partition function at large rank.

## Physical pair and cyclic lift

Set

\[
L=50,\qquad
\omega=\frac{-5/4+3i\theta/(2\pi)}{51},\qquad
T=1+L\omega,\qquad
\Delta=\frac23+17\omega,\qquad \theta>0.
\tag{1}
\]

Write \(\Gamma(z)=\Gamma_e(z;\omega,L\omega)\). The gauge-dependent pair factor in the physical index is

\[
W(z)=\frac{\Gamma(\Delta+z)^3\Gamma(\Delta-z)^3}
{\Gamma(z)\Gamma(-z)},\qquad W(-z)=W(z).
\tag{2}
\]

All Cartan, Weyl, and Jacobian factors can be restored through the reference summand below. The physical Bethe pair operator is

\[
S(z)=-\left[
\frac{\theta_0(z+1/3;\omega)}
{\theta_0(z-1/3;\omega)}
\right]^3.
\tag{3}
\]

It is elliptic with periods \(1,\omega\), and \(S(-z)=S(z)^{-1}\). The gamma functional equation gives the exact pair quasi-periodicity

\[
W(z-L\omega)=-S(z)W(z).
\tag{4}
\]

One may derive (4) directly from
\(\Gamma(z+L\omega)=\theta_0(z;\omega)\Gamma(z)\), retaining the physical representatives \((\Delta,\Delta,-2\Delta)\) in the Bethe operator. Equivalently it is the pairwise form of equation (2.8) of [Aharony, Mamroud, Nowik, and Weissman](https://arxiv.org/html/2402.03977v2).

Use the cyclic representatives

\[
v_j=\bar v+\frac{jT}{N},\qquad j=0,\ldots,N-1,
\tag{5}
\]

where \(\bar v\) enforces \(\sum_jv_j=0\). They obey the exact reduced Bethe condition at every rank, as proved in [the Jacobian note](one-nome-jacobian-31.md). Hence shifting one \(v_j\) by \(L\omega\), even without a compensating shift of another coordinate, leaves the full pair product unchanged:

\[
\prod_{k\ne j}\bigl[-S(v_j-v_k)\bigr]=1.
\tag{6}
\]

This remains true after any other coordinates are shifted by integer multiples of \(\omega\).

Let

\[
\mathcal Z(v)=\prod_{j<k}W(v_j-v_k),\qquad
w(m)=\frac{\mathcal Z(v-m\omega)}{\mathcal Z(v)}.
\tag{7}
\]

Equation (6) makes \(w\) a well-defined function on \((\mathbb Z/L\mathbb Z)^N\). It is invariant under adding the same color to all coordinates.

The complete coherent multiplier is

\[
\mathscr C_N=
\sum_{\substack{m\in(\mathbb Z/L\mathbb Z)^N\\
\sum_jm_j=0}}w(m).
\tag{8}
\]

There are exactly \(L^{N-1}\) terms. If \(T_N^{(0)}\) denotes the actual reference Bethe summand at (5), including its original prefactors and Jacobian, the corresponding complete coherent root contribution is exactly

\[
\boxed{\mathscr B_N=T_N^{(0)}\mathscr C_N.}
\tag{9}
\]

No normalization is replaced by its large-rank approximation in this identity.

## Removing pair quasi-periodicity

For \(d=1,\ldots,N-1\), put

\[
z_d=\frac{dT}{N},\qquad
c_d=-S(z_d),\qquad
R_d(m)=\frac{W(z_d-m\omega)}{W(z_d)}.
\tag{10}
\]

All factors in (10) are finite and nonzero. The off-wall condition for the cyclic configuration excludes chiral divisors even after nome shifts; distinctness on the Bethe torus excludes vector divisors.

The normalized ratio \(R_d\) is unchanged when its argument \(z_d\) is replaced by \(z_d+T\). Indeed, the numerator and denominator acquire the same multiplier in (4), since \(S(z_d-m\omega)=S(z_d)\). Therefore the index \(d\) in (10) can be regarded modulo \(N\). Moreover,

\[
R_d(m+L)=c_dR_d(m),\qquad
c_{N-d}=c_d^{-1},\qquad
R_{N-d}(m)=R_d(-m).
\tag{11}
\]

When \(N\) is even, the self-inverse point has
\(S(T/2)=S(1/2)=-1\), so \(c_{N/2}=1\).

Choose logarithms \(\ell_d\) satisfying

\[
e^{\ell_d}=c_d,\qquad
\ell_{N-d}=-\ell_d,\qquad
\ell_{N/2}=0\quad(N\text{ even}).
\tag{12}
\]

Define

\[
g_d(m)=e^{-m\ell_d/L}R_d(m).
\tag{13}
\]

These are genuine periodic clock weights:

\[
g_d(m+L)=g_d(m),\qquad
g_{N-d}(m)=g_d(-m),\qquad g_d(0)=1.
\tag{14}
\]

The exponential factors introduced in (13) cancel in the full product. For a fixed vertex \(j\), the coefficient of \(m_j/L\) in their total logarithm is

\[
\sum_{k\ne j}\ell_{j-k}
=\sum_{d=1}^{N-1}\ell_d=0.
\tag{15}
\]

Here differences of vertex labels are taken modulo \(N\). Consequently

\[
\boxed{
w(m)=\prod_{0\le j<k<N}
g_{j-k}(m_j-m_k).
}
\tag{16}
\]

There is no remaining one-site character or field. Thus only \(N-1\) pair-weight tables, each with \(L\) entries, are required to specify the exact coherent sum.

The logarithm choices have no physical effect. Replacing
\(\ell_d\) by \(\ell_d+2\pi i b_d\), with
\(b_{N-d}=-b_d\), multiplies each pair weight by a color character whose total vertex exponent vanishes by (15). This will become an innocuous relabeling of conserved edge flows below.

The cancellation of one-site fields extends to every admissible reduced Bethe root, including points on the continuous families. For an arbitrary such root \(u\), set \(c_{ij}=-S(u_i-u_j)\). Choose any antisymmetric logarithms \(\ell_{ij}=-\ell_{ji}\) of these multipliers. The reduced equations give

\[
\kappa_i:=\frac1{2\pi i}\sum_{j\ne i}\ell_{ij}\in\mathbb Z,
\qquad \sum_i\kappa_i=0.
\tag{16a}
\]

Integer changes of logarithm branches can make all \(\kappa_i\) zero. Explicitly, choose one distinguished vertex \(v\), change \(\ell_{iv}\) by \(-2\pi i\kappa_i\) for every \(i\ne v\), and change the reversed edge by the opposite amount. Every row sum then vanishes, including the row at \(v\). With those branches,

\[
g_{ij}(m)=e^{-m\ell_{ij}/L}
\frac{W(u_i-u_j-m\omega)}{W(u_i-u_j)}
\tag{16b}
\]

are periodic color weights whose product is exactly the normalized physical integrand. Thus the zero-field clock and conserved-flow descriptions are available on the entire admissible reduced locus classified in batch 31. At a continuous component, this describes the coherent numerator to be included in its period; it does not replace that period by an isolated-root factor \(H_N^{-1}\). The cyclic root has the additional translation symmetry \(g_{ij}=g_{i-j}\).

## Exact SU projection

Let \(g=\gcd(N,L)\). Each common-color orbit in
\((\mathbb Z/L\mathbb Z)^N\) has \(L\) elements and exactly one representative with \(m_{N-1}=0\). If the sum of this representative's colors is \(s\), then the SU condition is

\[
Nc+s=0\pmod L.
\tag{17}
\]

It has \(g\) solutions when \(s=0\pmod g\), and none otherwise. Therefore

\[
\boxed{
\mathscr C_N=
g\!\!\sum_{\substack{m_0,\ldots,m_{N-2}\in\mathbb Z/L\mathbb Z\\
\sum_{j<N-1}m_j=0\pmod g}}
\prod_{j<k}g_{j-k}(m_j-m_k),
\qquad m_{N-1}=0.
}
\tag{18}
\]

In particular, when \(\gcd(N,50)=1\),

\[
\mathscr C_N=
\sum_{m_0,\ldots,m_{N-2}}
\prod_{j<k}g_{j-k}(m_j-m_k)
=\frac1{50}\sum_{m_0,\ldots,m_{N-1}}
\prod_{j<k}g_{j-k}(m_j-m_k).
\tag{19}
\]

This is an exact removal of the SU color constraint on that subsequence. It permits one-coordinate shifts without introducing a compensating double-step interaction with the last coordinate. For example, \(N\equiv1\pmod{150}\) satisfies both \(\gcd(N,50)=1\) and \(3\nmid N\). The latter excludes the regular continuous components described in [the Hesse classification](one-nome-hesse-classification-31.md); it does not exclude singular pole strata.

## Conserved-flow representation

Take the finite Fourier transform

\[
\widehat g_d(r)=\frac1L\sum_{m=0}^{L-1}
g_d(m)e^{-2\pi irm/L},\qquad
g_d(m)=\sum_{r\in\mathbb Z/L\mathbb Z}
\widehat g_d(r)e^{2\pi irm/L}.
\tag{20}
\]

Orient every edge of the complete graph from \(j\) to \(k\) when \(j<k\). For edge colors \(r_{jk}\), define

\[
(\operatorname{div}r)_j
=\sum_{k>j}r_{jk}-\sum_{k<j}r_{kj}.
\tag{21}
\]

Insert the root-of-unity filter for the constraint in (8), then perform every vertex-color sum. This gives the exact identity

\[
\boxed{
\mathscr C_N=L^{N-1}
\sum_{\substack{a\in\mathbb Z/L\mathbb Z\\Na=0}}
\ \sum_{\substack{r\in(\mathbb Z/L\mathbb Z)^{\binom N2}\\
(\operatorname{div}r)_j=-a\ \forall j}}
\prod_{j<k}\widehat g_{j-k}(r_{jk}).
}
\tag{22}
\]

The condition \(Na=0\) follows from summing the divergence constraints and is retained at every rank. When \(N\) is coprime to \(50\), only \(a=0\) remains: the coherent multiplier is a sum over exactly divergence-free flows. Changing the logarithm branches in (12) shifts edge Fourier labels by a fixed divergence-free flow, so (22) is independent of that choice.

This is a signed finite-state model. Neither \(g_d\) nor \(\widehat g_d\) is asserted to be nonnegative. Replacing either by its magnitude would discard the cancellation sought here. The formula specifies the complete sum using periodic interactions and exact conservation laws; it does not by itself provide a polynomial-time contraction or a large-rank estimate.

## Pressure and remaining trace

The individual reference term has a proved positive rate at both fixed parameters \(\theta=1.3,2\), and its Jacobian is regular for every \(N\ge800\). Equation (9) identifies the additional quantity required even before summing other roots:

\[
\frac{\log|\mathscr B_N|}{N^2}
=\frac{\log|T_N^{(0)}|}{N^2}
+\frac{\log|\mathscr C_N|}{N^2},
\tag{23}
\]

whenever \(\mathscr C_N\ne0\). Zeros of \(\mathscr C_N\) are allowed.

At \(\theta=2\), the full physical index converges to a nonzero constant, while the individual term has rate \(11.2940812479\ldots\). The existing forced-cancellation theorem concerns the complete remainder of that individual term. It does not prove that the cancellation happens inside \(\mathscr C_N\): the coherent block may also cancel against other roots, continuous-component periods, or singular strata retained by the exact contour prescription.

At \(\theta=1.3\), neither (16) nor (22) presently determines the signed pressure. Their contribution is an exact global form of the full nome-shift family, with the pair quasi-periodicity and SU constraint removed or explicitly accounted for. Any further lower bound must control this signed trace together with the other sectors of the actual index.

The companion [cavity-residue calculation](one-nome-cavity-residue-32.md) supplies the complementary analytic form: an exact conditional Bethe operator independent of spectator colors, a balance involving complete cyclic sums and chiral residues, and explicit three-particle fusion and nome-carry terms. Those identities retain the extra terms that prevent an immediate telescoping evaluation of (8).
