# Derived Hecke recurrence for the cutoff Procesi kernel

The finite-cutoff Procesi kernel has an exact recurrence through the derived double nested Hilbert scheme. It reduces each Procesi factor from bath degree $n$ to $n-1$, preserves the output polynomial Koszul complex, and adds one relative line Koszul condition for containment in $y^N=0$. The resulting line factor has coefficient norm at most $(1+T)/(1-H)$ at every allowed fixed-point transition. The remaining paired Hecke pushforward is not bounded here.

This is a recurrence for the complete restricted bimodule, not a replacement of its derived fiber by an ordinary quotient. The source-degree-one induction–restriction trace follows directly. For larger source representations the remaining symmetric-group projectors must also be retained. The deductions below await independent review.

## Nested correspondence

Use $H_n=\operatorname{Hilb}^n(\mathbb A^2)$, with coordinate-function weights $(h,t^{-1})$, and the Procesi and tautological bundles $\mathscr P_n,\mathscr B_n$ from [the complete cofactor trace](corner-cofactor-procesi-trace.md). The gauge cutoff is $N$; the independent bath degree is $n$.

Let $Y_n=H_{n,n-1}$ parametrize ideals $I\subset I'$ with quotient lengths $n,n-1$. Write

\[
a:Y_n\longrightarrow H_n,
\qquad
b=(b_0,z):Y_n\longrightarrow H_{n-1}\times\mathbb A^2,
\]

where $z$ is the support of $I'/I$. There is a tautological exact sequence

