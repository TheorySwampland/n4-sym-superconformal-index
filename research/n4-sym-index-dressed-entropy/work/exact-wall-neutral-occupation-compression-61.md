# Exact-wall neutral occupation compression

Batch 61. This note extracts the neutral torsion occupation from every terminal population state of the [complete signed recursion](exact-wall-signed-period-recursion-60.md). The orbit product is an explicit nonzero constant. It gives exact cancellation of the neutral mass in all normalized regular Taylor coefficients, together with a uniform analytic-jet norm. Combined with the [divisor occupation bound](exact-wall-divisor-occupation-61.md), the regular data of sufficiently neutral states have subexponential growth on the \(N^2\) scale. The construction first uses complete 200-site orbits and then extends to every nonnegative occupation in the divisor matrix's nullspace, including neutral states supported on only 100 sites.

The homogeneous rational residues and the complete kernel-mark sum are still present. They are not controlled by the analytic estimate below, so neither the full index nor a complete neutral-sector contribution has yet been bounded on that scale. The result concerns the complete state data, rather than the magnitude of a selected positive residue family.

## Full orbit product

Keep the physical complex wall nome, complete pair, and Cartan constant:

\[
 q=-p^{50},\qquad R=p^{100},\qquad
 G=\{\pm p^a:0\le a<100\}\bmod R^{\mathbb Z},
 \qquad
 W(z)=\frac{[\theta(z;p)\theta(1/z;q)]^4}
 {\left[\prod_{r=0}^{33}\theta(p^rz;q)\theta(p^r/z;q)\right]^3}.
 \tag{1}
\]

Here \(W(Rz)=W(z)=W(1/z)\), and the physical index retains \(C^{N-1}/N!\). Set \(s=p^2\), \(y=z^2\), and \(T=s^{50}=R\). The elementary identity \(\theta(v;q)\theta(-v;q)=\theta(v^2;q^2)\) gives

\[
 F(y):=W(z)W(-z)
 =\frac{[\theta(y;s)\theta(y^{-1};T)]^4}
 {\left[\prod_{r=0}^{33}\theta(s^ry;T)\theta(s^r/y;T)\right]^3},
 \qquad F(Ty)=F(y).
 \tag{2}
\]

The orbit product can be evaluated without numerical theta products. Define

\[
 M_r(y)=\prod_{a=0}^{49}
 \theta(s^{r+a}y;T)\theta(s^{r-a}/y;T).
 \tag{3}
\]

Theta multiplication and quasi-periodicity give

\[
 M_0=s^{-1225}y^{-50}\theta(y;s)^2,
 \qquad \frac{M_{r+1}}{M_r}=s^{49-2r},
 \qquad M_r=M_0s^{50r-r^2}.
 \tag{4}
\]

For the numerator orbit,

\[
 \prod_{a=0}^{49}
 \theta(s^ay;s)\theta(s^{-a}/y;T)
 =-s^{-20825}y^{-1275}\theta(y;s)^{51}.
 \tag{5}
\]

For the denominator orbit, \(\sum_{r=0}^{33}(50r-r^2)=15521\), so

\[
 \prod_{r=0}^{33}M_r
 =s^{-26129}y^{-1700}\theta(y;s)^{68}.
 \tag{6}
\]

Taking the fourth and third powers in (2) cancels every theta and \(y\)-factor. Therefore

\[
 \prod_{a=0}^{49}F(s^ay)=s^{-4913},
 \qquad
 \boxed{\prod_{g\in G}W(gz)=K:=p^{-19652}.}
 \tag{7}
\]

The full 200-site product contains two periods of the 50-term product in the first equality. Equation (7) holds as an identity of meromorphic functions, not merely after taking absolute values or choosing a residue configuration. It retains the canonical complex phase of \(p\).

## Cancellation in the regular factor

Let \(v_g\) be the signed divisor order of \(W\) at \(g\), positive for a zero and negative for a pole. The complete divisor satisfies \(\sum_gv_g=0\). Define

\[
 W(ge^t)=t^{v_g}H_g(t),\qquad
 c_g=H_g(0)\ne0,\qquad h_g(t)=H_g(t)/c_g.
 \tag{8}
\]

All \(h_g\) are holomorphic and nonzero in a common neighborhood of zero, and \(h_g(0)=1\). Equations (7)--(8) imply the exact identities

