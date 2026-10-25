# Multivertex fusion into a finite balanced chain

Date: 2026-10-25. Batch 47, baseline 6ef4c95. The exploration entry was reread in full. This note extends the complete balanced vertex conjugation to arbitrary finite alphabets. The number of multiplicity sites required is the larger alphabet size, independent of retained source degree. All transfers between vertices remain in a finite balanced core. A common coefficient-Wiener estimate follows directly from the Gaussian-binomial local transfer, without expanding connected logarithms or individual power-sum insertions.

The theorem does not identify alphabet size with rank-shell level. That projection, or a norm for integrating the remaining high sites conditionally, is still needed for the original finite-window entropy problem. No numerical computation is used.

## Vertex notation

Use the Hall–Littlewood \(Q\)-basis multiplicity representation from [the all-source construction](cumulative-all-source-rank-pole-46.md). At site \(j\ge1\),

$$
c_j|m\rangle=(1-t^m)|m-1\rangle,
\qquad c_j^\dagger|m\rangle=|m+1\rangle,
\qquad c_jc_j^\dagger=t c_j^\dagger c_j+(1-t).
\tag{1}
$$

Put \(c_0=1\), and define

$$
V_j(x)=\sum_{r\ge0}\frac{x^r(c_{j+1}^\dagger)^r c_j^r}{(t;t)_r},
\qquad
V(x)=V_0(x),
\qquad
R(x)=V_1(x)V_2(x)\cdots.
\tag{2}
$$

The exact elementary vertex factorization is

$$
E(x)=\sum_{r\ge0}e_rx^r=V(x)R(x).
\tag{3}
$$

Let \(\mathsf L=\sum_jm_j\), \(\mathsf D=\sum_jjm_j\), and \(\Gamma=\zeta^{\mathsf L}\). The star below denotes the stable bilinear Hall–Littlewood adjoint; in particular \((c_j^\dagger)^*=c_j\), and

$$
E^*(y)=R^*(y)V^*(y).
\tag{4}
$$

For finite alphabets \(X=(x_1,\ldots,x_m)\), \(Y=(y_1,\ldots,y_n)\), set

$$
E(X)=E(x_1)\cdots E(x_m),
\quad
E^*(Y)=E^*(y_1)\cdots E^*(y_n),
\quad
D_{X,Y}=E^*(Y)E(X).
\tag{5}
$$

The vertices within each alphabet commute. The two orderings of the complete creation and annihilation vertices differ only by a scalar Cauchy factor, so they define the same conjugation of \(\Gamma\).

## Forward support lemma

If an operator \(O\) is supported on sites \(1,\ldots,s\), then

$$
\boxed{R(x)O R(x)^{-1}\text{ is supported on sites }1,\ldots,s+1.}
\tag{6}
$$

This statement holds to every order in \(x\). Factors \(V_j\) with \(j>s\) commute with \(O\), and cancel between \(R\) and \(R^{-1}\). What remains is

$$
V_1(x)\cdots V_s(x)\,O\,V_s(x)^{-1}\cdots V_1(x)^{-1}.
\tag{7}
$$

The first conjugation, by \(V_s\), can add site \(s+1\). Each subsequent conjugation uses sites further to the left and cannot add another site on the right. This proves (6). The orientation matters: no analogous one-site propagation bound is asserted for \(R^{-1}OR\).

## Exact alphabet fusion

Write

$$
R_X=R(x_1)\cdots R(x_m).
\tag{8}
$$

There is an exact factorization

$$
\boxed{E(X)=B_X R_X,\qquad B_X\text{ supported on sites }1,\ldots,m.}
\tag{9}
$$

An explicit recursion is

$$
B_\varnothing=1,
\qquad
B_{X\cup x}=B_X\,[R_XV(x)R_X^{-1}].
\tag{10}
$$

The bracket is supported through site \(m+1\): its one-site operator is conjugated by \(m\) forward tails, each of which enlarges support by at most one. The factorization follows by multiplying \(B_XR_X\) by \(V(x)R(x)\). This induction proves (9) without a source-degree truncation.