\[
0\longrightarrow\mathscr L_n
\longrightarrow a^*\mathscr B_n
\longrightarrow b_0^*\mathscr B_{n-1}
\longrightarrow0,
\qquad
(\mathscr L_n)_{(I,I')}=I'/I.
\tag{1}
\]

Put $G_n=\mathfrak S_n$ and $S_n=\mathbb C[x_1,y_1,\ldots,x_n,y_n]$. The inductive Procesi identity is

\[
Ra_*Lb^*(\mathscr P_{n-1}\boxtimes\mathcal O_{\mathbb A^2})
\simeq\operatorname{Res}^{G_n}_{G_{n-1}}\mathscr P_n.
\tag{2}
\]

It is $S_n\rtimes G_{n-1}$-linear: the last two polynomial variables act through the point $z$. The derived identity and its polynomial linearity are [Losev, equation (1.3), Theorem 1.2, and the convention following equation (1.1)](https://arxiv.org/html/1901.05862#S1.SS4). In particular, (2) retains the higher direct images in the construction rather than asserting an equality only on the distinct-point locus.

## Relative line cutoff

Write $Z_{N,j}\subset H_j$ for the regular zero scheme of the universal section

\[
s_{N,j}:\mathcal O\longrightarrow t^N\mathscr B_j,
\qquad s_{N,j}=[y^N].
\]

Form the two derived pullbacks

\[
\mathfrak Y^-_{N,n}
=Y_n\times^{\mathbf L}_{H_{n-1}}Z_{N,n-1},
\qquad
\mathfrak Y^+_{N,n}
=Y_n\times^{\mathbf L}_{H_n}Z_{N,n}.
\tag{3}
\]

The projection of $a^*s_{N,n}$ under (1) is $b_0^*s_{N,n-1}$. On its derived zero locus $\mathfrak Y^-_{N,n}$, the remaining component is a derived section

\[
\sigma_{N,n}:\mathcal O_{\mathfrak Y^-_{N,n}}
\longrightarrow t^N\mathscr L_n|_{\mathfrak Y^-_{N,n}}.
\]

There is an exact factorization

\[
\boxed{
\mathfrak Y^+_{N,n}
\simeq Z^{\mathbf L}(\sigma_{N,n};\mathfrak Y^-_{N,n}).
}
\tag{4}
\]

To verify (4), split (1) locally. The Koszul complex of $a^*s_{N,n}$ becomes the Koszul complex of its quotient section tensored with the one-generator Koszul complex of its line component. Changing the local splitting changes the line component by a multiple of the quotient section; that multiple is null-homotopic in the quotient-section Koszul complex. These identifications glue as derived zero loci. Equivalently, (4) is the iterated derived-fiber description for the surjection of vector bundles in (1).

On the classical truncation of $\mathfrak Y^-_{N,n}$, one has $y^N\in I'$, and the remaining section is exactly

\[
\sigma_{N,n}(I,I')=[y^N]\in I'/I.
\tag{5}
\]

Its vanishing says $y^N\in I$. Thus (4) keeps the extension condition on the new length-one quotient; it does not replace it by evaluation of $y^N$ at the support point alone. Both derived pullbacks in (3) remain present.

## Complete double-Hecke recurrence

Let

\[
W_n=Y_n\times^{\mathbf L}_{H_n}Y_n,
\qquad
p_1,p_2:W_n\longrightarrow Y_n,
\qquad
\pi=ap_1=ap_2.
\tag{6}
\]

The use of the derived fiber product records the nontransverse intersection of the two nested correspondences. Set $b_i=bp_i$, and define

\[
\mathfrak W_{N,n}
=W_n\times^{\mathbf L}_{H_n}Z_{N,n}.
\tag{7}
\]

The recurrence will use the output Koszul complex

\[
\mathscr D_j
=K(x_1,y_1,\ldots,x_j,y_j;\mathscr P_j),
\qquad \mathscr D_0=\mathcal O.
\tag{8}
\]

The coordinate actions in (8) are the output $S_j$-actions on the Procesi bundle. Write $K_{\mathrm{pt}}=K(x,y;\mathcal O_{\mathbb A^2})$. On $W_n$, define

\[
\mathscr A_n
=Lb_1^*(\mathscr D_{n-1}\boxtimes K_{\mathrm{pt}}),
\qquad
\mathscr F_n
=Lb_2^*(\mathscr P_{n-1}\boxtimes\mathcal O_{\mathbb A^2}).
\tag{9}
\]

Let $c_N=ht^{N-1}$. For the complete bimodule construction in equation (9) of the cofactor trace note, choose the completed complex
\[
\mathbf E_{N,n}
=K(s_{N,n})^\vee\otimes
\operatorname{Sym}^{\bullet}(c_N\mathscr B_n).
\]
Its Euler class is exactly $E_{N,n}$. The following isomorphism concerns this chosen regular-section model; it does not assert a quasi-isomorphism with every other complex having the same rational K-class. Then, coefficientwise in the symmetric-power grading,

\[
\boxed{
\begin{aligned}
\operatorname{Res}^{G_n\times G_n}_{G_{n-1}\times G_{n-1}}
\mathfrak C_{E_{N,n},n}
\simeq{}&
t^{Nn}\operatorname{sgn}_{\mathrm{right}}[-n]\otimes
R\Gamma\left(
\mathfrak W_{N,n},
\mathscr A_n\otimes^{\mathbf L}\mathscr F_n
\otimes
\operatorname{Sym}^{\bullet}(c_N\pi^*\mathscr B_n)
\right).
\end{aligned}
}
\tag{10}
\]

All objects from $W_n$ on the right are derived-restricted to $\mathfrak W_{N,n}$. The sign is the restriction of the right $G_n$-sign representation. Formula (10) is a statement of complexes with the two remaining $G_{n-1}$ actions, before their Euler character or any absolute coefficient estimate.

Here is the proof. The regular-section identity and Procesi duality in the cofactor trace note give

\[
\mathscr P_n\otimes E_{N,n}\otimes\mathscr P_n^*
\simeq
t^{Nn}\operatorname{sgn}_{\mathrm{right}}[-n]\otimes
\mathscr P_n\otimes\mathscr P_n\otimes
i_*\operatorname{Sym}^{\bullet}(c_N\mathscr B_n|_{Z_{N,n}}),
\tag{11}
\]

in the chosen completed derived model of $E_{N,n}$. Apply (2) to both Procesi factors. Derived base change and the projection formula give

\[
(Ra_*F)\otimes^{\mathbf L}(Ra_*F)
\simeq R\pi_*(Lp_1^*F\otimes^{\mathbf L}Lp_2^*F),
\qquad
F=Lb^*(\mathscr P_{n-1}\boxtimes\mathcal O).
\tag{12}
\]

Pulling the last factor of (11) into (12) gives (7). Finally, the output polynomial ring splits as

\[
S_n=S_{n-1}\otimes\mathbb C[x_n,y_n].
\]

Its Koszul resolution therefore splits into the previous output Koszul complex and the two-generator complex at the added point. Polynomial linearity in (2) identifies their pullback with $\mathscr A_n$. This proves (10). In particular, the new-point Koszul complex and all previous output Tor remain in the recurrence.

Equation (4), pulled back through $p_1$, gives a further description of the support in (10): start with

\[
W_n\times^{\mathbf L}_{H_{n-1},\,b_{0,1}}Z_{N,n-1}
\]

and impose the one-generator Koszul complex of $\sigma_{N,n}$. The symmetric algebra in (10) has the natural filtration induced by (1), with associated graded

\[
\operatorname{Sym}^{\bullet}(c_N\mathscr L_{n,1})
\otimes
\operatorname{Sym}^{\bullet}(c_Nb_{0,1}^*\mathscr B_{n-1}).
\tag{13}
\]

Equation (13) is a filtered description; no splitting of the tautological extension is required or asserted.

## Euler intertwining relation

There is also a concise operator form at the level of completed equivariant K-theory. Define the geometric Hecke operator

\[
\mathsf e_n^{f}(V)
=Ra_*\left(f(\mathscr L_n)\otimes^{\mathbf L}Lb_0^*V\right),
\qquad
\mathsf e_n=\mathsf e_n^1.
\]

Multiplicativity of lambda-classes in (1) gives

\[
a^*E_{N,n}
=b_0^*E_{N,n-1}\,
f_N(\mathscr L_n),
\qquad
f_N(L)=\frac{1-t^NL}{1-ht^{N-1}L}.
\tag{14}
\]

Consequently

\[
\boxed{
M_{E_{N,n}}\,\mathsf e_n
=\mathsf e_n^{f_N}\,M_{E_{N,n-1}}.
}
\tag{15}
\]

This is an identity for the geometric Hecke operators just defined. It does not identify them with unweighted Hall multiplication without an additional normalization calculation. Formula (10), rather than (15) alone, retains the output derived fiber.

The denominator can be cleared before making any inversion. Put $\mathsf e_{n,k}=\mathsf e_n^{L^k}$. Equation (14) also gives the exact relation

\[
\boxed{
M_{E_{N,n}}\mathsf e_{n,0}
-\mathsf e_{n,0}M_{E_{N,n-1}}
=t^{N-1}\left(
hM_{E_{N,n}}\mathsf e_{n,1}
-t\mathsf e_{n,1}M_{E_{N,n-1}}
\right).
}
\tag{15a}
\]

For the formal Hecke current $\mathsf e_n(z)=\sum_{k\in\mathbb Z}\mathsf e_{n,k}z^{-k}$, whose fixed-point edges are supported at $z=L$, this is equivalently the coefficient relation in

\[
(1-ht^{N-1}z)M_{E_{N,n}}\mathsf e_n(z)
=(1-t^Nz)\mathsf e_n(z)M_{E_{N,n-1}}.
\tag{15b}
\]

These identities do not divide by a cutoff operator. Thus a transition creating row $N+1$ is retained with its vanishing numerator rather than removed by an invalid inverse.

For a fixed-point transition adding a box $(i,j)$ in an allowed row $i\le N$, the quotient line has character

\[
L=h^{j-1}t^{1-i},
\qquad
f_N(L)
=\frac{1-h^{j-1}t^{N-i+1}}{1-h^jt^{N-i}}.
\]

At strict radii $0\le H,T<1$, its joint coefficient norm satisfies

\[
\boxed{
\|f_N(L)\|_{H,T}
\le\frac{1+H^{j-1}T^{N-i+1}}{1-H^jT^{N-i}}
\le\frac{1+T}{1-H}.
}
\tag{16}
\]

The first box in row $N+1$ instead makes the numerator identically zero, implementing the cutoff. The bound (16) is only the line contribution; the normal weights and derived pushforward in the paired correspondence (6) have not been estimated.

## Source and quantitative scope

For source degree one, the Hall source bimodule is, up to the already specified scalar source coefficient,

\[
\mathbb C G_n\otimes_{\mathbb C G_{n-1}}\mathbb C G_n.
\]

Its trace against a bimodule $C$ equals the Euler character of the diagonal $G_{n-1}$-invariants of $\operatorname{Res}_{G_{n-1}\times G_{n-1}}C$. Thus (10) gives the complete degree-one source pairing with every output Tor term included.

For a general degree-$d$ source, the trace uses restriction to $G_{n-d}\times G_d$ and the two prescribed $G_d$ projectors. Iterated use of (2) is compatible with that restriction after retaining the transported block-permutation actions. A one-point restriction by itself does not determine those projectors, so they cannot be replaced by multiplicities of ordered flags or discarded from (10).

The explicit remaining paired kernel is the derived double-Hecke space $W_n$, together with the relative line Koszul condition (4), the filtered symmetric algebra (13), and the output complex (9). This is the new exact connection. Neither its pushforward norm nor a bound for the full mixed source matrix is proved here; the pointwise factor (16) does not supply either estimate.
