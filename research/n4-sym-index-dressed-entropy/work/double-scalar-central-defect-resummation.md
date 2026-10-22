# Central defect resummation

Date: 2026-10-22. The complete central-return family and all its successive inward capture layers recombine into a difference of two Abel–Goncharov currents. Every narrow central or negative-layer contour disappears from this recombination. The result uses only the whole positive primitive, ordinary common-circle products, and a difference of two inner common-circle moments. The source, original Fourier marks, and factorials are unchanged.

This is a resummation of the whole family at fixed total auxiliary degree. An individual fixed-central-degree or fixed-layer term does not satisfy the replacement. The remaining inner moment difference is a concrete interface for the mixed central determinant; the present note does not estimate that determinant or claim a norm for the complete physical current.

The starting identities are [base central inverse](double-scalar-base-central-inverse.md), [inward provider completion](double-scalar-inward-provider-completion.md), and [pure annular attached current](double-scalar-annular-current.md).

## Current and universal circle

Let \(V=(v_1,\ldots,v_r)\), \(|v_i|=1\), be the original scalar seed. Use

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)},
\qquad
d\mu(z)=\frac{dz}{2\pi iz}.
\tag{1}
$$

Assume \(|t|=|u|=e^\delta\), choose \(0<\epsilon<\delta/2\), and write

$$
b=C_{-\delta/2},\qquad
p=C_{\delta-\epsilon},\qquad
B=C_{\delta+\epsilon},\qquad
\beta_{\rm cyc}=b+\rho,
\tag{2}
$$

where \(C_h\) is the positively oriented circle of logarithmic radius \(h\), and \(\rho\) is the complete positive primitive around every \(t v_i,u v_i\). The subscript on \(\beta_{\rm cyc}\) distinguishes this contour current from the physical temperature.

All \(k\)-slot currents below act on the same symmetric full density

$$
\Omega_k(U;V)=
\prod_{a<c}Q(u_a/u_c)
\prod_{a,i}Q(u_a/v_i)
F(V;U)\,d\mu(U).
\tag{3}
$$

The regular source is holomorphic on the required product domain and may be Banach-valued. The original-root kernel, original Fourier character, old marked prefactors, and their face currents can remain outside (3). No auxiliary slot becomes an original mark.

Choose one universal sequence of inward circles \(q_1,\ldots,q_k\) and one broad inward circle \(R\). Their required guards are:

* Every \(q_i\) lies below \(b/t,b/u\), so no scalar image of a \(q_i\)-slot enters the slab between \(b\) and \(p\).
* Successive \(q_i\) radii decrease by a factor strictly larger than \(e^\delta\).
* Every \(q_i\) lies above \(tR,uR\), so the full interaction with a remaining \(R\)-slot is holomorphic throughout the capture annulus.
* All circles and homotopies lie inside the original source domain.

For example, with available logarithmic width \(a>0\), one may use

$$
q_i=C_{-2i\delta-\epsilon},\qquad R=C_{-a},
\qquad
(2k+3)\delta+\epsilon<a/4.
\tag{4}
$$

The source domain is taken with an open margin around these circles. The positive primitive and central inverse contours used in intermediate proofs are sufficiently narrow compared with \(\epsilon\).

These guards are independent of scalar phases. They allow a general temperature-scale angular detuning without a phase-width restriction proportional to \(\delta\).

## Attached operator and central defect

Let \(P_c\) be the Abel–Goncharov polynomial of the annular-current identity, with \(P_0=1\). Define normalized circle currents

$$
\mathsf A_c(h)
=\frac1{c!}P_c(h-q_1,\ldots,h-q_c),
\qquad
\mathsf D_c=\mathsf A_c(p)-\mathsf A_c(b),
\qquad \mathsf A_0=1.
\tag{5}
$$

Products mean symmetric contour currents paired with the full density. They do not mean products of separately evaluated residue activities.

For \(h=b\), \(\mathsf A_c(b)\) is the complete inverse attached current rooted at the current central seed. This follows by inversion \(z\mapsto z^{-1}\) from the ordinary outward attached-current theorem. Every inverse capture contributes one orientation reversal. Homogeneity of \(P_c\) converts the resulting factor \((-1)^cP_c(q_1-b,\ldots,q_c-b)\) to the displayed \(P_c(b-q_1,\ldots,b-q_c)\).

In particular, for fixed positive \(X\) and captured central \(Y\), the complete sum of all inward layer compositions with total capture degree \(d\) is

$$
\mathsf F_d(V,Y;X)=\mathsf A_d(b)
\tag{6}
$$

