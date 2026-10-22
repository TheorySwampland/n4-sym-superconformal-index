# Closed multirow antipodal current

Date: 2026-10-23. At even nome depth, the closed contribution of \(k\) two-slot rows has a highest antipodal pole of order
\[
2\lfloor k^2/4\rfloor+1.
\]
Its coefficient is an explicit positive rational contact integral times the complete physical gamma activities and the original insertion. This is an actual closed non-diagonal current, not a selected pointwise residue or an absolute envelope.

The rational contact admits exact low-width evaluations and a quadratic suppression bound in the balanced case. These results control its highest coefficient. The full scalar residue still requires the lower normal coefficients, and other Young classes may contribute at the same total deficit. No cancellation claim for the full deficit sum or the Abel tail follows. The deduction awaits independent review.

The physical two-row factors are [even nome depth](double-scalar-even-nome-depth-pinch.md). The rational integral and its estimates are proved in [antipodal contact constant](double-scalar-antipodal-contact-constant.md), [two-center contact](double-scalar-two-center-contact.md), and [exterior-square derivation](double-scalar-two-center-exterior-square.md).

## Physical row family

Fix a positive integer \(s\), generic nomes and generic \(u\), and set
\[
t_0=-p^{-s},\qquad
h=1-p^{2s}t^2,\qquad t=t_0\sqrt{1-h}.
\tag{1}
\]
The physical rank is \(N=2k\), with \(k\ge2\). The family consists of \(k\) two-slot rows, of total deficit \(D=k\), and no singleton spectator. Its original closed normalization is
\[
\mathcal J_k(h)
=\frac1{k!}\int_{\mathbb T^k}
\mathfrak A_2(t,u)^k
\prod_{i<j}\mathfrak R_{2,2}(v_i/v_j;t,u)\,
B_{2k}\!\left(\bigsqcup_i\{v_i,tv_i\}\right)d\mu(V).
\tag{2}
\]
The full gamma factors include the physical exponential source and all nonadjacent pairs. The abelian divisor remains outside (2).

Use the exact nonzero constants of the even-depth note,
\[
\mathfrak A_2(t,u)=\frac{\mathcal V}{h}+O(1),
\qquad
\mathcal V=V_{2s},
\qquad
\mathcal C=C_s.
\tag{3}
\]
The full row-pair normal factors satisfy
\[
\mathfrak R_{2,2}(z,h)=U_{\rm diag}(z,h)Q_{1-h}(z),
\qquad U_{\rm diag}(1,0)=\mathcal V^2,
\tag{4}
\]
near the diagonal, and
\[
\mathfrak R_{2,2}(-\zeta,h)
=\frac{U_{\rm anti}(\zeta,h)}
{(1-\sqrt{1-h}\,\zeta)(1-\sqrt{1-h}/\zeta)},
\qquad U_{\rm anti}(1,0)=\mathcal C
\tag{5}
\]
near the antipode. These are canceled physical factorizations. Assume the finite remaining divisor set is isolated from the original-root torus, as in the even-depth note. No gap is imposed at either divisor in (4)–(5).

## Two-group scaling

Take \(a+b=k\), \(a,b\ge1\), and write the roots near one antipodal pair as
\[
v_i=v\,e^{ihx_i}\quad(1\le i\le a),\qquad
v_{a+j}=-v\,e^{ihy_j}\quad(1\le j\le b),
\qquad x_1=0.
\tag{6}
\]
The diagonal factors have the exact scaled limit
\[
Q_{1-h}(e^{ihz})\longrightarrow\frac{z^2}{1+z^2},
\tag{7}
\]
while (5) has limit
\[
h^2\mathfrak R_{2,2}(-e^{ihz},h)
\longrightarrow\frac{\mathcal C}{z^2+1/4}.
\tag{8}
\]

