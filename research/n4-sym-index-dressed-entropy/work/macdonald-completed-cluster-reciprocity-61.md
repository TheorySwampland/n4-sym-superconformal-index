# Completed cluster reciprocity and top boundary pole

Date: 2026-10-27. Batch 61, from `e96fd06`. The fully completed vacuum period has an exact reciprocal equation whose boundary is a signed sum over ordered rank compositions. Its rank-four boundary contains a double pole, with coefficient \(1/4\). For every finite symmetric Laurent insertion, the highest possible boundary pole can also be evaluated exactly: it survives at ranks congruent to zero or three modulo four and cancels at the other two congruence classes. The full physical source, bounded polynomial filter, and special-unitary scalar can be retained in this highest coefficient, with subquadratic coefficient cost.

The entry was reread in full and the style-markdown skill is used. This continues [the complete period boundary functional](macdonald-completed-period-reciprocity-60.md), retaining its inherited rational continuation. The vacuum proof uses a homogeneous circulation fan after summing the full signed pair numerator. An arbitrary insertion requires charged boundary jets; the corresponding all-rank ordered-cluster equation remains unproved. No numerical calculation, old rerun, independent review, report edit, or commit was used.

## Complete pair interaction

Use the complete functional

\[
\mathcal I_N[F](x,y)
=\frac1{N!}\operatorname{CT}_{\mathrm{in}}
F(U)K_N(U;x,y),\qquad
K_N=\frac{\Delta_ND_{y/x}}{D_xD_y},
\tag{1}
\]

where \(D_a=\prod_{i,j}(1-aU_i/U_j)\), \(\Delta_N=\prod_{i\ne j}(1-U_i/U_j)\), and the defining chamber is \(0<|x|,|y|<1\). Every later value means rational continuation from that chamber. In a reciprocal functional, the coefficients of the insertion \(F\) are held fixed.

Write

\[
a(x,y)=\frac{1-y/x}{(1-x)(1-y)},\qquad
b(x,y)=xa(x,y)=\frac{x-y}{(1-x)(1-y)},
\tag{2}
\]

\[
k(r;x,y)=
\frac{(1-r)(1-r^{-1})(1-(y/x)r)(1-(y/x)r^{-1})}
{(1-xr)(1-xr^{-1})(1-yr)(1-yr^{-1})}.
\tag{3}
\]

Thus \(K_N=a^N\prod_{i<j}k(U_i/U_j)\). The complete pair, with its signed numerator still present, satisfies

\[
k(0;x,y)=k(\infty;x,y)=x^{-2}.
\tag{4}
\]

Set \(g=x^2k\) and \(f=g-1\). Simultaneous parameter inversion gives

\[
g(r;x^{-1},y^{-1})=g(r;x,y),\qquad
b(x^{-1},y^{-1})=-b(x,y),
\tag{5}
\]

while \(f\) vanishes at both \(r=0\) and \(r=\infty\). At generic parameters it has the exact partial fraction form

\[
f(r;x,y)=C_x(x,y)\phi_x(r)+C_y(x,y)\phi_y(r),
\qquad
\phi_t(r)=\frac1{(1-tr)(1-t/r)}.
\tag{6}
\]

Indeed, a symmetric rational function with these four simple poles and vanishing at both ends has two independent reciprocal pole pairs. Since \(\phi_{t^{-1}}=t^2\phi_t\), uniqueness and (5) imply

\[
C_x(x^{-1},y^{-1})=x^{-2}C_x(x,y),\qquad
C_y(x^{-1},y^{-1})=y^{-2}C_y(x,y).
\tag{7}
\]

No termwise absolute value has been taken in this reduction.

## Connected graph reciprocity

Let \(G\) be a connected graph on \(n\) labelled vertices with \(e\) edges. Orient its edges arbitrarily, give edge \(j\) a parameter \(t_j\), and let \(A_G\) be the incidence matrix. In the defining chamber,

\[
\operatorname{CT}_U\prod_{j=1}^{e}\phi_{t_j}(U_{\mathrm{tail}(j)}/U_{\mathrm{head}(j)})
=\prod_{j=1}^{e}(1-t_j^2)^{-1}L_G(t),
\tag{8}
\]

