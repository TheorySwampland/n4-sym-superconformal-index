# Regularity of the complete interpolation degree

Date: 2026-10-20. Every complete interpolation-degree group of the original node extends holomorphically through the mixed parameter resonances and both parameter axes. Its \(k\)-th grand-variable coefficient is divisible by \((qu)^k\). Consequently the groups are independent of the grand variable on either axis, where they become explicit operator falling factorials. Their common origin limits are powers of the Bernstein zero mode. These results retain the original source substitution and the complete grand scalar. They do not give the previously proposed sublinear-in-rank square-root source norm, which is excluded by [the fixed-rank source obstruction](ward-node-fixed-rank-source-obstruction.md). The new deductions below await independent review.

## Group and degree operator

Use [the interpolation-degree extraction](ward-node-interpolation-degree.md):

\[
\mathsf B(\xi)
=G(\xi;q,u)\sum_{D\ge0}\xi^D\mathsf C_D(\xi;q,u),
\qquad
G=\frac1{(\xi;q)_\infty(\xi u;u)_\infty},
\tag{1}
\]

where, at generic parameters,

\[
\mathsf C_D(\xi;q,u)
=
\sum_{\mu\vdash D}
\frac{I_\mu(\widehat X;q^{-1},u)}
{d_\mu(q,u)}
\prod_{(i,j)\in\mu}
\frac{1-q^ju^i}{1-\xi q^ju^i},
\qquad
d_\mu=\prod_{s\in\mu}(u^{l(s)}-q^{a(s)+1}).
\tag{2}
\]

The commuting spectral alphabet satisfies
\[
p_m[\widehat X]P_\lambda
=\left(\sum_{i\ge1}q^{m\lambda_i}u^{m(i-1)}\right)P_\lambda.
\]
The ordinary basis is \(P_\lambda(\,\cdot\,;q,u^{-1})\), and the source matrix is \(\Phi_N=\mathsf B_NJ\), with \(Jp_m=-p_m\).

For \(L\) auxiliary variables \(X=(x_1,\ldots,x_L)\), write
\[
\Delta(X)=\det[x_j^{L-i}]_{i,j=1}^L,
\qquad
T_jf(X)=f(x_1,\ldots,q^{-1}x_j,\ldots,x_L).
\]
Define

\[
\boxed{
\mathscr E_L
=
\frac1{\Delta(X)}
\det\!\left[
x_j^{L-i-1}
\left\{u^{i-1}+(x_j-u^{L-1})T_j\right\}
\right]_{i,j=1}^L.
}
\tag{3}
\]

