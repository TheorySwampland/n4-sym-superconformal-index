# Canonical extension and uniqueness of the soft connection

Date: 2026-10-20. For fixed distinct poles, the full marked monodromy character of the soft four-cusp family determines its nonzero parameter \(h\). The argument uses the nilpotent canonical extension on the trivial bundle, including its ordinary point at infinity. Equal local exponents do not leave an additional logarithmic gauge freedom. An infinitesimal extension of the argument shows that each prescribed irreducible character is attained only at isolated \((q,h)\) in this family. These are uniqueness and transversality statements, not an additional exclusion of the two remaining higher-sheet targets.

## Family and local extension

Let \(q\notin\{0,1,-1\}\), \(h\ne0\), and write

$$
\frac{dY}{du}=A(u;q,h)Y,\qquad
A=F_1E_{12}+hF_2E_{21},
$$
$$
F_1=\frac1{u-1}-\frac1{u+q},\qquad
F_2=\frac1{u-q}-\frac1{u+1}.
\tag{1}
$$

The residues at \((-1,-q,q,1)\) are

$$
(-hE_{21},-E_{12},hE_{21},E_{12}).
\tag{2}
$$

Every residue is nonzero nilpotent, and \(A=O(u^{-2})\) at infinity. Thus (1) defines a logarithmic connection on \(\mathcal O_{\mathbb P^1}^{\oplus2}\) with four poles and an ordinary infinity.

The general statement behind the proof is Deligne's nilpotent canonical extension: logarithmic extensions with nilpotent residues are unique, and horizontal morphisms extend across the boundary. This is Proposition II.5.2, especially its functorial assertion (d), in [Deligne, *Équations différentielles à points singuliers réguliers*, pp. 91–94](https://publications.ias.edu/sites/default/files/Number9.pdf#page=94). The following rank-two proof spells out the facts needed here.

At a pole, put \(t=u-p\) and write \(A=R/t+B(t)\), where \(B\) is holomorphic and \(R^2=0\). There is a holomorphic invertible matrix \(H(t)\), \(H(0)=I\), such that a local fundamental matrix is

$$
Y(t)=H(t)t^R,\qquad
t^R=I+R\log t.
\tag{3}
$$

Indeed, inserting \(H=I+\sum_{n\ge1}H_nt^n\) gives

$$
(nI-\operatorname{ad}_R)H_n
=\sum_{j=0}^{n-1}B_jH_{n-1-j}.
\tag{4}
$$

The operator \(\operatorname{ad}_R\) is nilpotent, so every operator on the left is invertible for \(n\ge1\). The inverses are finite sums of powers of \(\operatorname{ad}_R/n\), with norm \(O(1/n)\). The usual convergent majorant for analytic \(B\) therefore proves convergence of this uniquely determined series on a smaller disk. The coincident exponent zero causes the explicit logarithm in \(t^R\), but no obstruction to the analytic factor \(H\).

Now consider a horizontal isomorphism between two such punctured-disk connections. In the frames (3), it has the form

$$
G(t)=H_2(t)t^{R_2}C\,t^{-R_1}H_1(t)^{-1}.
\tag{5}
$$

Its single-valuedness says

$$
e^{2\pi iR_2}C=C e^{2\pi iR_1}.
$$

Since \(R_i^2=0\), this is exactly \(R_2C=CR_1\). Hence

$$
G(t)=H_2(t)C H_1(t)^{-1},
\tag{6}
$$

which is holomorphic and invertible through \(t=0\). No integer shift of an exponent is allowed: both extensions already have the chosen eigenvalue zero.

The same local form shows that a horizontal section fixed by the local monodromy is analytic at the pole. If it is written \(H(t)t^Rv\), monodromy invariance gives \(Rv=0\), so it reduces to \(H(t)v\). Since \(R\ne0\), the local fixed line and the analytic horizontal line are each one-dimensional.

## Irreducibility

The monodromy representation of (1) is irreducible for every \(h\ne0\).