\[
L_G(t)=\sum_{q\in\ker A_G\cap\mathbb Z^e}\prod_{j=1}^{e}t_j^{|q_j|}.
\tag{9}
\]

The real flow space has dimension \(d=e-n+1\). Its intersections with the coordinate orthants form a complete rational fan. Decompose (9) into the relative interiors of the cones of this fan. On each cone the absolute-value exponent is linear. Lattice-cone reciprocity changes its relative-interior generating function at \(t^{-1}\) into \((-1)^{\dim\sigma}\) times its closed-cone generating function at \(t\). On a common face the weights agree. Therefore the coefficient of the relative interior of a fixed cone \(\tau\), after reassembly, is

\[
\sum_{\sigma\supseteq\tau}(-1)^{\dim\sigma}=(-1)^d.
\tag{10}
\]

The equality is the Euler relation for the complete quotient fan transverse to \(\tau\). It also covers bridges, whose flow coordinates vanish identically. Consequently,

\[
\boxed{L_G(t^{-1})=(-1)^{e-n+1}L_G(t).}
\tag{11}
\]

Each prefactor in (8) acquires \(-t_j^2\) under inversion. The product period in (8) therefore acquires

\[
(-1)^{e+d}\prod_jt_j^2=(-1)^{n-1}\prod_jt_j^2.
\tag{12}
\]

Now expand each \(f\)-edge using (6), assigning it color \(x\) or \(y\). The factors in (7) cancel the monomial in (12). Thus every connected graph made of \(f\)-edges acquires the sign \((-1)^{n-1}\). Multiplication by the vertex factor \(b^n\) contributes \((-1)^n\), leaving the sign \(-1\) for every connected component, including the single vertex.

## Exact vacuum cluster equation

Put

\[
J_N(x,y)=x^{N^2}\mathcal I_N[1](x,y),\qquad J_0=1,
\qquad Z(z;x,y)=\sum_{N\ge0}J_N(x,y)z^N.
\tag{13}
\]

From (2)--(3),

\[
J_N=\frac{b^N}{N!}\operatorname{CT}_U\prod_{i<j}(1+f(U_i/U_j)).
\tag{14}
\]

The labelled graph expansion factors over connected components, so the formal rank series is

\[
Z(z;x,y)=\exp\!\left(\sum_{n\ge1}c_n(x,y)z^n\right),
\tag{15}
\]

where \(c_n\) is the sum of connected labelled graph periods with factor \(b^n/n!\). The preceding sign calculation gives \(c_n(x^{-1},y^{-1})=-c_n(x,y)\). It follows that

\[
\boxed{Z(z;x^{-1},y^{-1})=Z(z;x,y)^{-1}.}
\tag{16}
\]

This identity is formal in the rank variable \(z\), with rational functions of \(x,y\) as coefficients. It asserts no analytic convergence of the rank sum. All periods in its derivation are the original defining-chamber periods followed by rational continuation.

Extracting rank \(N\) in (16), then undoing (13), proves the actual vacuum boundary formula

\[
\boxed{
\begin{aligned}
\mathcal B_N[1](x,y)
&:=\mathcal I_N[1](x,y)+x^{-2N^2}\mathcal I_N[1](x^{-1},y^{-1})\\
&=\sum_{k=2}^{N}(-1)^k
\sum_{\substack{n_1+\cdots+n_k=N\\n_a\ge1}}
x^{-2\sum_{a<b}n_an_b}
\prod_{a=1}^{k}\mathcal I_{n_a}[1](x,y).
\end{aligned}}
\tag{17}
\]

The inner sum is over ordered positive compositions. Equivalently, before the \(1/n_a!\) normalizations, it is a sum over ordered labelled set partitions with the overall factor \(1/N!\). The power of \(x\) in (17) is exactly the product of the constant cross-pair limit (4). Thus the proper-face boundary has genuinely regrouped into lower-rank periods in the vacuum case.

For example,