\[
 \boxed{\prod_{g\in G}H_g(t)=K,\qquad
        \prod_{g\in G}c_g=K,\qquad
        \prod_{g\in G}h_g(t)=1.}
 \tag{9}
\]

In particular, for every \(r\ge1\),

\[
 \sum_{g\in G}\partial_t^r\log h_g(t)=0.
 \tag{10}
\]

These are cancellations of all common-offset analytic derivatives of a complete neutral orbit. They do not say that independent transverse offsets cancel.

Choose terminal torsion labels \(g_1,\ldots,g_N\), with the fixed root \(g_N=1\), and let \(n_g\) be their occupations. In local logarithmic offsets the full physical pair product factors as

\[
 \prod_{i<j}W\!\left(\frac{g_i}{g_j}e^{t_i-t_j}\right)
 =A(n)\left[\prod_{i<j}(t_i-t_j)^{v_{g_i/g_j}}\right]
             \mathcal H_n(t),
 \qquad
 \mathcal H_n(t)=\prod_{i<j}h_{g_i/g_j}(t_i-t_j).
 \tag{11}
\]

Here \(A(n)=\prod_{i<j}c_{g_i/g_j}\), with an ordering fixed for the labels. Changing that convention can move signs between \(A\) and the homogeneous rational factor; the full product is unchanged. Since \(h_{g^{-1}}(-t)=h_g(t)\), the normalized regular factor has no such ambiguity.

Peel off the largest complete neutral occupation:

\[
 n_g=m+r_g,\qquad m=\min_g n_g,\qquad
 M=\sum_gr_g=N-200m.
 \tag{12}
\]

Let \(S\) be any set of moved coordinates, with all other offsets set to zero. A direct rearrangement of all pair factors in (11) gives

\[
 \boxed{\displaystyle
 \mathcal H_n(t_S,0)=
 \prod_{i\in S}
 \frac{\prod_{g\in G}h_{g_i/g}(t_i)^{r_g}}{h_1(t_i)}
 \prod_{\substack{i<j\\i,j\in S}}
 \frac{h_{g_i/g_j}(t_i-t_j)}
 {h_{g_i/g_j}(t_i)h_{g_i/g_j}(-t_j)}.}
 \tag{13}
\]

To verify it, first multiply the single-coordinate restrictions with the original occupations \(n_g\). Each moved pair has then been replaced by its two one-coordinate restrictions; the second product corrects exactly those pairs. Finally (9) removes the factor \(m\) from every one-coordinate restriction. The denominator \(h_1\) removes the particle's spurious self-interaction.

Thus every regular Taylor coefficient with a specified active-coordinate set is exactly independent of \(m\), except through the availability of particles with the specified labels. In particular, for uniform occupation,

\[
 \mathcal H_{m\mathbf 1}(0,\ldots,t_i,\ldots,0)
 =h_1(t_i)^{-1}
 \tag{14}
\]

at every rank \(N=200m\). Formula (13) is a statement about the complete physical regular factor at each terminal state. It does not freeze or integrate out the other variables of the original index.

## Scalar normalization

Inversion symmetry gives \(|c_{g^{-1}}|=|c_g|\). Hence

\[
 \log|A(n)|=
 \frac12\sum_{g,h}n_gn_h\log|c_{g/h}|
 -\frac N2\log|c_1|.
 \tag{15}
\]

Using (9) in (15) yields

\[
 \boxed{|A(n)|=
 |K|^{100m^2+mM}|c_1|^{-100m}|A(r)|.}
 \tag{16}
\]

The residual \(A(r)\) is the algebraic pair scalar for those occupations. It is not an index at rank \(M\), and the residual occupations need not retain the fixed physical root.

The exact local double-zero coefficient is \(c_1=\kappa=-C^2\), as in [the full-source fusion normalization](exact-wall-saturated-residue-fusion-59.md). Therefore the Cartan factors cancel the neutral self-interaction in (16):

\[
 |C|^{N-1}|A(n)|
 =|K|^{100m^2+mM}|C|^{M-1}|A(r)|.
 \tag{17}
\]

For uniform occupation this gives the exact normalized regular scalar