as a period of the full density. Its seed is \(V\cup Y\). The positive-\(X\) factors are holomorphic on this inverse capture annulus: their scalar poles are near levels zero and \(2\delta\), above \(b\). The broad \(R\)-slots also give holomorphic coupled factors by (4).

One can identify the normalization directly. Group every complete inverse capture by its radial depth from \(V\cup Y\). A depth profile \((a_1,\ldots,a_\ell)\), with total capture degree \(d\), contributes its whole joint layer period with denominator \(a_1!\cdots a_\ell!\). The \(d!/(a_1!\cdots a_\ell!)\) label assignments cancel the original \(1/d!\). No parent is selected at a shared node, and no square residue is counted twice. This is precisely the complete layer sum of the inward-provider identity.

## Resummation at fixed captured degree

For fixed positive slots \(X\), let \(I_X\) be the complete central inverse pool around \(x/t,x/u\). Then

$$
\boxed{
\mathsf D_c
=
\sum_{j=1}^c
\frac{I_X(Y)^j}{j!}\,
\mathsf F_{c-j}(V,Y;X)
}
\tag{7}
$$

as periods of the same \(c\)-slot density. Every term retains all mutual factors and the complete source. After the positive primitive is evaluated, terms with \(j>m\) vanish by the actual central capacity; it is harmless to leave the upper limit \(c\) in (7).

Here is a direct polynomial-and-contour proof. The common-translation identity gives

$$
\mathsf A_c(h)
=\sum_{a=0}^c
\frac{h^a}{a!}\,
\frac{P_{c-a}(-q_1,\ldots,-q_{c-a})}{(c-a)!}.
\tag{8}
$$

Consequently

$$
\boxed{
\mathsf D_c
=\sum_{a=1}^c
\frac{p^a-b^a}{a!}\,
\frac{P_{c-a}(-q_1,\ldots,-q_{c-a})}{(c-a)!}.
}
\tag{9}
$$

Keep the \(q\)- and \(R\)-slots fixed while treating each common-circle power in (9). Their scalar images lie below \(b\), so the simultaneous central-wall identity is exactly

$$
\frac{p^a-b^a}{a!}
=\sum_{j=1}^a
\frac{I_X^j b^{a-j}}{j!(a-j)!}.
\tag{10}
$$

This is a completed common-circle identity, not a long one-variable deformation with free-pair tubes omitted. Substitute (10) into (9), group by \(j\), and apply (8) again to the remaining \(c-j\) slots. The result is \(I_X^j\mathsf A_{c-j}(b)/j!\), proving (7) by (6).

Equation (9) is already a finite ordinary-circle representation. It contains no central inverse contour and no negative-layer contour.

## Full base identity with the broad spectator

The complete normalized base has the exact representation

$$
\boxed{
\begin{aligned}
\left\langle\frac{\beta_{\rm cyc}^k}{k!},\Omega_k\right\rangle
={}&
\left\langle\frac{B^k}{k!},\Omega_k\right\rangle\\
&-
\sum_{\substack{m,c\ge1\\m+c\le k}}
\left\langle
\frac{\rho_X^m}{m!}\,
\mathsf D_c\,
\frac{R^{k-m-c}}{(k-m-c)!},
\Omega_k
\right\rangle.
\end{aligned}
}
\tag{11}
$$

The circles \(R\) in this formula are still physical auxiliary variables coupled to every other slot. They are not scalar factors or replaced source values.

To verify the coefficient, start with the exact two-layer base formula

$$
\frac{\beta_{\rm cyc}^k-B^k}{k!}
=
\sum_{\substack{m,j\ge1,\ l\ge0\\m+j+l=k}}
\frac{(-1)^j}{m!j!l!}\rho^m I_X^j p^l
\tag{12}
$$

in its full-period sense. Move the remaining \(p\)-block inward to \(b\), retaining all extra central captures. At a fixed total central occupancy \(h\ge1\), the coefficient is

$$
\sum_{j=1}^h
\frac{(-1)^j}{j!(h-j)!}
=-\frac1{h!}.
\tag{13}
$$

Thus (12) becomes the whole nonempty central family with common sign minus and normalization \(\rho^m I_X^h b^{k-m-h}/(m!h!(k-m-h)!)\).

Apply the complete inward-provider reduction to the remaining \(b\)-slots. A branch with \(d\) further captured slots has the complete attached coefficient \(\mathsf F_d\) and \(k-m-h-d\) broad free slots on \(R\). Group by the total captured degree \(c=h+d\). The factorial of the broad free block is exactly \((k-m-c)!\), and the sum over \(h\ge1\) is (7). This proves (11), including the single minus sign and every factorial.