\[
\boxed{
\mathcal B_4[1]
=2x^{-6}\mathcal I_1\mathcal I_3
+x^{-8}\mathcal I_2^2
-3x^{-10}\mathcal I_1^2\mathcal I_2
+x^{-12}\mathcal I_1^4.}
\tag{18}
\]

In particular, the \(2+2\) term has coefficient \(+1\), not a cancellation sign.

## Charged boundary jet

For an insertion, the constant cross-pair limit alone is insufficient. Define the Taylor-normalized pair

\[
\Psi(r;x,y)=x^2k(r;x,y)
=\frac{(1-r)^2(1-(y/x)r)(1-(x/y)r)}
{(1-xr)(1-r/x)(1-yr)(1-r/y)}.
\tag{19}
\]

Its constant term at \(r=0\) is one, and

\[
\log\Psi(r;x,y)
=\sum_{j\ge1}\frac{r^j}{j}
\left(x^j+x^{-j}+y^j+y^{-j}-2-(y/x)^j-(x/y)^j\right).
\tag{20}
\]

For an ordered set partition \(\pi=(B_1,\ldots,B_k)\), put \(n_a=|B_a|\), introduce \(t_1,\ldots,t_{k-1}\), and set

\[
c_a=t_a\cdots t_{k-1},\quad c_k=1,\qquad U_i=c_av_i\quad(i\in B_a).
\tag{21}
\]

The full kernel has the exact algebraic factorization

\[
K_N(c_av_i)
=x^{-2\sum_{a<b}n_an_b}
\prod_aK_{n_a}(v_{B_a})
\prod_{a<b}\prod_{\substack{i\in B_a\\j\in B_b}}
\Psi\!\left(\frac{c_a}{c_b}\frac{v_i}{v_j};x,y\right).
\tag{22}
\]

The corresponding local boundary-flag insertion is therefore

\[
\operatorname{Jet}_{\pi}F(v)
=\operatorname{CT}_{t_1,\ldots,t_{k-1}}
\left[
F(c_av_i)
\prod_{a<b}\prod_{\substack{i\in B_a\\j\in B_b}}
\Psi\!\left(\frac{c_a}{c_b}\frac{v_i}{v_j};x,y\right)
\right],
\tag{23}
\]

where each \(\Psi\) is expanded at zero. This is a finite operator on every finite Laurent insertion. To see this, first retain only the total-charge-zero part of \(F\). For a monomial of gauge charge bandwidth \(B=\frac12\sum_i|\lambda_i|\), its exponent of \(t_j\) is the cumulative block charge \(\alpha_j=\sum_{a\le j}\sum_{i\in B_a}\lambda_i\), with \(|\alpha_j|\le B\). Every cross-edge Taylor power has nonnegative degree in each \(t_j\). Hence a contribution requires \(\alpha_j\le0\), and the total Taylor degree across the edges is at most \(\sum_j(-\alpha_j)\le(k-1)B\).

Each fixed coefficient of \(\Psi\) is Laurent polynomial in \(x,y\). After \(y=x/p\), it is holomorphic in the normal coordinate at \(x=-1\); its nome exponents are bounded by its Taylor degree. Thus the local charged jet itself adds no antipodal pole.