All shifts act to the right. This is
\[
u^{L(L-1)/2}[z^L]D_L(z;q^{-1},u)
\]
in [Olshanski, Theorem 7.1](https://arxiv.org/html/1712.08018v2#S7.SS1). Hence

\[
\mathscr E_L I_{\mu\mid L}(X;q^{-1},u)
=q^{-|\mu|}I_{\mu\mid L}(X;q^{-1},u).
\tag{4}
\]

The determinant in (3) is obtained by multiplying row \(i\) of the highest-\(z\) determinant by \(u^{i-1}\). In particular, it has no negative powers of \(u\).

## Regular triangular lift

Let \(\mathcal H_d^{(L)}\) be the homogeneous degree-\(d\) subspace of symmetric polynomials in \(L\) variables. The operator \(\mathscr E_L\) preserves the filtration by total degree. Its block from degree \(d\) to degree \(e\le d\) will be denoted \(\mathscr E_{ed}\).

Two properties follow from (3)–(4):

\[
\mathscr E_{dd}=q^{-d}\mathsf I,
\qquad
q^d\mathscr E_{ed}
\text{ has polynomial coefficients in }q,u.
\tag{5}
\]

For the first statement, the top homogeneous parts of the interpolation polynomials form the ordinary Macdonald basis of \(\mathcal H_d^{(L)}\), and every one has eigenvalue \(q^{-d}\). For the second, each determinant term shifts a subset of the variables once. Applied to a monomial of total degree \(d\), its \(q\)-pole order is at most \(d\). Division by the parameter-independent \(\Delta(X)\) and extraction of a homogeneous component do not increase that order. The fact that the result is a symmetric polynomial is supplied by (4).

Given \(f\in\mathcal H_D^{(L)}\), seek its unique monic interpolation lift
\[
\mathscr T_Df=f+\sum_{e=0}^{D-1}v_e,
\qquad
v_e\in\mathcal H_e^{(L)},
\qquad
\mathscr E_L\mathscr T_Df=q^{-D}\mathscr T_Df.
\]
Set \(v_D=f\). Descending through the degree blocks gives the explicit recursion

\[
\boxed{
v_e=
\frac{q^D}{1-q^{D-e}}
\sum_{d=e+1}^{D}\mathscr E_{ed}v_d,
\qquad e=D-1,\ldots,0.
}
\tag{6}
\]

By (5), each \(q^D\mathscr E_{ed}\) is regular at \(q=0\), since \(d\le D\). Thus (6) has no mixed-parameter denominator and is holomorphic for \(|q|<1\), with polynomial dependence on \(u\). Its only possible parameter denominators are products of \(1-q^j\).

On polynomials of degree at most \(K\), assemble
\[
\mathscr T=\bigoplus_{D=0}^{K}\mathscr T_D.
\]
This is unitriangular with respect to degree. Its inverse is a finite polynomial in the strictly degree-lowering operator \(\mathscr T-\mathsf I\), so it has the same regularity. If \(\operatorname{pr}_D\) is homogeneous projection, then

\[
\boxed{
\Pi_D=\mathscr T\,\operatorname{pr}_D\,\mathscr T^{-1}
}
\tag{7}
\]

is the projection onto the span of all interpolation polynomials of size \(D\). Equation (7) is regular even when the individual Macdonald polynomials have mixed-parameter poles. No projection onto an individual partition is used.

## Stable symmetric function

For \(L\ge K\), the filtered map

\[
\phi_L(p_m)
=\sum_{i=1}^{L}x_i^m+\frac{u^{Lm}}{1-u^m}
\tag{8}
\]

is an isomorphism on the space of symmetric functions of degree at most \(K\). It maps \(I_\mu\) to \(I_{\mu\mid L}\). This is the stable-tail construction in [Olshanski, Proposition 2.8](https://arxiv.org/html/1712.08018v2#S2.SS3).

The inverse of (8) consists of the ordinary stable identification in degrees at most \(K\) and a triangular translation of the power sums. It introduces only factors \(1-u^m\) in denominators. Pulling (7) back through \(\phi_L\) therefore produces a well-defined interpolation-degree projection on stable symmetric functions, holomorphic for
\[
|q|<1,\qquad |u|<1.
\]
The result is independent of \(L\ge K\): at generic parameters it is the projection onto the same stable interpolation basis, so its rational continuations agree.

Define the spectral Cauchy function
\[
F_\xi(X)
=\operatorname{Exp}\!\left[\xi\frac{1-qu}{1-q}X\right].
\tag{9}
\]
Its coefficient of \(\xi^n\) is homogeneous of degree \(n\) and holomorphic on the strict \(q,u\) bidisk. Applying the regular projection just constructed, the exact extraction identity becomes

\[
\Pi_DF_\xi(X)
=G(\xi;q,u)\,\xi^D C_D(X;\xi,q,u),
\tag{10}
\]

where \(C_D(X;\xi,q,u)\) is (2) before the spectral substitution. Hence every coefficient of its formal \(\xi\)-series is a symmetric polynomial of degree at most \(D\), holomorphic on the strict parameter bidisk.

To pass from coefficientwise regularity to joint regularity, set
\[
\mathcal S_D=\{(i,j)\in\mathbb Z_{\ge1}^2:ij\le D\},
\qquad
E_D(\xi;q,u)=
\prod_{(i,j)\in\mathcal S_D}(1-\xi q^ju^i).
\tag{11}
\]
The set \(\mathcal S_D\) is precisely the union of all cells that occur in partitions of size \(D\). Multiplication by \(E_D\) clears every \(\xi\)-denominator in (2). The numerator is a finite polynomial in \(\xi\), whose coefficients are holomorphic by (10). Since \(E_D\ne0\) for \(|\xi|,|q|,|u|<1\), this proves joint regularity.

Finally, the original spectral observables obey

\[
p_m[\widehat X]
=
\frac{1-q^m}{1-(qu)^m}\,
m[\xi^m]\log\mathsf B(\xi).
\tag{12}
\]

Every \(\mathsf B_n\) is holomorphic on the strict parameter bidisk on each finite source-degree space, by the original node integral. Equation (12) preserves that regularity and involves only finitely many \(\mathsf B_n\) for each \(m\). Substituting these operators into (10) proves

\[
\boxed{
\mathsf C_D(\xi;q,u)\big|_{\Lambda_r}
\text{ is jointly holomorphic for }
|\xi|,|q|,|u|<1,
\quad D,r\ge0.
}
\tag{13}
\]

Thus the regularity statement concerns the actual original-frame source operators.

## Grand-coefficient divisibility

The interpolation coefficients have no pure-axis pole before grouping. One way to see this is the reverse-tableau formula from [Olshanski, Proposition 2.4](https://arxiv.org/html/1712.08018v2#S2.SS2):
\[
I_{\mu\mid L}(X;q^{-1},u)
=
\sum_T\psi_T(q^{-1},u)
\prod_{(i,j)\in\mu}
\left(x_{T(i,j)}-q^{j-1}u^{T(i,j)+i-2}\right).
\tag{14}
\]
All exponents in its cell factors are nonnegative. The branching coefficients are products of paired ratios of the usual Macdonald factors. Under the present substitution, each factor has the form
\[
b_\nu(s;q^{-1},u)
=q\,\frac{q^{a_\nu(s)}-u^{l_\nu(s)+1}}
{q^{a_\nu(s)+1}-u^{l_\nu(s)}}.
\]
The leading \(q\) cancels in each paired ratio. Hence a denominator for \(\psi_T(q^{-1},u)\) is a product of binomials \(q^a-u^b\), none divisible by \(q\) or by \(u\). Stable-tail conversion adds only \(1-u^m\). The denominator \(d_\mu\) in (2) is also coprime to both coordinate functions.

For every fixed \(\mu\), the coefficient of \(\xi^k\) in
\[
\prod_{(i,j)\in\mu}
\frac{1-q^ju^i}{1-\xi q^ju^i}
\]
is divisible by \((qu)^k\), because every content has \(i,j\ge1\). After summing over \(\mu\vdash D\), choose a common parameter denominator coprime to \(q,u\). The regularity in (13) cancels the remaining mixed poles, but it cannot cancel the displayed powers of \(q\) or \(u\). Equivalently, in the local holomorphic ring, both coordinate functions are prime and neither divides that common denominator. Therefore

\[
\boxed{
[\xi^k]\mathsf C_D(\xi;q,u)
\in (qu)^k\,
\operatorname{Hol}(\{|q|,|u|<1\};
\operatorname{End}\Lambda_r).
}
\tag{15}
\]

This also gives a useful description of the grand variable. There is a holomorphic operator function \(\widetilde{\mathsf C}_D\) such that
\[
\mathsf C_D(\xi;q,u)
=\widetilde{\mathsf C}_D(\xi qu;q,u).
\tag{16}
\]
Its possible grand denominators divide
\[
\prod_{(i,j)\in\mathcal S_D}
(1-\tau q^{j-1}u^{i-1}),
\qquad \tau=\xi qu.
\]
Thus it is holomorphic for \(|\tau|,|q|,|u|<1\). In particular, the complete group has no grand pole before \(|\xi|=(|q||u|)^{-1}\), when both parameters are nonzero. This is a pole-location statement; it does not by itself bound the source operator numerator.

At strict nonnegative radii, the reciprocal denominator in (11) has the uniform scalar majorant
\[
\prod_{(i,j)\in\mathcal S_D}
(1-\rho Q^jU^i)^{-1}
\le
\prod_{i,j\ge1}(1-\rho Q^jU^i)^{-1}<\infty
\quad(\rho QU<1).
\tag{17}
\]
The right side is independent of \(D\). All remaining quantitative source cost is in the regular numerator.

## Axis and origin

Equation (15) makes every \(\mathsf C_D\) independent of \(\xi\) on either parameter axis.

At \(q=0\), the complete boundary eigenvalue is
\[
\mathcal A_\lambda(\xi;0,u)
=\frac1{(\xi u^{\ell(\lambda)};u)_\infty}.
\]
Let
\[
\mathsf D_u=(1-u)\mathsf B_1(0,u).
\]
Its generic eigenvalue is \(u^{\ell(\lambda)}\), and
\[
\mathsf B_N(0,u)=\frac{\mathsf D_u^N}{(u;u)_N}.
\]
Since \(G(\xi;0,u)=(\xi;u)_\infty^{-1}\), the ordinary \(q\)-binomial identity, interpreted polynomially in the commuting operator \(\mathsf D_u\), yields

\[
\boxed{
\mathsf C_D(\xi;0,u)
=
\frac{\displaystyle\prod_{j=0}^{D-1}
(\mathsf D_u-u^j\mathsf I)}
{(u;u)_D}.
}
\tag{18}
\]

Likewise, at \(u=0\), put
\[
\mathsf D_q=(1-q)\mathsf B_1(q,0),
\]
whose generic eigenvalue is \(q^{\lambda_1}\). Then

\[
\boxed{
\mathsf C_D(\xi;q,0)
=
\frac{\displaystyle\prod_{j=0}^{D-1}
(\mathsf D_q-q^j\mathsf I)}
{(q;q)_D}.
}
\tag{19}
\]

The case \(D=0\) means the identity operator in both formulas.

Let \(\mathsf T\) be the Bernstein zero mode, so that \(\mathsf B_N(0,0)=\mathsf T^N\), as proved in [the Frobenius-dressing note](ward-node-frobenius-dressing.md). Taking either axis limit gives the all-degree joint limit

\[
\boxed{
\mathsf C_0(\xi;0,0)=\mathsf I,
\qquad
\mathsf C_D(\xi;0,0)
=\mathsf T^D-\mathsf T^{D-1}
\quad(D\ge1).
}
\tag{20}
\]

The degree groups are separately regular and separately independent of \(\xi\) at the origin; (20) is therefore stronger than an inference from the total resolvent alone.

## Quantitative scope

The exact complete reconstruction remains
\[
\mathsf B_N\big|_{\Lambda_r}
=
\sum_{D=0}^{\min(N,r)}
[\xi^{N-D}]
\left(G(\xi;q,u)\mathsf C_D(\xi;q,u)\right)
\big|_{\Lambda_r}.
\tag{21}
\]
Neither the complete scalar \(G\) nor the source substitution is discarded.

The triangular lift proves removal of parameter poles, not a small norm for its source realization. The companion [fixed-rank source calculation](ward-node-fixed-rank-source-obstruction.md) gives, at \(q=u=iV\) and every fixed \(N\), a nonzero normalized source matrix element with asymptotic magnitude
\[
\exp\!\left(2VN\sqrt r-\frac{N^2}{4}\log r+O_{N,V}(1)\right).
\]
Consequently the proposed uniform group estimates with square-root cost \(C\sqrt{Dr}\), or a common cost \(C\sqrt r\) plus \(O(D\log r)\), cannot hold in a grand coefficient norm strong enough to pass through (21), when \(C\) is independent of \(D,N\). This obstruction concerns these norm envelopes. It does not exclude a universal exponential source base, and the fixed-\(N\) asymptotic cannot be extrapolated to \(N\) proportional to \(\sqrt r\).