Taking adjoints gives

$$
E^*(Y)=R_Y^*B_Y^*.
\tag{11}
$$

Let \(M=\max(m,n)\). Since \(R_X,R_Y^*\) preserve length, the complete balanced conjugation is

$$
\boxed{
D_{X,Y}^{-1}\Gamma D_{X,Y}\Gamma^{-1}
=R_X^{-1}\,C_{X,Y}(\zeta)\,R_X,
}
\tag{12}
$$

where

$$
\boxed{
C_{X,Y}(\zeta)
=B_X^{-1}(B_Y^*)^{-1}
(\Gamma B_Y^*\Gamma^{-1})(\Gamma B_X\Gamma^{-1}).
}
\tag{13}
$$

The operator (13) acts only on the first \(M\) sites, and \(C_{X,Y}(1)=1\). It retains the inverse transfers and all noncommuting interactions between different vertices. For \(m=n=1\), it reduces to [the one-site balanced core](cumulative-balanced-vertex-core-46.md).

## Exact finite-chain trace

The remaining \(R_X\) factors in (12) cannot in general be discarded. They can, however, be cut off exactly after the last core site. Define

$$
R_M(x)=V_1(x)\cdots V_{M-1}(x),
\qquad
E_M(x)=V_0(x)V_1(x)\cdots V_{M-1}(x).
\tag{14}
$$

An empty product is one. The fusion recursion (10), for alphabets of size at most \(M\), is unchanged if every \(R\) in it is replaced by \(R_M\). At the last possible support extension the operator before conjugation is supported through site \(M-1\), so the omitted factors commute and cancel as in (7). Thus the finite-chain construction gives the same \(B_X,B_Y\), and therefore the same core (13).

There is also a direct reason the remote tails give no diagonal trace. Every nonconstant term of \(R_X\) or \(R_X^{-1}\) moves particles only to the right. The inverse factors have alternating coefficients but retain this direction of motion. The core has no operator outside sites \(1,\ldots,M\). If a coefficient term contains any tail hop on a bond \(j\ge M\), take the rightmost such bond. It creates a positive occupation change at its right endpoint, and no operator can undo that change. Its diagonal matrix element is zero. This argument is finite at every external coefficient.

Consequently one may replace the tails in the trace by \(R_{M,X}=\prod_iR_M(x_i)\), while all occupation sums outside the first \(M\) sites factor and cancel against their normalization.

Put

$$
\mathsf D_M=\sum_{j=1}^{M}jm_j,
\qquad
\Gamma_M=\zeta^{\sum_{j=1}^{M}m_j},
\qquad
A_{0,M}(\zeta)=\prod_{j=1}^{M}(1-\zeta u^j)^{-1},
\tag{15}
$$

and let \(D^{[M]}_{X,Y}=E_M^*(Y)E_M(X)\). The resulting exact fusion theorem is

$$
\boxed{
\frac{\operatorname{Tr}\bigl(u^{\mathsf D}D_{X,Y}^{-1}\Gamma D_{X,Y}\bigr)}
{A_0(\zeta)}
=
\frac{\operatorname{Tr}_M\bigl(u^{\mathsf D_M}(D^{[M]}_{X,Y})^{-1}
\Gamma_M D^{[M]}_{X,Y}\bigr)}
{A_{0,M}(\zeta)}.
}
\tag{16}
$$

Here \(A_0(\zeta)=\prod_{j\ge1}(1-\zeta u^j)^{-1}\). Equation (16) holds to every degree in all variables of \(X,Y\). It is first a formal trace identity, and its finite coefficient functions can then be continued rationally in the parameters.

There is a distinction from the one-pair result. For \(M=1\), \(R_M=1\), and the trace is the single \({}_2\phi_1\) core. For \(M>1\), transfers within the first \(M\) sites remain essential and are present in (16).

## Common coefficient norm before shell continuation