Already at rank two, replacing (23) by the block-degree-zero projection is wrong. For \(F(U)=U_1/U_2+U_2/U_1\), the latter projection is zero, but [the exact origin residue](macdonald-completed-period-reciprocity-60.md#rank-two-pole-calculation) gives

\[
\mathcal B_2[F]=a(x,y)^2x^{-2}\psi_1(x,y),
\qquad
\psi_1=\frac{(x-1)(y-1)(x+y)}{xy}.
\tag{24}
\]

In particular,

\[
\mathcal B_2[F](-1,-1/p)=-\frac{(1-p)^2}{2p}\ne0.
\tag{25}
\]

Equations (22)--(23) are exact local algebraic identities. A global formula obtained by inserting these jets into the ordered-partition sum (17) has not been proved. For a charged monomial, the graph constant term lies on an affine lattice \(A_Gq=-\lambda\), rather than the homogeneous flow space used in (9). Its orthant pieces are translated polyhedra. Expanding edgewise inward/outward identities produces cyclic Taylor assignments; proving that these cancel to leave precisely the ordered cluster flags requires an additional affine decomposition theorem. The proper-face strip identity from batch 60 does not by itself supply that regrouping.

## Highest normal boundary coefficient

The highest possible pole can be determined for arbitrary \(F\), without the missing marked cluster equation. Set

\[
y=x/p,\qquad h=1-x^2,\qquad x=-\sqrt{1-h},\qquad m=\lfloor N/2\rfloor,
\qquad \ell(p)=\frac{p-1}{p+1}.
\tag{26}
\]

Assume that \(F\) is finite Laurent in the gauge variables and that its coefficients are holomorphic at \(h=0\). Define the flat maximal-pair evaluation

\[
\begin{aligned}
\mathscr D_{2m}F
&=\operatorname{CT}_{v_1,\ldots,v_m}
F(v_1,-v_1,\ldots,v_m,-v_m)\big|_{x=-1},\\
\mathscr D_{2m+1}F
&=\operatorname{CT}_{v_1,\ldots,v_m,w}
F(v_1,-v_1,\ldots,v_m,-v_m,w)\big|_{x=-1}.
\end{aligned}
\tag{27}
\]

The [complete Cauchy-cycle split](macdonald-fixed-deficit-polar-reduction-50.md#singular-cycle-type) bounds the pole order by \(m\). At order \(m\), every even cycle is a transposition; the odd-rank case has precisely one remaining singleton. Counting these maximal cycle types gives the one-boson factors \(1/(2^m m!)\) at even rank and \(1/(2^{m+1}m!)\) at odd rank. The latter extra \(1/2\) is the wall value of the singleton denominator \(1/(1-x)\). These constants also agree with the leading coefficient of the one-boson vacuum product \(\prod_{j=1}^N(1-x^j)^{-1}\).

On a fully paired alphabet the complete factor \(D_{1/p}/D_{x/p}\) has wall value one. On a paired alphabet with one free letter its value is \(\ell(p)\), because every paired interaction cancels and only the unmatched diagonal ratio remains. Thus

\[
\begin{aligned}
[h^{-m}]\mathcal I_{2m}[F](x,x/p)
&=\frac{\mathscr D_{2m}F}{2^m m!},\\
[h^{-m}]\mathcal I_{2m+1}[F](x,x/p)
&=\frac{\ell(p)\mathscr D_{2m+1}F}{2^{m+1}m!}.
\end{aligned}
\tag{28}
\]

For the continued reciprocal period, the variables are \(x'=1/x\), \(y'=p/x\). Its complete wall factor is again one at even rank and now \(-\ell(p)\) at odd rank. Its normal coordinate is

\[
h'=1-x^{-2}=-\frac{h}{1-h},\qquad
(h')^{-m}=(-1)^mh^{-m}(1-h)^m.
\tag{29}
\]

The prefactor \(x^{-2N^2}=(1-h)^{-N^2}\) has constant term one. The same insertion \(F\), evaluated at the original wall, occurs on both sides. Consequently,

\[
\boxed{
[h^{-m}]\mathcal B_{2m}[F](x,x/p)
=\frac{1+(-1)^m}{2^m m!}\mathscr D_{2m}F,}
\tag{30}
\]

\[
\boxed{
[h^{-m}]\mathcal B_{2m+1}[F](x,x/p)
=\frac{(1-(-1)^m)\ell(p)}{2^{m+1}m!}\mathscr D_{2m+1}F.}
\tag{31}
\]

For generic \(p\) and an insertion with nonzero maximal-pair evaluation, the boundary therefore has the full pole order \(m\) when \(N\equiv0,3\pmod4\). For \(N\equiv1,2\pmod4\), its order is at most \(m-1\); no assertion about the next coefficient follows from (30)--(31). In particular,

\[
\boxed{[h^{-2}]\mathcal B_4[1](x,x/p)=\frac14.}
\tag{32}
\]

The same value follows from (18): only \(\mathcal I_2^2\) has order two, and \([h^{-1}]\mathcal I_2=1/2\). Thus all-rank boundary regularity is false for the actual completed vacuum period.

## Physical source and coefficient rate at the top pole

The physical depth-one face differs from (1) by the scalar \((-p)^{N^2}\), since \(D_{1/p}=(-p)^{-N^2}D_p\). Let \(\mathcal S_N(h,p,z;U)\) denote the complete relative source, normalized to one at \(z=0\), and let \(\mathcal A(h,p,z)\) be the full unitary abelian current. Every fixed source coefficient of \(\mathcal S_N\) is a finite Laurent insertion and remains fixed in the reciprocal comparison. Define the physical boundary in this precise sense by

\[
\begin{aligned}
\widehat{\mathcal B}_N^U[f]
&=(-p)^{N^2}\mathcal B_N[f(X_N)\mathcal S_N],\\
\widehat{\mathcal B}_N^{SU}[f]
&=\mathcal A^{-1}\widehat{\mathcal B}_N^U[f],
\qquad X_N=p_1(U)p_{-1}(U).
\end{aligned}
\tag{33}
\]

Equation (33) compares the original physical insertion against the two kernels; it does not reciprocally redefine that insertion or identify two independently specialized physical indices.

The [full-source paired identity](macdonald-paired-color-defect-47.md#exact-collapsed-identity) implies that \(\mathcal S_N\) is one on a fully paired wall alphabet. With one free letter, it is the rank-one relative source \(\mathcal A(0,p,z)/\mathcal A(0,p,0)\). Moreover \(X_N=0\) or \(1\), respectively. The zero-source abelian scalar is

\[
\mathcal A(0,p,0)=\frac{p(1-p)}{2(1+p)}=-\frac{p\ell(p)}2.
\tag{34}
\]

Equations (30)--(34) therefore retain every source coefficient and give

\[
\boxed{
\begin{aligned}
[h^{-m}]\widehat{\mathcal B}_{2m}^U[f]
&=\frac{(1+(-1)^m)p^{N^2}}{2^m m!}f(0),\\
[h^{-m}]\widehat{\mathcal B}_{2m}^{SU}[f]
&=\frac{(1+(-1)^m)p^{N^2}}{2^m m!}
\mathcal A(0,p,z)^{-1}f(0),
\end{aligned}}
\tag{35}
\]

\[
\boxed{
\begin{aligned}
[h^{-m}]\widehat{\mathcal B}_{2m+1}^U[f]
&=\frac{(1-(-1)^m)p^{N^2-1}}{2^m m!}
\mathcal A(0,p,z)f(1),\\
[h^{-m}]\widehat{\mathcal B}_{2m+1}^{SU}[f]
&=\frac{(1-(-1)^m)p^{N^2-1}}{2^m m!}f(1).
\end{aligned}}
\tag{36}
\]

These formulas hold coefficientwise in the complete source. The special-unitary factor is retained before normal extraction; only its wall value is needed at the highest pole.

For the finite window norm

\[
\|G\|_{P,D}=\sum_{e=0}^{D}\sum_{|\nu|\le P}|[p^\nu z^e]G|,
\tag{37}
\]

the fixed-rank Euler-product estimate used in [the fixed-deficit carrier bound](macdonald-fixed-deficit-active-carrier-bound-50.md) applies to \(\mathcal A(0,p,z)^{\pm1}\). The explicit nome shifts in (35)--(36) enlarge a quadratic window by only \(O(N^2)\). Hence, for \(P,D\le L N^2\),

\[
\boxed{
\big\|[h^{-\lfloor N/2\rfloor}]
\widehat{\mathcal B}_N^\star[f]\big\|_{P,D}
\le \exp\!\big(O_L(N\log(N+2))\big)
\max\{|f(0)|,|f(1)|\},\qquad \star=U,SU.}
\tag{38}
\]

The filter may have its original quadratic degree; the highest coefficient uses only these two values. Formula (38) does not estimate all lower polar coefficients. At lower order the charged cluster jets, complementary cycle operators, and their continued periods remain. The vacuum equation (17) and the top coefficient (30)--(38) therefore settle the proposed boundary regularity and highest-pole rate, but do not close the full marked boundary assembly or the entropy statement.