\[
 \frac{|C|^{N-1}|A(m\mathbf1)|}{N!}
 =\frac{|K|^{N^2/400}}{|C|N!},\qquad
 \alpha:=\frac{\log|K|}{400}
 =-\frac{4913}{100}\log|p|
 =\frac{4913\pi\sqrt{17}}{34025}
 =1.8703503430183346\ldots.
 \tag{18}
\]

For \(M=o(N)\), the logarithm of the regular scalar in (17), including \(N!\), equals \(\alpha N^2+O(M^2+N\log N)\). This follows because the finite nonzero constants \(c_g\) bound \(|\log|A(r)||\) by a fixed multiple of \(M^2+M\). The number \(\alpha\) is the regular scalar rate, not the pressure of a residue block or of the index.

## Uniform regular-jet norm

Choose \(0<\rho\le1\) so that all \(h_g\) are holomorphic and nonzero for \(|t|\le2\rho\). Choose analytic logarithms \(\ell_g=\log h_g\), with \(\ell_g(0)=0\), and a constant \(L\) bounding all \(|\ell'_g|\) and \(|\ell''_g|\) on that disk. These constants depend only on the fixed physical wall.

For an active set of size \(k\), equation (13) implies, when \(|t_i|\le\delta\le\rho\),

\[
 |\mathcal H_n(t_S,0)|
 \le\exp\!\left[Lk(M+1)\delta+
                 \frac L2k(k-1)\delta^2\right].
 \tag{19}
\]

For the second term, use the exact double-integral expression for
\(\ell_g(x-y)-\ell_g(x)-\ell_g(-y)\), whose absolute value is at most \(L|xy|\). In particular there is no linear contribution from each moved-pair correction.

Let \(J\ge1\), and choose \(\delta=\rho/(M+J+1)\). A Taylor coefficient of total degree at most \(J\) has active support of size at most \(J\). Cauchy's estimate applied only to that support, followed by the number of multi-indices in the \(N-1\) independent offsets, gives

\[
 \boxed{\displaystyle
 \sum_{|\beta|\le J}
 \left|[t^\beta]\mathcal H_n(t_1,\ldots,t_{N-1},0)\right|
 \le
 \binom{N-1+J}{J}
 e^{LJ+L/2}
 \left(\frac{M+J+1}{\rho}\right)^J.}
 \tag{20}
\]

For \(J=0\) the norm is one. This is a bound on the complete normalized physical regular Taylor table at a terminal occupation, not on one selected Taylor coefficient or pair factor.

The exact divisor analysis gives, for every potentially contributing lifted path,

\[
 J\le J_{N,r}:=
 \left\lfloor
 \frac{M^2-F_{34}(M)}2-D^2+N
 \right\rfloor
 \le\frac{M^2}2+N,
 \tag{21}
\]

where \(D\) is the global sign imbalance and
\(F_{34}(M)=(34-a)b^2+a(b+1)^2\) for \(M=34b+a\), \(0\le a<34\). Negative upper bounds exclude the state. Equation (21) uses the known zero factors as well as poles; those homogeneous factors are kept outside \(\mathcal H_n\) in (11).

For uniform occupation, \(J\le N\), and (20) is \(\exp[O(N\log N)]\). More generally,

\[
 M=o\!\left(\frac{N}{\sqrt{\log N}}\right)
 \quad\Longrightarrow\quad
 \log\|\mathcal H_n\|_{\text{Taylor},\,J_{N,r}}=o(N^2).
 \tag{22}
\]

This is an actual large-rank norm statement for all regular physical data in that region of the complete occupation state space. It is uniform over terminal labels and over the inherited residue paths that reach those labels.

## General neutral suboccupation

The uniform peeling in (12) is not needed for the analytic cancellation. Let \(V_{gh}=v(g/h)\), and choose any nonnegative integer occupation \(\nu\le n\) with

\[
 V\nu=0,\qquad n=\nu+r,\qquad
 n_0=\sum_g\nu_g,\qquad M=\sum_gr_g=N-n_0.
 \tag{23}
\]

The root divisor analysis characterizes these vectors by a constant folded occupation \(\nu_{+,a}+\nu_{-,a+50}=L\) and zero global sign imbalance. Thus \(n_0=100L\). The spectator product

\[
 S_\nu(z)=\prod_{g\in G}W(z/g)^{\nu_g}=K_\nu
 \tag{24}
\]

has zero divisor, is elliptic, and is consequently a nonzero constant. At every occupied site, its regularized local expansion gives
\(\prod_gh_{g_i/g}(t)^{\nu_g}=1\). This replaces (9) in the proof of (13). Therefore the exact active-support identity (13) and the analytic bound (20) hold unchanged, with the general residual occupation \(r=n-\nu\).

The magnitude of \(K_\nu\) is fixed universally. Multiplication by \(q=-p^{50}\) exchanges the two members of every folded orbit, so \(\nu+q\nu=L\mathbf1\). Multiplying (24) by its \(q\)-translate gives

\[
 K_\nu^2=K^L,\qquad
 \boxed{|K_\nu|=|K|^{L/2}=|K|^{n_0/200}.}
 \tag{25}
\]

The actual complex phase is defined by (24); no arbitrary square-root branch is substituted. In fact the constant depends only on \(L\): exchanging the two members of one orbit multiplies the spectator product by \(T(z)^{\pm4}\), where \(T(z)=\theta(-z;p)/\theta(z;p)\). The exact identities \(W(qz)/W(z)=T(z)^4\) and \(T(p^az)^4=T(z)^4\) make this factor independent of the orbit label. Equal total sign balance makes all exchange factors cancel between two admissible occupations with the same \(L\).

Repeating (15)--(17), now using \(\sum_h\nu_h\log|c_{g/h}|=\log|K_\nu|\), yields

\[
 \boxed{\displaystyle
 |C|^{N-1}|A(n)|
 =|K|^{(N^2-M^2)/400}|C|^{M-1}|A(r)|.}
 \tag{26}
\]

Thus every fully neutral occupation has the same normalized regular scalar rate \(\alpha\) in (18), including the nonuniform neutral states. The remaining phase and the homogeneous rational factor are retained in the full signed recursion.

Likewise \(V\nu=0\) gives \(\mathcal V(n)=\mathcal V(r)-n_0\) for the total pair divisor order \(\mathcal V\). The jet bound (21), and hence (22), remain valid with this smaller residual mass. The constructive optimal integer peeling is supplied in the divisor note: for each folded orbit one chooses \(t_a=\nu_{+,a}\) in the interval

\[
 \max(0,L-n_{-,a+50})\le t_a\le\min(L,n_{+,a}),
 \qquad \sum_at_a=50L,
 \qquad 0\le L\le\min_a(n_{+,a}+n_{-,a+50}).
 \tag{27}
\]

The largest feasible \(L\) minimizes \(M=N-100L\). Within the displayed bound on \(L\), all intervals are nonempty and their endpoints are integers. The sum condition is therefore feasible exactly when the sum of lower bounds is at most \(50L\) and the sum of upper bounds is at least \(50L\). This includes occupations with \(\min_gn_g=0\) that the initial uniform peeling would leave untouched. It also keeps the original fixed root in the full occupation; the residual vector is only algebraic data, not a new physical index.

## Remaining signed problem

The full finite recursion can be grouped by terminal occupations, keeping the fixed root, every annular representative, and every derivative. Equations (11), (16), and (20) factor and bound the physical regular data in every member of that grouped state. They do not change its incidence.

What remains is the homogeneous rational arrangement
\(\prod_{i<j}(t_i-t_j)^{v_{g_i/g_j}}\), the kernel principal parts and marks, and their complete signed iterated-residue functional. A small net homogeneous degree does not bound that functional: its numerator and denominator can separately have quadratic degree, and coefficients created by their cancellation need not be small. Likewise a common-offset orbit identity does not remove independent transverse offsets.

The [principal-part companion](exact-wall-principal-part-projection-61.md) provides an exact complete one-variable cancellation and a first-transition norm, but also proves that the full rank-three partial transfer has a nonzero degree-one kernel current. Thus simply discarding the kernel module is already incorrect for the full source. For every divisor-neutral occupation it additionally proves that the physical linear regular jet vanishes. An anchor-free neutral residue then retains only the linear kernel insertion, and a kernel-free neutral residue is zero. Kernel poles at the actual anchor allow higher physical jets and remain part of the complete problem.

The new compression isolates two facts that can be used without such a discard: neutral occupation contributes an explicit common regular scalar, and its remaining physical regular Taylor table is subexponential in the regime (22). A full pressure conclusion still requires control of the marked homogeneous rational residue sum, including states with macroscopic residual occupation. No such control is asserted here.