Let \(0<Q,S<1\) be the weights for the \(t,u\) Taylor coefficients, respectively, and give the Laurent powers of \(\zeta\) weight one. Use the ordinary occupation basis for operator norms. Put

$$
P(Q)=(Q;Q)_\infty^{-1},
\qquad
F=2M(m+n).
\tag{17}
$$

Every coefficient of a local factor in (14), or its adjoint, is a partial shift with a Gaussian-binomial weight. For example, when \(j\ge1\),

$$
\frac{(c_{j+1}^\dagger)^r c_j^r}{(t;t)_r}
\text{ has coefficient }{m_j\brack r}_t
\text{ on an allowed occupation state.}
\tag{18}
$$

The Gaussian binomial counts partitions in a rectangle, so its coefficient at any power of \(t\) is at most the corresponding unrestricted partition number. The boundary creation factor has coefficient \((t;t)_r^{-1}\), with the same bound. Therefore the \(t\)-Wiener operator norm of every local coefficient is at most \(P(Q)\), uniformly in \(r\) and the occupation state. For an inverse factor,

$$
[x^r]V_j(x)^{-1}
=\frac{(-1)^r t^{r(r-1)/2}(c_{j+1}^\dagger)^r c_j^r}{(t;t)_r},
\tag{19}
$$

so the stronger bound \(Q^{r(r-1)/2}P(Q)\) is available. The same statement holds for the adjoint.

The balanced finite-chain conjugation in (16) consists of \(F\) such factors. Conjugation by \(\Gamma_M\) only multiplies boundary coefficients by Laurent powers of \(\zeta\), which have norm one under the stated weight. At total external degree \(d\), distributing degree among the factors gives the bound

$$
P(Q)^F\binom{d+F-1}{d}
\tag{20}
$$

for the sum of coefficient-operator norms over all external monomials. Finally, normalized geometric tracing costs at most

$$
\prod_{j=1}^{M}\frac{1+S^j}{1-S^j}.
\tag{21}
$$

Indeed, the absolute occupation sum contributes \(\prod_j(1-S^j)^{-1}\), while the normalization \(\prod_j(1-\zeta u^j)\) has coefficient norm at most \(\prod_j(1+S^j)\).

Writing \(\mathcal B_{X,Y}\) for either side of (16), this proves the common estimate

$$
\boxed{
\sum_{|\beta|+|\gamma|=d}
\bigl\|[X^\beta Y^\gamma]\mathcal B_{X,Y}\bigr\|_{Q,S,\zeta}
\le
P(Q)^F\binom{d+F-1}{d}
\prod_{j=1}^{M}\frac{1+S^j}{1-S^j}.
}
\tag{22}
$$

For \(Q=e^{-\tau_t}\), \(S=e^{-\tau_u}\), its noncombinatorial logarithmic cost is at most

$$
\frac{F\pi^2}{6\tau_t}+\frac{\pi^2}{4\tau_u}.
\tag{23}
$$

This is a bound for the complete balanced finite-alphabet trace, not a sum of separately bounded Ward words. It is stated before continuation to a large outer rank contour; the \(\zeta\)-weight in (22) is one.

## Rank-shell and independent-mode gap

Equation (16) is exact for arbitrary finite alphabets and all their degrees. It gives a finite chain whose size depends on alphabet count, and the inverse Gaussian factors are retained in the finite transfer (19). It therefore supplies a concrete multivertex object on which to seek an analogue of the one-pair linear shell deficit.

Independent power-sum modes can be recovered from sufficiently many alphabet variables at each finite degree, but this fact alone does not allow \(M\) in (16) to be replaced by the rank-shell level \(K\). A pole on a low shell can still be dressed by analytic contributions from higher sites. Nor does the pre-continuation bound (22) establish a coefficient norm after the outer rank contour is moved through those poles.

The remaining task is a projection or conditional-transfer theorem that retains the full independent-mode Gaussian extraction while controlling the finite-chain size or its high-site contribution on the relevant shells. No such theorem, and no \(O(H/N)\) shell estimate for the complete physical source, is asserted here.
