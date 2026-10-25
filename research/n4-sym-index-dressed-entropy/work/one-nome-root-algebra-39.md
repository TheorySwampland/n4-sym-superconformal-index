# Finite root algebra for the physical coordinate trace

Date: 2026-10-25. The degree-$3(N-1)$ own-coordinate Bethe trace has an exact finite-algebra representation. Adding a spectator updates a two-entry rational state, or equivalently a $2\times2$ rational transfer matrix. The reduced determinant of this matrix gives a degree-$3(N-1)$ polynomial. In a primitive coordinate chart, the entire physical residue trace is one coefficient of a polynomial remainder; it does not require dividing separately by the Jacobian at colliding roots. The actual finite gamma numerator, including an arbitrary integer Fourier insertion, survives as a canonical element of the full root algebra, with its confluent jets retained.

The entry was reread in full. This is a new analytic construction and algebraic certificate, awaiting separate review. It represents the complete ordinary coordinate trace used in the physical annulus reduction; it does not assert a large-rank bound or continue a positive-degree root algebra through an identically constant Bethe map.

## Cube of one theta ratio

Let $n=N-1$ spectators $w_1,\ldots,w_n$ be distinct and have no pairwise difference $\pm a$ on $E=\mathbb C/(\mathbb Z+\omega\mathbb Z)$, where $a=1/3$. Put

$$
S(z)=-\left[\frac{\theta_0(z+a;\omega)}{\theta_0(z-a;\omega)}\right]^3,
\qquad
\chi_n(z)=(-1)^n\prod_{j=1}^nS(z-w_j).
\tag{1}
$$

The signs cancel exactly. With

$$
A_n(z)=\prod_j\theta_0(z-w_j+a;\omega),\qquad
B_n(z)=\prod_j\theta_0(z-w_j-a;\omega),
$$

one has

$$
\boxed{\chi_n=(A_n/B_n)^3.}
\tag{2}
$$

For an auxiliary target $\tau\ne0$, the root divisor of $D_\tau=1-\tau\chi_n$ is the zero divisor of the degree-$3n$ theta section

$$
F_{n,\tau}=B_n^3-\tau A_n^3.
\tag{3}
$$

The two cubes have identical automorphy. Their zero-divisor Abel sums are $3\sum_jw_j+n$ and $3\sum_jw_j-n$, which differ by an integer. Thus both belong to the same degree-$3n$ theta-section space. Spectator regularity prevents a common zero or pole cancellation, so this divisor has length $3n$.

There is already a linear-size theta recursion. Keep the pair $(A_n^3,B_n^3)$ in a basis of that common section space. Adding a spectator $w$ multiplies its two entries by $\theta_0(z-w+a)^3$ and $\theta_0(z-w-a)^3$, respectively. Each is a linear theta-multiplication map from dimension $3n$ to dimension $3n+3$. The pair is retained until the subtraction (3), so no expansion into $2^n$ choices occurs.

## Threefold-cover phase decomposition

Let $R_n=A_n/B_n$ and $\zeta=e^{2\pi i/3}$. Theta automorphy gives

$$
R_n(z+\omega)=\zeta^nR_n(z).
\tag{4}
$$

If $3\mid n$, $R_n$ is elliptic on $E$. Choosing $\rho^3=\tau^{-1}$ splits the root scheme into the three degree-$n$ divisors

$$
A_n-\rho\zeta^rB_n=0,\qquad r=0,1,2.
\tag{5}
$$

If $3\nmid n$, pass to $\widetilde E=\mathbb C/(\mathbb Z+3\omega\mathbb Z)$. The single equation $A_n-\rho B_n=0$ has degree $3n$ there. Its projection to $E$ is a bijection of root schemes onto $D_\tau=0$: the three deck translates cycle the three possible values of $R_n$, and exactly one has value $\rho$. This includes multiplicities because the covering is étale. It replaces the nine-$n$-root three-phase calculation on the cover by one $3n$-root equation.

At a root in this phase chart,

$$
\tau\chi_n'=3R_n'/\rho.
\tag{6}
$$

The physical numerator below is invariant on the full root algebra under changing the nome lift, so this cover choice does not lose its carry data.

## Physical numerator and its confluent descent

Write $f_n(z;w)$ for the actual physical gamma numerator with the spectators fixed, including their mutual pair factors. Let $p=e^{2\pi i\omega}$, $q=p^{50}$ and $Tz=z-\omega$. For an integer Fourier charge $k$, define

$$
F_k(z)=e^{2\pi ikz}f_n(z;w),\qquad
\tau=q^{-k},\qquad
E_k=\sum_{m=0}^{49}T^mF_k
=e^{2\pi ikz}\sum_{m=0}^{49}p^{-km}f_n(z-m\omega;w).
\tag{7}
$$

The physical long-shift multiplier is $T^{50}F_k=\tau\chi_nF_k$, and hence

$$
\boxed{(1-T)E_k=D_\tau F_k.}
\tag{8}
$$