No additional factor \(c!\), binomial assignment, or scalar normalization occurs in (11). The original \(c(t,u)^N\), if present in the physical normalization, remains outside the identity unchanged.

For \(k=2\), equation (11) reduces to

$$
\frac{\beta_{\rm cyc}^2-B^2}{2}
=-\rho(p-b)=-\rho I_X
\tag{14}
$$

as a full period, reproducing the sign and normalization of the previously derived two-slot check. The general result is (11), not a fixed-degree classification.

## Common-circle coefficient and source interface

The normalized pure-circle expansion of \(P_d(-q_1,\ldots,-q_d)/d!\) has one coefficient of modulus one for each ordered composition of \(d\), with each occupied circle block carrying its own factorial. There are \(2^{d-1}\) such compositions for \(d\ge1\), and one empty term for \(d=0\).

In (9), retaining \(p^a-b^a\) as one normalized moment-difference operator gives at most \(2^{c-1}\) terms. Expanding that difference into its two circles gives coefficient mass at most \(2^c\). Hence the entire correction in (11), with \(\rho\) kept whole, has normalized-circle coefficient mass bounded by

$$
\boxed{
\sum_{c=1}^{k-1}(k-c)2^c
=2^{k+1}-2k-2.
}
\tag{15}
$$

If the inner moment difference is kept as one operator, the corresponding bound is \(2^k-k-1\). These are coefficient counts, not contour norms.

Every occupied \(q\)-level and the \(R\)-level can now be moved to broad inward radii while preserving their strict ordering and scalar-wall separation. They stay below all scalar images of \(V,X\), and of the common \(p\)- or \(b\)-block. Grouping equal-radius variables then gives ordinary signed common-circle functionals. The rank-proportional annulus allocation of [annular signed block](double-scalar-annular-signed-block.md) applies to these actual circle products in a supplied Banach source norm. The term \(B^k/k!\) can likewise move outward as one common block, since every original forward pole is below \(B\).

After these broad operations, the remaining inner interface has the explicit form

$$
\mathcal M_a(p;V,X)[G]-\mathcal M_a(b;V,X)[G],
\tag{16}
$$

where

$$
\mathcal M_a(C;V,X)[G]
=\frac1{a!}
\int_{C^a}
\prod_{u<u'}Q(u/u')
\prod_{u,i}Q(u/v_i)
\prod_{u,x\in X}Q(u/x)
G(V;X,U)\,d\mu(U).
\tag{17}
$$

The notation \(u<u'\) in the pair product denotes unordered pairs of auxiliary labels. The inherited function \(G\) is obtained by the signed broad-circle operations on the full source and all their cross interactions. Use identical broad contours for the two terms of each \(p^a-b^a\) pair; then \(G\) is one holomorphic family in \(U\) throughout the central slab. None of the factors displayed in (17) is divided out or replaced by an absolute bound. Fixed radial clearance of the broad circles gives the required holomorphy of \(G\) in a neighborhood of the remaining physical slots, subject to the original source domain.

The whole positive primitive \(\rho^m/m!\) still acts on (16). Before that joint operation, the raw one-variable return pool has \(2m\) providers. After the actual positive capture and original-root zero cancellation, the complete central capacity is \(j\le m\). Thus the determinant interface is the original mixed inner moment difference with an \(O(m)\) return pool, independent of the total former layer degree \(c\). All later negative layers have already been removed by (11).

This specifies a reduced norm problem. It does not infer a physical bound for (16) merely from broad-circle holomorphy or the coefficient count (15).

## Angular completion and original mark

All identities above concern complete closed auxiliary currents. Any angular subdivision used to construct the layer periods must first include the adjacent cut faces and the mutual scalar-tube corrections that restore those currents. The shared angular faces cancel for the same full density before replacing the layers by the circle expression (9). No sectorwise norm or omission of a connector is justified by the resummation.

The original-root coordinates never move. Their Fourier character, trace normalization, endpoint faces, and old marked-prefactor currents remain exactly the original ones. Every auxiliary slot remains in the original full-\(N\) source and collective insertion, even when its contour changes from a capture period to an ordinary circle.

The result applies to the root-only initial seed and to the whole central-degree family with the coefficients in (12). Additional fixed seed poles require an augmented pool and a new check of (10). The established conclusion is the concrete common-circle equality (11), its source-retaining interface (16)–(17), and elimination of every narrow central and negative-layer contour from that completed family.