Suppose it preserved a line. Each peripheral matrix is unipotent, so it acts as the identity on that line. The peripheral loops generate the fundamental group, and the line therefore supplies a nonzero single-valued horizontal column \(f(u)\). The local argument above extends \(f\) holomorphically over all four poles. It also extends over infinity, which is ordinary.

Each component of \(f\) is consequently a holomorphic function on \(\mathbb P^1\), hence constant. Taking residues in \(Af=0\) at \(u=1\) and \(u=q\) gives

$$
E_{12}f=0,\qquad hE_{21}f=0.
$$

Their kernels have zero intersection when \(h\ne0\), a contradiction.

This observation justifies passing from a full marked trace character to the monodromy representation up to conjugation. One can see this without an invariant-theory theorem. Irreducibility supplies two peripheral unipotents with distinct fixed lines. After conjugation they are \(I+E_{12}\) and \(I+sE_{21}\), with \(s\ne0\). Their product trace fixes \(s\), and the four traces against \(I\), \(I+E_{12}\), \(I+sE_{21}\), and their product recover the four entries of every other matrix. Thus equal full characters imply simultaneous conjugacy.

For the target characters, the three coordinates already used in [the sheet calculation](complex-gap-sheet-braid.md) suffice. Indeed, take

$$
x=\operatorname{tr}(AB),\qquad
y=\operatorname{tr}(BC),\qquad
z=\operatorname{tr}(AC),
$$

where \(DCBA=I\) in the upper-stem, value-space convention of [the real marking calculation](complex-gap-real-marking.md), and each peripheral trace is two. The central product in this convention is \(P=CB\), whose trace is still \(y\). Whenever \(y\ne2\), set \(s=y-2\) and normalize

$$
B=I+E_{12},\qquad C=I+sE_{21}.
$$

Then \(A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\) is recovered from

$$
c=x-2,\qquad b=\frac{z-2}{s},\qquad
d=-\frac{x+z-4}{s},\qquad a=2-d.
\tag{7}
$$

The equation for \(d\) uses \(\operatorname{tr}(CBA)=\operatorname{tr}(D^{-1})=2\). The determinant-one condition is the Fricke relation. Formula (7) also gives a holomorphic local representative for the character near each of the three targets, whose central trace is \(y=1\).

## Fixed-pole uniqueness

**Proposition.** Fix \(q\notin\{0,1,-1\}\) and a marking. If (1) at \(h_1,h_2\ne0\) has the same full marked character, then \(h_1=h_2\).

By irreducibility, choose a simultaneous monodromy conjugacy and use it to match fundamental matrices. Their quotient is a single-valued horizontal isomorphism \(G(u)\). Equations (5)–(6) extend \(G\) and \(G^{-1}\) holomorphically through the four poles. Both also extend through ordinary infinity. Thus \(G\) is a constant invertible matrix on \(\mathbb P^1\).

The residues at \(u=1\) and \(u=q\) now require

$$
GE_{12}=E_{12}G,\qquad
G h_1E_{21}=h_2E_{21}G.
\tag{8}
$$

The first equation gives

$$
G=\begin{pmatrix}a&b\\0&a\end{pmatrix},
\qquad a\ne0.
$$

The second forces \(b=0\) and \(h_1=h_2\). In fact the intertwining gauge is scalar.

The proposition is global in \(h\), but it compares only the same marked character at the same pole configuration. It does not assert injectivity after braiding the peripheral generators or after changing \(q\). It also concerns \(h=g^2\), not the sign of \(g\).

## Infinitesimal isolation

There is a stronger local consequence when both \(q\) and \(h\) vary with a continued marking. At any of the three target characters, the character map \((q,h)\mapsto(x,y,z)\) has injective differential. Since the target Fricke surface is smooth and two-dimensional there, it is a local holomorphic isomorphism.

To prove this, take an infinitesimal variation \((\delta q,\delta h)\) whose character differential vanishes. Formula (7) allows a simultaneous infinitesimal conjugation after which all four monodromy matrices have zero variation. If \(Y\) is a fundamental matrix in that normalization, then

