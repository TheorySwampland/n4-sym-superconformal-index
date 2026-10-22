# Derived Procesi trace for the baseline cofactor

The complete baseline cofactor matrix in [the thermal expansion](corner-thermal-skew-cofactor-bound.md) is a mixed Wilson-line index. Its exact Macdonald expansion can be transferred to a derived Procesi bimodule without replacing a commuting scheme by an ordinary Hilbert-scheme resolution. The resulting source insertion is an induction–restriction operator, not multiplication by a guessed tautological endomorphism character.

The cutoff also has a global regular-section model on the Hilbert scheme of the nonreduced curve \(y^N=0\). This model retains the scheme structure and gives a rank-\(N\) lattice description. The source part has a polynomial per-degree coefficient-norm bound along the prescribed corner approach. The remaining quantity is a complete Euler pairing with the finite-cutoff Procesi bimodule. No bound for that pairing, and hence no proof of the baseline estimate, is obtained here. The deductions await independent review.

## Exact Macdonald trace

Initially regard \(h,t,u\) as independent formal parameters; the physical substitution is \(h=tuw\). Put

\[
f_m^0=1-\frac{(1-t^m)(1-u^m)}{1-h^m},
\qquad
\mathcal B_{N;\alpha\beta}
=\int_{U(N)}\operatorname{Exp}[f^0ZZ^{-1}]
s_\alpha[Z]s_\beta[Z^{-1}]\,dZ,
\quad |\alpha|=|\beta|=d.
\tag{1}
\]