There are \(ab\) opposite-group pairs, \(\binom a2+\binom b2\) same-group pairs, and \(k-1\) relative integration coordinates. The root-pair current therefore has normal order
\[
p(a,b)=2ab-k+1.
\tag{9}
\]
Its normalized transverse coefficient is
\[
Z_{a,b}
=\int_{\mathbb R^{a+b-1}}
\prod_{i<i'}\frac{(x_i-x_{i'})^2}{1+(x_i-x_{i'})^2}
\prod_{j<j'}\frac{(y_j-y_{j'})^2}{1+(y_j-y_{j'})^2}
\prod_{i,j}\frac1{(x_i-y_j)^2+1/4}
\,\frac{d^{\,k-1}(x,y)}{(2\pi)^{k-1}}.
\tag{10}
\]
There is no \(1/(a!b!)\) in this labeled integral.

The coefficient limit is justified on a fixed small antipodal tube. Keep a cross-edge spanning tree and bound all other cross factors by four. The resulting product of \(k-1\) Cauchy factors is integrable in the relative variables. The same-group factors are bounded by one in the limit and by a fixed constant at positive \(h\). This gives a common integrable majorant after scaling, so that the physical smooth factors and the full insertion may be evaluated on the contact alphabet.

In particular, \(0<Z_{a,b}<\infty\). This argument is for each fixed \(k\) as \(h\to0\); it does not assert a rank-uniform remainder in that limit.

## Highest closed coefficient

The largest value in (9) occurs for
\[
a=\lfloor k/2\rfloor,\qquad b=\lceil k/2\rceil.
\tag{11}
\]
Every other contact arrangement decomposes into smaller antipodal components. A component of size \(q\) contributes at most \(2\lfloor q^2/4\rfloor-q+1\), and the sum for a proper component partition is strictly below the value in (9) for the balanced full component. A cover by sufficiently small angular tubes makes this comparison explicit: an antipodal contact graph is bipartite, and its connected vertices lie near a common pair of opposite phases. Diagonal factors are bounded and create no additional negative power.

After multiplying the internal activities (3), the highest order of the selected closed family (2) is therefore
\[
\boxed{\mu_k=2ab+1=2\lfloor k^2/4\rfloor+1.}
\tag{12}
\]
For the paired central/diffuse insertion \(B_{2k}=1\), its coefficient is generically nonzero.

Let
\[
\nu_k=
\begin{cases}
\frac12\binom{k}{k/2},&k\ \text{even},\\[1mm]
\binom{k}{\lfloor k/2\rfloor},&k\ \text{odd},
\end{cases}
\tag{13}
\]
which counts the unordered labeled antipodal splittings. Define the actual contact alphabet
\[
Z_{a,b}(v)=
a\,\{v,t_0v\}\ \sqcup\
b\,\{-v,-t_0v\},
\tag{14}
\]
where multiplicity means physical repeated slots. The exact leading current is
\[
\boxed{
\lim_{h\downarrow0}h^{\mu_k}\mathcal J_k(h)
=
\frac{\nu_k}{k!}\,
\mathcal V^{\,k^2-2ab}\,
\mathcal C^{\,ab}\,
Z_{a,b}
\int_{\mathbb T}B_{2k}(Z_{a,b}(v))\,d\mu(v).
}
\tag{15}
\]
The power of \(\mathcal V\) is \(k+2[\binom a2+\binom b2]=k^2-2ab\). All balanced assignments have the same coefficient after common rotation and root permutation, so they do not cancel within this closed row family.

For \(k=2\), (15) is \(\mathcal V^2\mathcal C/(2h^3)\), reproducing the actual two-row contact. For \(k=3\), the coefficient is \(\mathcal V^5\mathcal C^2/(4h^5)\), since \(Z_{1,2}=1/2\). For \(k=4\), it is \(\mathcal V^8\mathcal C^4/(96h^9)\), since \(Z_{2,2}=1/12\). These are coefficients of the selected complete row family; only the previously established \(k=2\) shape classification proves noncancellation in the whole fixed-deficit sum.

## Quantitative contact factor

The exact evaluations include
\[
Z_{1,b}=\frac1{b!},
\tag{16}
\]
and
\[
Z_{2,b}
=
\frac{\binom{2b}{b}}{(b!)^3}\frac b{b+1}
\left[
\frac{3b}{2(2b-1)}-H_{2b-1}+H_{b-1}
\right].
\tag{17}
\]
Thus \(Z_{2,3}=7/864\); a rectangle-hook product does not describe the general constants.

For a balanced contact,
\[
\boxed{Z_{m,m}\le m!\,4^{-m(m-1)/2}.}
\tag{18}
\]
This follows from the exact Cauchy determinant in the cross interaction, Andréief integration, and a spanning-tree bound for the remaining factors \(z^2/(1+z^2)^2\). The proof is in the contact-constant note.

Since \(\nu_{2m}/(2m)!=1/[2(m!)^2]\), equations (15) and (18) imply for the unfiltered leading coefficient
\[
\left|\lim_{h\downarrow0}h^{2m^2+1}\mathcal J_{2m}(h)\right|
\le
\frac{
|\mathcal V|^{2m^2}|\mathcal C|^{m^2}
}{2m!}\,4^{-m(m-1)/2}.
\tag{19}
\]
The complete rational contact supplies quadratic suppression in this coefficient. It does not remove the high normal pole or estimate its lower Laurent coefficients.

## Original source and mark

No far physical monomial was folded out of the insertion. On (14),
\[
p_1=(a-b)(1+t_0)v,\qquad
p_{-1}=(a-b)(1+t_0^{-1})v^{-1},
\]
and hence
\[
Q_{2k}
=1-\frac{(a-b)^2(1+t_0)(1+t_0^{-1})}{4k^2}.
\tag{20}
\]
For even \(k\), \(a=b\) and the leading contact is exactly at \(Q_{2k}=1\). The central filter vanishes there; its diffuse companion is one. The coefficient in (15) is therefore compatible with pairing the two filters on the same physical stratum. It does not support dropping the diffuse current.

The original roots at \(v\) and \(-v\) retain respectively \(a\) and \(b\) Fourier marks. On additive lifts the original trace restricts to
\[
k\xi_v+b/2,
\tag{21}
\]
with the inherited periodic branches. Each mark still carries its whole two-slot row. The normalized full torus and its compact trace projection have the same complete branch and coarea normalization; a selected real-Fourier chart is not enlarged by this statement.

The scalar residue requires
\[
-\frac12[h^{\mu_k-1}]
\frac{h^{\mu_k}\mathcal J_k(h)}{1-h}.
\tag{22}
\]
Its normal-jet budget is \(\mu_k-1=2ab=O(k^2)\), rather than the \(k-1\) budget of the isolated diagonal theorem. Formula (15) controls only its highest coefficient.

The contrasting bare-core result in [cyclotomic theta current](double-scalar-cyclotomic-theta-current.md) has pole order at most \(\lfloor k/2\rfloor\) on \(k\) unfused roots. There is no contradiction: captured rows add physical theta factors, and those factors are singular at this antipodal stratum. The present closed calculation shows concretely why they cannot be placed in that theorem's regular source without another current reduction.

The remaining task is the full higher principal part of this captured-state contact, its coupling to retained core roots, and its signed combination with the other Young classes and the residual Abel operation. Neither the positive local constant nor its bound permits those joint terms to be replaced by independent scalar activities.