$$
B(u)=\delta Y(u)\,Y(u)^{-1}
$$

is single-valued. Near a moving pole \(p\), the same canonical local factorization can be chosen with constant local monodromy through first order. Differentiating \(H(u)(u-p)^R\) in this normalization shows that \(B\) is meromorphic there, with principal part \(-\delta p\,R/(u-p)\). The remaining term is holomorphic. At infinity, \(B\) is holomorphic because infinity remains ordinary.

The pole motion is \(\delta(-q)=-\delta q\), \(\delta q=\delta q\), with the outer poles fixed. Consequently

$$
B(u)
=-\delta q\left(\frac{E_{12}}{u+q}
+\frac{hE_{21}}{u-q}\right)+C_0,
\tag{9}
$$

where \(C_0\) is constant. Its scalar part is irrelevant; write

$$
C_0=\begin{pmatrix}c&a\\b&-c\end{pmatrix}
\quad\text{modulo scalar matrices}.
$$

The infinitesimal flatness equation is

$$
\delta A-B'+[A,B]=0.
\tag{10}
$$

The double poles in \(\delta A-B'\) cancel. The upper-right entry of (10) is \(-2cF_1=0\), so \(c=0\). The lower-left entry then gives \(\delta h=0\). The diagonal entry reduces to

$$
bF_1-ahF_2
=\frac{2h(1+q)\delta q}
{(u^2-q^2)(u^2-1)}.
$$

Equivalently,

$$
b(u-q)(u+1)-ah(u-1)(u+q)=2h\delta q.
\tag{11}
$$

Its quadratic and linear coefficients give

$$
b-ah=0,\qquad (1-q)(b+ah)=0.
$$

As \(q\ne1\) and \(h\ne0\), one obtains \(a=b=0\), and (11) then forces \(\delta q=0\). Thus the character differential has trivial kernel.

It follows that each target can occur only at isolated points \((q,h)\) away from the collisions and \(h=0\). This does not prove that there are finitely many such points globally: a sequence can escape through \(h\to\infty\) or approach an excluded boundary. Nor does it remove the doubled zero inherent in some squared trace descriptions. For example, at \((3,1,3)\), the differentials of \(y-1\) and \(x+z-6\) are dependent on the Fricke surface; suitable unsquared determinant coordinates remain necessary.

## Higher-sheet consequence and limit

The remaining targets in the reference marking are

$$
\chi_1=(3,1,3),\qquad
\chi_2=(3,1,2).
\tag{12}
$$

For each fixed \(q\), each target has at most one nonzero \(h\). If both are attained, their parameters are distinct. In the principal domain \(0<|q|<1\), \(-\pi<\arg q<\pi\), the existing coercivity theorem excludes the third target \((2,1,3)\), leaving at most these two values at that fixed \(q\).

For real \(0<q<1\), coefficient conjugation must be accompanied by the action of reflection on the marking. The [marked reflection calculation](complex-gap-real-marking.md) establishes the action

$$
(x,y,z)\longmapsto
\bigl(\overline x,\overline y,
8-\overline x\,\overline y-\overline z\bigr),
\tag{13}
$$

which exchanges \(\chi_1\) and \(\chi_2\). Therefore existence of one target implies existence of the other at the same \(q\), and their unique parameters satisfy

$$
h_2=\overline{h_1},\qquad h_1\notin\mathbb R.
\tag{14}
$$

The last inequality follows because the two target characters differ. Equation (13) supplies the topological input separately from the uniqueness proof and cannot be replaced by componentwise conjugation. This note does not use (13) to claim a further zero-free region.

In particular, a real target tuple does not by itself force \(h\) to be real when the complex conjugation of the punctured sphere changes its peripheral marking. The canonical-extension argument removes ambiguity inside one marked representation; it does not identify the two distinct higher-sheet representations. Additional spectral information or a global obstruction is still needed to exclude them.