Equation (8) implies more than equality at simple roots. Wherever $F_k$ is holomorphic near the root divisor, the full jet class of $E_k$ modulo the ideal $(D_\tau)$ is unchanged by a nome shift. Integer $k$ also makes it period one. Consequently $E_k$ defines a canonical element of the complete finite root algebra, including its nilpotent directions at a multiple root. The exponential factor in (7) trivializes the flat-character carry that would remain if the weighted sum were used alone.

Thus neither the phase split (5) nor a companion-matrix calculation may replace $E_k$ by an unweighted numerator or by its zeroth-order value at a confluent root. The actual gamma evaluations and their necessary jets are part of the algebra element.

## Rational elliptic transfer matrix

Use Weierstrass coordinates

$$
x=\wp(z),\qquad y=\wp'(z),\qquad
y^2=P(x)=4x^3-g_2x-g_3.
\tag{9}
$$

Let $(\alpha,\beta)$ be the point $a=1/3$, and let

$$
\ell(x)=\beta+m(x-\alpha),\qquad
m=\frac{12\alpha^2-g_2}{2\beta}.
$$

Since $a$ is nonzero three-torsion, its tangent line is a flex tangent. Therefore $P(x)-\ell(x)^2=4(x-\alpha)^3$. The two functions $S(z)$ and $(y+\ell)/(y-\ell)$ have the same zero and pole divisors, $3[-a]-3[a]$, and both have value one at $z=0$. Hence

$$
\boxed{S(z)=\frac{y+\ell(x)}{y-\ell(x)}.}
\tag{10}
$$