This is precisely [Hatsuda, equation (51)](https://arxiv.org/html/2503.03952#S2.SS4). Define the stable Macdonald scalar product by

\[
\langle p_\rho,p_\sigma\rangle_{h,t}
=\delta_{\rho\sigma}z_\rho
\prod_{m\in\rho}\frac{1-h^m}{1-t^m},
\qquad
\langle P_\lambda,P_\lambda\rangle_{h,t}=b_\lambda^{-1}.
\]

Let

\[
\begin{aligned}
H_N(h,t)&=\frac{(h;h)_\infty}
{(t;t)_N(t^Nh;h)_\infty},\\
R_{N,\mu}(h,t)&=
\prod_{i=1}^{\ell(\mu)}
\frac{(t^{N-i+1};h)_{\mu_i}}
{(t^{N-i}h;h)_{\mu_i}}
\quad(\ell(\mu)\le N),\\
R_{N,\mu}&=0\quad(\ell(\mu)>N),
\qquad
\mathsf R_NP_\mu=R_{N,\mu}P_\mu.
\end{aligned}
\tag{2}
\]

Write \(a^\mu_{\alpha\lambda}=[P_\mu](s_\alpha P_\lambda)\). The Cauchy expansion followed by finite-variable Macdonald orthogonality gives

\[
\boxed{
\mathcal B_{N;\alpha\beta}
=H_N\sum_{\lambda,\mu}
u^{|\lambda|}
a^\mu_{\alpha\lambda}a^\mu_{\beta\lambda}
\frac{b_\lambda}{b_\mu}R_{N,\mu}
=H_N\operatorname{Tr}_{\Lambda}
\bigl(u^D M_{s_\beta}^{\dagger}\mathsf R_N M_{s_\alpha}\bigr).
}
\tag{3}
\]

Here \(\dagger\) is the bilinear \((h,t)\)-Macdonald adjoint. The normalization follows directly from [Hatsuda, equations (20)–(24)](https://arxiv.org/html/2503.03952#S2.SS2): the finite-variable norm is \(b_\mu^{-1}R_{N,\mu}\) times the common factor producing \(H_N\). Although the paper displays the Pieri sum explicitly for equal column insertions, the same Cauchy and orthogonality calculation proves (3) for every mixed pair.

The sum may use all partitions: multiplication by a symmetric function preserves the kernel of specialization to \(N\) variables, so a term with \(\ell(\lambda)>N\) cannot reach a surviving \(\mu\). Each coefficient of the independent bath variable \(u\) is a finite-dimensional trace. No positivity assumption is used.

## Hall transfer and the genuine geometric cutoff

Let \(\mathsf U\) be the degree-preserving plethystic map

\[
\mathsf U(p_m)=\frac{p_m}{1-t^m}.
\]

The integral-form definition gives
\(\widetilde H_\mu[X;h,t^{-1}]
=t^{-n(\mu)}J_\mu[X/(1-t);h,t]\).
Thus \(\mathsf UP_\mu(h,t)\) is a nonzero scalar multiple of the modified Macdonald polynomial with parameters \((h,t^{-1})\).

For every \(m\),

\[
\mathsf U M_{p_m}\mathsf U^{-1}
=\frac{M_{p_m}}{1-t^m},
\qquad
\mathsf U M_{p_m}^{\dagger}\mathsf U^{-1}
=m(1-h^m)\partial_{p_m}.
\tag{4}
\]

Set

\[
A_\alpha[X]=s_\alpha\!\left[\frac X{1-t}\right],
\qquad
B_\beta[X]=s_\beta[(1-h)X],
\tag{5}
\]

and let \(\perp\) denote the ordinary Hall adjoint, fixing the coefficient field \(\mathbb Q(h,t)\). Equation (3) becomes

\[
\frac{\mathcal B_{N;\alpha\beta}}{H_N}
=\sum_{n\ge d}u^{n-d}
\operatorname{Tr}_{\Lambda_n}
\left(\Delta_{E_N}M_{A_\alpha}B_\beta^\perp\right).
\tag{6}
\]

The cyclic trace identity used here is between the finite spaces \(\Lambda_{n-d}\) and \(\Lambda_n\).

The geometric class in (6) is explicit. On \(\operatorname{Hilb}^n(\mathbb A^2)\), give the coordinate functions weights \((h,t^{-1})\), and let \(\mathscr B_n\) be the tautological bundle. Its fixed-point alphabet is

\[
\mathscr B_\mu=\sum_{(i,j)\in\mu}h^{j-1}t^{1-i}.
\]

In localized equivariant K-theory, put

\[
\boxed{
E_{N,n}
=\frac{\lambda_{-t^N}(\mathscr B_n)}
{\lambda_{-ht^{N-1}}(\mathscr B_n)}.
}
\tag{7}
\]

Its restriction at \(\mu\) equals the product in (2). If \(\ell(\mu)>N\), the cell \((N+1,1)\) makes the numerator identically zero; its denominator is generically invertible. Thus (7) implements the actual finite cutoff.

There is also a derived construction of the whole ratio. The multiplication-by-\(xy\) complex

\[
\mathscr K_n=[(h/t)\mathscr B_n\xrightarrow{m_{xy}}\mathscr B_n]
\]

has

\[
\sum_{r\ge0}(-\xi)^r[\mathbb L\Lambda^r\mathscr K_n]
=\frac{\lambda_{-\xi}(\mathscr B_n)}
{\lambda_{-(h/t)\xi}(\mathscr B_n)}.
\tag{8}
\]

First use (8) as a formal series in \(\xi\), retaining its differential; then take its rational K-class and specialize \(\xi=t^N\). This order does not assert convergence of an exterior-power series in a chamber where the second surface weight is \(t^{-1}\).

## Regular section on the nonreduced curve

There is a second, finite Koszul model of the specialized numerator, with an exact global support description. The universal image of \(y^N\) defines an equivariant section

\[
s_N:\mathcal O\longrightarrow t^N\mathscr B_n,
\qquad
Z_{N,n}=Z(s_N)
=\operatorname{Hilb}^n\!\left(\operatorname{Spec}\frac{\mathbb C[x,y]}{(y^N)}\right).
\tag{8a}
\]

The character twist follows because the coordinate function \(y^N\) has weight \(t^{-N}\). Let \(i:Z_{N,n}\hookrightarrow\operatorname{Hilb}^n\), and let \(K(s_N)\) be the Koszul complex with degree-\(-j\) term \(t^{-Nj}\Lambda^j\mathscr B_n^*\).

The section is regular. Here is the dimension argument. Every closed point of \(Z_{N,n}\) lies over a cycle on the \(x\)-axis. Over a cycle with \(\ell\) distinct points and multiplicities \(n_1,\ldots,n_\ell\), the Hilbert–Chow fiber is a product of punctual Hilbert schemes of dimensions \(n_j-1\); the base stratum has dimension \(\ell\). Hence the entire inverse image of \(\operatorname{Sym}^n\mathbb A^1\) has dimension at most \(n\). Conversely, the zero locus of a rank-\(n\) section in the smooth \(2n\)-dimensional Hilbert scheme has every component of dimension at least \(n\). The components of \(Z_{N,n}\) therefore have exactly codimension \(n\). In a regular local ring, an ideal generated by \(n\) elements of height \(n\) is a complete intersection, so the components of the section form a regular sequence. The punctual dimension input and the dimension conclusion for arbitrary nonreduced plane curves are also recorded in [Luan, Theorems 3.8 and 1.1](https://arxiv.org/pdf/2210.01170).

Consequently, without discarding any nilpotent structure,

\[
K(s_N)\simeq i_*\mathcal O_{Z_{N,n}},
\qquad
K(s_N)^\vee
\simeq i_*\bigl(t^{Nn}\det\mathscr B_n|_{Z_{N,n}}\bigr)[-n].
\tag{8b}
\]

The Euler class of the dual Koszul complex is \(\lambda_{-t^N}(\mathscr B_n)\), exactly the numerator of (7). Therefore

\[
\boxed{
E_{N,n}
=(-1)^n t^{Nn}
\left[i_*\left(\left.
\det\mathscr B_n\otimes
\operatorname{Sym}^{\bullet}(ht^{N-1}\mathscr B_n)
\right|_{Z_{N,n}}\right)\right].
}
\tag{8c}
\]

The symmetric algebra is interpreted with its completed grading, or as the rational lambda-class of (7). Equation (8c) is derived from a regular section on the Hilbert scheme itself. It does not identify a matrix commuting Koszul complex with an ordinary Hilbert-scheme resolution.

This support has an exact native-rank description. Write

\[
\mathbb C[x,y]/(y^N)
\cong\mathbb C[x]^N,
\qquad
J_N(e_j)=e_{j+1},\quad J_N(e_{N-1})=0.
\]

An ideal of colength \(n\) is precisely a colength-\(n\) \(\mathbb C[x]\)-submodule \(L\subset\mathbb C[x]^N\) satisfying \(J_NL\subset L\). Thus \(Z_{N,n}\) is the closed stability locus in the length-\(n\) Quot scheme of \(\mathcal O_{\mathbb A^1}^{\oplus N}\). The universal kernel \(L\) is a rank-\(N\) bundle on \(\mathbb A^1\times Z_{N,n}\). Its endomorphism bundle has rank \(N^2\); no identification of the source in (12) with its symmetric powers is asserted.

## Derived Euler pairing

Use the Procesi construction and conventions of [the derived Ward-ratio note](ward-procesi.md). For a perfect equivariant complex \(E\) on \(\operatorname{Hilb}^n\), define

\[
\mathfrak C_{E,n}
=\mathbb C\otimes_{S_n}^{\mathbf L}
R\Gamma\bigl(\mathscr P_n\otimes E\otimes\mathscr P_n^*\bigr),
\qquad
S_n=\mathbb C[x_1,y_1,\ldots,x_n,y_n].
\tag{9}
\]

The two polynomial actions in the Procesi transform are distinguished; the tensor product in (9) is on the output side. This finite derived \(\mathfrak S_n\)-bimodule induces the McKay multiplication operator \(\mathcal E_E\). In particular, \(\mathfrak C_{\mathcal O,n}=\mathbb C\mathfrak S_n\), so no extra factorial is present.

The precise relation is

\[
\mathcal E_E=\omega\Delta_E^*\omega,
\tag{10}
\]

where the star is the Hall adjoint; see [Koncki–Zielenkiewicz, Theorem 5.10](https://arxiv.org/html/2407.14293v2#S5.SS2). The usual conjugating involution \(\omega\) may be used: the alternative negative-alphabet convention differs by a scalar on each homogeneous degree and gives the same degree-preserving conjugation.

Taking the transpose inside the finite trace in (6) gives the exact source operator on the McKay side:

\[
\operatorname{Tr}(\Delta_{E_N}M_{A_\alpha}B_\beta^\perp)
=\operatorname{Tr}\left(
\mathcal E_{E_N}
M_{s_{\beta'}[(1-h)X]}
\left(s_{\alpha'}\!\left[\frac X{1-t}\right]\right)^\perp
\right).
\tag{11}
\]

Let \(\mathfrak Q_{n;\alpha\beta}\) be the representation-ring bimodule whose convolution functor is the induction–restriction operator after \(\mathcal E_{E_N}\) in (11). More explicitly, the two degree-\(d\) source representations have Frobenius classes

\[
\operatorname{Frob}\mathbf A_\beta=s_{\beta'}[(1-h)X],
\qquad
\operatorname{Frob}\mathbf B_\alpha=s_{\alpha'}[X/(1-t)].
\]

Restrict a representation from \(\mathfrak S_n\) to \(\mathfrak S_{n-d}\times\mathfrak S_d\), take its \(\mathbf B_\alpha\)-weighted multiplicity on the second factor, tensor with \(\mathbf A_\beta\), and induce back to \(\mathfrak S_n\). Multiplicity here is bilinear over the coefficient ring: dualize only the symmetric-group representation, leaving the formal torus coefficients unchanged. This is precisely Hall adjunction, rather than a torus-character duality.

For any finite bimodule complex \(D\), the Euler characteristic of its diagonal \(\mathfrak S_n\)-invariants is the trace of its action on the representation ring. Applying this fact to the convolution gives

\[
\boxed{
\mathcal B_{N;\alpha\beta}
=H_N\sum_{n\ge d}u^{n-d}
\chi^{\mathrm E}\!\left[
\left(
\mathfrak C_{E_{N,n},n}
\otimes_{\mathbb C\mathfrak S_n}
\mathfrak Q_{n;\alpha\beta}
\right)^{\mathfrak S_n}_{\mathrm{diag}}
\right].
}
\tag{12}
\]

For the rational class \(E_{N,n}\), interpret (12) coefficientwise first through (8)–(9), then by rational specialization as above. It is an equality of Euler classes, not a claim that a localized rational inverse is a finite ordinary bundle. All derived contractions precede the final Euler character.

At \(d=0\), \(\mathfrak Q\) is the regular bimodule and (12) reduces to the known complete baseline partition sum. With the cutoff operator replaced by the identity, (6) gives the stable cofactor covariance \((1-h^m)/((1-t^m)(1-u^m))\). These two identities fix the source and trace normalization.

## Procesi duality and the vanishing input

The perfect antisymmetrizing pairing in [Haiman, equations (44)–(45)](https://arxiv.org/pdf/math/0010246) gives, with natural symmetric-group actions retained,

\[
\mathscr P_n^*
\cong\mathscr P_n\otimes(\det\mathscr B_n)^{-1}
\otimes\operatorname{sgn}_n.
\tag{12a}
\]

The sign is on the symmetric-group action of the dual Procesi factor: the target of the antisymmetrizing pairing is \(\det\mathscr B_n\otimes\operatorname{sgn}_n\). Combining (8b) with (12a) cancels the determinant twist before taking global sections. The object inside (9) is consequently represented, coefficientwise in the symmetric-power grading, by

\[
t^{Nn}i_*\left(
\mathscr P_n\otimes\mathscr P_n\otimes
\operatorname{Sym}^{\bullet}(ht^{N-1}\mathscr B_n)
\big|_{Z_{N,n}}
\right)\otimes\operatorname{sgn}_{\rm right}[-n].
\tag{12b}
\]

The output derived polynomial fiber in (9) is still required.

A relevant theorem is available beyond the usual one-Procesi polygraph vanishing. [Boixeda Alvarez–Losev, Proposition 3.1 and Remark 7.3](https://arxiv.org/pdf/2104.09543) prove the higher-cohomology vanishing for \(\mathscr P_n\otimes\mathscr P_n\) on the full Hilbert scheme and identify its global sections with the double-polygraph module; see also the updated statement in [Carlsson–Mellit, Section 5, Conjecture 5.8](https://www.cambridge.org/core/journals/compositio-mathematica/article/combinatorial-formula-for-the-nabla-operator/8023F22A6DB309AE15204C4359D306F4). The double-polygraph module is the image of

\[
\mathbb C[x,y,z,v]\longrightarrow
\mathbb C[x,y]\cdot\mathfrak S_n,
\qquad
g\longmapsto
\sum_{\sigma\in\mathfrak S_n}
g(x,y,\sigma x,\sigma y)\,\sigma.
\tag{12c}
\]

This theorem alone does not cover the additional symmetric powers in (12b), restriction to \(Z_{N,n}\), or the output derived fiber. Those operations remain in the exact model. In particular, no positivity or ordinary-quotient substitution for their complete Euler pairing has been used.

## Polynomial source cost

The source operator in (11) has a simple coefficient majorant independently of the cutoff. Let \(0<T,H<1\), and let a bar mean entrywise joint coefficient norm in \((t,h)\). On \(\Lambda_n\),

\[
\boxed{
\left\|
\overline{
M_{s_{\beta'}[(1-h)X]}
\left(s_{\alpha'}[X/(1-t)]\right)^\perp
}\right\|_{\mathrm{op}}
\le
\binom nd
\left(\frac{1+H}{1-T}\right)^d.
}
\tag{13}
\]

Indeed, \(s_\lambda[X/(1-t)]\) is Schur-positive coefficientwise in \(t\), and its Hall norm at \(t=T\) is at most \((1-T)^{-d}\). This follows because plethystic substitution is diagonal on the orthogonal power sums, with degree-\(d\) multipliers bounded by \((1-T)^{-d}\).

For the other factor, Schur addition gives

\[
s_\lambda[(1-h)X]
=\sum_{\nu\subseteq\lambda}(-h)^{|\nu|}
s_{\lambda/\nu}[X]s_{\nu'}[X].
\]

Every coefficient of a fixed \(h\)-degree has the same sign. Its Schur coefficient majorant is therefore its value at \(h=-H\), whose Hall norm is at most \((1+H)^d\): its power-sum multipliers are \(\prod_m(1-(-H)^m)^{k_m}\). Finally, the Hall multiplication map \(\Lambda_{n-d}\otimes\Lambda_d\to\Lambda_n\) has norm \(\sqrt{\binom nd}\). Applying it to both source factors proves (13). The physical substitution \(h=tuw\) can only decrease a joint coefficient majorant, so the estimate applies with \(T=Q\) and \(H=QUW\).

The factor in (13) is polynomial in \(\theta\) per source degree at \(Q=e^{-\theta^{-\kappa}/2}\). It does not bound (12), because the coefficient norm of the complete cutoff Euler pairing remains unestimated.

## Quantitative scope

The geometric space in (12) is \(\operatorname{Hilb}^{n}(\mathbb A^2)\), where \(n\ge d\) includes the unbounded bath degree. It is not \(\operatorname{Hilb}^N\). The cutoff parameter is encoded by the incidence ratio (7), while the source acts by induction and restriction across degrees. A raw pointwise bundle rank or an ordinary covariant Hilbert-series calculation therefore cannot be substituted for (12).

The new usable formula is the exact mixed derived pairing (12), together with the polynomial source estimate (13). To obtain the baseline bound in the thermal note, one still needs a bound for this complete pairing with a common \(\exp(o(N^2))\) prefactor and sufficiently small exponential cost in \((1-QUW)^{-1}\). No such estimate, no Laurent Fourier-moment bound, and no counterexample to the research proposition is proved here.