Translations by a spectator are rational. If $(X,Y)=(\wp(w),\wp'(w))$, then for $z-w$

$$
s=\frac{y+Y}{2(x-X)},\qquad
x_w=s^2-x-X,\qquad
y_w=-y+2s(x-x_w).
\tag{11}
$$

Substitute these in (10) and reduce $y^2=P(x)$. Every factor $-S(z-w)$ becomes $c_w(x)+y d_w(x)$ with rational $c_w,d_w$.

Arithmetic in the quadratic field is explicit:

$$
(a+yb)(c+yd)=(ac+Pbd)+y(ad+bc),\qquad
(a+yb)^{-1}=\frac{a-yb}{a^2-Pb^2}.
\tag{12}
$$

Starting with $\chi_0=1$, keep only two rational functions $a_n,b_n$ such that $\chi_n=a_n+yb_n$. Adding a spectator gives the exact update

$$
\boxed{
\binom{a_{n+1}}{b_{n+1}}
=\begin{pmatrix}c_w&Pd_w\\d_w&c_w\end{pmatrix}
\binom{a_n}{b_n}.
}
\tag{13}
$$

Equivalently, multiplication by $\chi_n$ on the quadratic extension is the matrix

$$
M_n=\begin{pmatrix}a_n&Pb_n\\b_n&a_n\end{pmatrix}.
$$

The target-root equation is encoded by

$$
\boxed{\det(I-\tau M_n)
=1-2\tau a_n+\tau^2(a_n^2-Pb_n^2).}
\tag{14}
$$

This is a two-state rational spectator recursion. Its polynomial numerator has linear, not exponential, degree growth after known factors are canceled. It does not imply that the physical gamma numerator itself becomes rational on the whole elliptic curve.

The same spectator state serves every integer Fourier charge. Choose a $\tau$-independent common polynomial denominator $Q_0$ for $1$, $a_n$, and $a_n^2-Pb_n^2$. Then

$$
\mathcal N_n(x;\tau)
=Q_0-2\tau Q_0a_n+\tau^2Q_0(a_n^2-Pb_n^2)
\tag{14a}
$$

is a polynomial pencil quadratic in $\tau$. Three stored polynomials determine the root geometry at every charge $k$ by substituting $\tau=q^{-k}$; no spectator product must be rebuilt. Any factors canceled at a special value of $\tau$ are still removed before forming the root algebra, and the monic normalization is retained in its residue multiplier. The numerator class $E_k$ remains charge dependent as prescribed in (7).

## Primitive root polynomial

Write

$$
D_\tau=A(x)+yB(x),\qquad
A=1-\tau a_n,\quad B=-\tau b_n.
$$

Reduce its rational norm to coprime polynomials,

$$
\boxed{A^2-PB^2=\frac{p_n(x)}{q_n(x)},\qquad p_n\text{ monic}.}
\tag{15}
$$

The scalar normalization of $q_n$ is retained by (15); it cannot be discarded in a residue calculation. Pole-denominator factors must be canceled before taking $p_n$. Simply taking the determinant numerator after an arbitrary common-denominator multiplication can leave extraneous roots.

Choose the origin of the Weierstrass coordinate generically, so no root is at infinity and no two distinct roots have the same $x$ coordinate. Also require that $B$ be a unit on the root scheme. These are open chart conditions. A different translation of the Weierstrass origin avoids the finite forbidden choices at a fixed ordinary fiber. Then $\deg p_n=3n$ and elimination gives

$$
\boxed{\mathcal A_n=\mathcal O(D_\tau=0)
\simeq\mathbb C[x]/(p_n),\qquad
y=-A(x)/B(x)\text{ in }\mathcal A_n.}
\tag{16}
$$

At a failure of this primitive chart, use another origin or retain the two-variable quotient; do not merge distinct elliptic roots that happen to share $x$. Ordinary root collisions are permitted in (16) when $x$ remains a primitive coordinate on the resulting finite scheme.

## Complete residue as one coefficient

For a monic polynomial $p$ of degree $d$, define

$$
\mathcal L_p(h)=[x^{d-1}]\,(h\bmod p).
\tag{17}
$$

This is the one-variable residue functional. At simple roots it equals $\sum_{p(x_\alpha)=0}h(x_\alpha)/p'(x_\alpha)$. At a multiple root it means the complete higher residue, and the remainder formula remains valid without inverting $p'$.

At a root of $D_\tau$, differentiating $y^2=P(x)$ and using $dx/dz=y$ gives

$$
\partial_zD_\tau
=yA'+PB'+\frac12P'B
=-\frac{p_n'}{2Bq_n}.
\tag{18}
$$

The last equality is evaluated in the root algebra; terms proportional to $p_n$ drop out. Since $-\partial_zD_\tau=\tau\chi_n'$ and $\chi_n=\tau^{-1}$ at a root, the logarithmic Bethe derivative is $\tau\chi_n'$.

Let $\mathcal E_k$ denote the canonical class of the physical numerator (7) in (16). The complete physical root trace with the conventional $1/(2\pi i)$ Jacobian normalization is

$$
\boxed{
\mathfrak R_{n,k}
=\sum_{D_\tau(z_\alpha)=0}
\frac{E_k(z_\alpha)}{(2\pi i)^{-1}\partial_z\log\chi_n(z_\alpha)}
=4\pi i\,\mathcal L_{p_n}\!\left(\mathcal E_k\,Bq_n\right).
}
\tag{19}
$$

The simple-root sum on the left means its complete fixed-contour continuation at a multiple root. The right-hand side gives that continuation directly. It retains the physical numerator and every required Hermite jet, but introduces no individual inverse derivative at a confluent fiber. The sign and factor follow from the negative physical annulus orientation together with $D_\tau'=-\tau\chi_n'$.

Let $C_{p_n}$ be the companion matrix representing multiplication by $x$ on the coefficient basis $1,x,\ldots,x^{3n-1}$. Equation (19) can be evaluated as

$$
\mathfrak R_{n,k}
=4\pi i\,e_{3n-1}^{\mathsf T}
\mathcal E_k(C_{p_n})\,[Bq_n](C_{p_n})\,e_0.
\tag{20}
$$

Here rational factors are reduced in the quotient, and $\mathcal E_k(C_{p_n})$ means the physical analytic class, obtained for example by Hermite interpolation on local elliptic charts or holomorphic functional calculus on the root clusters. No assertion that matrix evaluation removes the gamma-function cost is made. The gain is an exact $3n$-dimensional algebra, a two-state spectator update, and a trace functional stable at ordinary root collisions.

## Exact algebraic certificate

The [certificate](one_nome_root_algebra_39.py) uses the nonsingular curve

$$
y^2=4x^3+372x+376,
\qquad a=(3,40),\qquad \ell(x)=6x+22.
$$

It verifies $P-\ell^2=4(x-3)^3$ exactly. A translated Weierstrass origin makes the two regular physical spectators $0$ and the two-torsion point into $(3,-40)$ and $(23,240)$. The rational recursion then gives root degrees three and six. In both cases the $x$ coordinate is primitive, the root polynomial is squarefree, and the eliminated $y$ satisfies the curve equation in the quotient. The certificate also checks the weighted residue-duality identity on an entire basis of each quotient, retaining the multiplier $Bq_n$.

The [saved exact output](one_nome_root_algebra_39.json) contains

$$
p_1=x^3-9x^2-213x-2507,\qquad [Bq_1]=20,
$$

$$
p_2=x^6-78x^5-1365x^4-21940x^3-150585x^2-1014558x+109,
$$

$$
[Bq_2]=-100x^3-300x^2+9300x+9500.
$$

It was run using

```sh
uv run --with sympy python research/n4-sym-index-dressed-entropy/work/one_nome_root_algebra_39.py
```

This verifies the new algebraic representation, not a numerical value of the physical gamma trace. The analytic construction and numerator descent hold for the actual one-nome curve and integer Fourier insertion in (7).

## Scope at a singular spectator configuration

Regular spectators ensure the root length $3n$. If their divisor is invariant under translation by $a$, the own-coordinate Bethe map can become constant and (3) can vanish identically. Then the finite quotient (16) ceases to exist; an arbitrary matrix inverse or a discarded determinant factor would give an incorrect continuation. The physical marginal can still have a canonical analytic limit, but that limit must be taken from the complete physical trace or integral. Equations (13)--(20) supply the finite ordinary-fiber mechanism and isolate precisely where such a different continuation is required.
