# Scalar recurrence with its complete forcing

Date: 2026-10-28. Fifteenth analytic batch, after commit `e8f2f40`. Status: an exact all-root coefficient identity, a concrete failure of the proposed scalar-tail sign closure, and an explicitly nonzero complete resonant source datum after the scalar Casimir difference at target charges. The sum of all source orders at the original quadratic target remains uncontrolled. The full unit entry and fifteenth coordination were read. No parameter scan, earlier proof rerun, shared-report edit, or commit was performed. One exact finite-rank symbolic certificate tested the proposed sign mechanism.

## Scope

The established coherent three-charge amplitude and complete unit-root rate in [scalar-convolution-cancellation.md](scalar-convolution-cancellation.md) are inputs. They do not perform the missing scalar extraction at

\[
n=N^2,\qquad
A\sim n,\qquad L\sim bn,\qquad
b=\frac{544}{3375}.
\tag{1}
\]

The identities below retain the polynomial part, every nonunit root, every lower scalar-polynomial layer, the complete physical source, and the original SU factor. They do not supply a new rate for the target window. In particular, the subquadratic size of a recurrence kernel is not a bound for its actual signed forcing.

## Exact finite-difference equation

For supported transverse charge \(\beta=(B,C,D)\), put

\[
H=B+C+D,\qquad \ell=\min(B,C),
\]
\[
F_{N;\beta}(x)
=[u^Bv^Cp^D]I_N(x,u,v,p)
=\frac{B_{N;\beta}(x)}{D_N(x)},
\qquad
D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{2}
\]

The letter is the original balanced one,

\[
q=xuv/p,\qquad
f_m=x^m+(1-x^m)
\left[1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}\right].
\tag{3}
\]

The scalar-harmonic theorem gives an actual polynomial numerator with

\[
K:=\deg B_{N;\beta}\le NH+\ell.
\tag{4}
\]

At \(\beta=(L,L,0)\), its degree is exactly \((2N+1)L\), with leading coefficient one. These are the complete-source degree statements recorded in [long-row-character-asymptotic.md](long-row-character-asymptotic.md).

Write

\[
B_{N;\beta}(x)=\sum_{j=0}^{K}b_jx^j,
\qquad
D_N(x)=\sum_{k=0}^{\sigma_N}d_kx^k,
\qquad
\sigma_N=\frac{N(N+1)}2-1.
\]

With \(c_A=[x^A]F_{N;\beta}\) and \(c_A=0\) for \(A<0\), the exact signed recurrence is

\[
\boxed{
\sum_{k=0}^{\min(\sigma_N,A)}d_kc_{A-k}=b_A.}
\tag{5}
\]

Here \(b_A=0\) only beyond the actual numerator support, not merely beyond its intrinsic regular-source scalar degree. On (1), \(K\asymp N^3\); the target \(A\asymp N^2\) remains inside the possible forcing range.

The finite-difference coefficients themselves satisfy

\[
\sum_k|d_k|\le2^{N-1}.
\tag{6}
\]

This small quadratic cost does not remove \(b_A\) from (5).

## Coherent all-root Green identity

Let

\[
p_N(k)=[x^k]D_N(x)^{-1},\qquad
p_N(k)=0\quad(k<0),\qquad
\epsilon_N=(-1)^{N-1}.
\tag{7}
\]

Thus \(p_N(k)\) counts partitions using parts \(2,\ldots,N\). The reciprocal identity

\[
D_N(x^{-1})=\epsilon_Nx^{-\sigma_N}D_N(x)
\]

gives the full exterior expansion

\[
D_N(x)^{-1}
=\epsilon_N\sum_{k\ge0}p_N(k)x^{-\sigma_N-k}.
\tag{8}
\]

Perform exact polynomial division,

\[
F_{N;\beta}(x)=Q_{N;\beta}(x)+T_{N;\beta}(x),
\tag{9}
\]

where \(Q\) is the whole polynomial quotient and \(T\) is proper. Since every pole of \(F\) is a root of \(D_N\), \(T\) is exactly the sum of the principal parts at **all** scalar roots, including one, with every normal order.

For every \(A\ge0\), the three coefficients are

\[
\boxed{
c_A=\sum_{0\le j\le\min(A,K)}b_jp_N(A-j),}
\tag{10}
\]
\[
\boxed{
[x^A]Q
=\epsilon_N\sum_{A+\sigma_N\le j\le K}
b_jp_N(j-A-\sigma_N),}
\tag{11}
\]
\[
\boxed{
[x^A]T
=\sum_{j\le A}b_jp_N(A-j)
-\epsilon_N\sum_{j\ge A+\sigma_N}
b_jp_N(j-A-\sigma_N).}
\tag{12}
\]

Empty sums are zero. Formula (11) is obtained by retaining every nonnegative exterior power in (8). Thus (12) is a coherent identity for the complete root packet; it does not sum isolated residue bounds. The high-degree forcing in (11) is also the exact polynomial contribution missing from an all-root-only extraction.

The kernels in both directions are subquadratic on the relevant finite range. Indeed,

\[
0\le p_N(k)\le p(k)<e^{3\sqrt{k+1}},
\tag{13}
\]

where the last bound follows by evaluating the Euler partition product at \(e^{-s}\), using \(\log\prod_{j\ge1}(1-e^{-sj})^{-1}<2/s\), and choosing \(s=\sqrt{2/(k+1)}\). For \(A=O(N^2)\), \(H=O(N^2)\), and \(K=O(N^3)\), the largest logarithmic kernel cost in (10)–(12) is \(O(N^{3/2})=o(N^2)\), and the number of forcing terms is polynomial in rank.

This identifies the bottleneck without closing it: the low-degree signed numerator sum in (10) and the reflected high-degree sum in (11) have no proved target-rate estimate. Taking the largest \(|b_j|\) supplies a formal bound, but does not evaluate the coherent forcing or preserve its unknown cancellations.

## A failed uniform-sign closure

One possible closure would have been a fixed sign for \(c_A\) once \(A\) exceeds the intrinsic regular degree \(3L\). Such a sign could turn a real scalar generating-function estimate into a coefficient estimate without replacing \(Q_j\) by separate positive norms. The complete physical source does not have that sign property.

The [exact certificate](../tmp/scalar-sign-certificate.py) evaluates the single case \(N=2,L=2\). It uses the complete regular source at transverse grade four, where all higher Adams modes are absent by exact coefficient support. Its arithmetic is rational. For an \(SL_2\) class function \(V(z)=\sum_jv_jz^j\), the harmonic map used is

\[
\mathcal K_2[V](x)=\sum_{j\ge0}(v_j-v_{j+1})x^j,
\tag{14}
\]

because the spin-\(j\) representation occurs in scalar harmonics at degree \(j\). Applying (14) to the entire extracted regular polynomial gives

\[
\begin{split}
B_{2;2,2,0}(x)={}&1+x-9x^2+19x^3-14x^4+x^5\\
&-3x^6+x^7+2x^8+x^{10}.
\end{split}
\tag{15}
\]

The full coefficient function is \(F=B/(1-x^2)\). Its exact quotient and root packet are

\[
\boxed{
F_{2;2,2,0}(x)
=\bigl(23-21x+14x^2-2x^3-x^5-3x^6-x^8\bigr)
-\frac{22}{1+x}.}
\tag{16}
\]

Thus

\[
c_7=22,\qquad c_8=-23,\qquad
c_A=22(-1)^{A+1}\quad(A\ge9).
\tag{17}
\]

Both signs occur above \(3L=6\), and the polynomial part still changes a coefficient there. The pole at one is absent in this rank-two example; the complete remaining root is precisely what generates the persistent sign alternation.

A small closed comparison shows that parity alone is not the general replacement. At \(N=3,L=1\), the complete transverse regular polynomial is

\[
(1-x^2)\bigl[(1-x)\chi_{\rm adj}^2-\chi_{\rm adj}\bigr].
\]

The scalar harmonic polynomials are

\[
\mathcal K_3[\chi_{\rm adj}]=x+x^2,
\qquad
\mathcal K_3[\chi_{\rm adj}^2]
=1+2x+3x^2+3x^3+x^4.
\]

The latter follows from \(8\otimes8=1\oplus2\cdot8\oplus10\oplus\overline{10}\oplus27\), with exponents three for each ten and \(2,3,4\) for the twenty-seven. Consequently

\[
\boxed{
F_{3;1,1,0}(x)=\frac{1-2x^4-x^5}{1-x^3}.}
\tag{18}
\]

Its three eventual residue classes have coefficients \(1,-2,-1\). A legitimate spectral or finite-difference argument must retain these root phases; a positive scalar kernel does not make the completed scalar coefficient sign definite.

## The folded spectral equation leaves a resonant datum

Introduce a marker only for the complete regular-source exponent:

\[
f_m(z)=x^m+zg_m,
\qquad
I_N(z)=\int_{U(N)}
\exp\!\left[\sum_{m\ge1}\frac{x^m+zg_m}{m}\chi_m(U)\right]dU.
\tag{19}
\]

The physical endpoint is \(z=1\); the SU subtraction is included in \(\chi_m=|\operatorname{Tr}U^m|^2-1\). This marker is linear in the full exponent. It is not assigned an Adams action.

For two independent power-sum alphabets \(p_m,q_m\), consider the complete kernel

\[
K_f=\exp\!\left[\sum_{m\ge1}\frac{f_m}{m}p_mq_m\right].
\]

The cut-and-join operator and the \(SU(N)\) quadratic operator are

\[
\mathcal W=\frac12\sum_{m,n\ge1}
\left[(m+n)p_mp_n\partial_{p_{m+n}}
+mn p_{m+n}\partial_{p_m}\partial_{p_n}\right],
\qquad
\mathcal C=N\mathcal D+2\mathcal W-\frac{\mathcal D^2}{N},
\tag{20}
\]

where \(\mathcal D\) is ordinary degree. Direct differentiation gives the fully retained identity

\[
\boxed{
(\mathcal C_U-\mathcal C_V)K_f
=\sum_{m,n\ge1}(f_{m+n}-f_mf_n)
\bigl(p_mp_nq_{m+n}-p_{m+n}q_mq_n\bigr)K_f.}
\tag{21}
\]

The quadratic eigenvalue is invariant under addition of a full \(SU(N)\) column, so the identity survives complete column folding. Multiplication by the gauge-independent original SU factor also commutes with \(\mathcal C\).

For (19),

\[
f_{m+n}(z)-f_m(z)f_n(z)
=z\bigl(g_{m+n}-x^mg_n-x^ng_m\bigr)-z^2g_mg_n.
\tag{22}
\]

Every term has strictly positive transverse grade, at least \(\min(m,n)\). Thus (21) gives a lower-grade recursion for matrix entries between unequal quadratic eigenvalues. On equal-eigenvalue blocks it is a compatibility equation. In particular, its resonant right-hand side is zero; it is not legitimate to divide those entries by an eigenvalue difference.

Let \(\mathcal P_{\rm res}\) retain **all** equal-eigenvalue blocks of the fully folded kernel operator, including every diagonal. At each fixed physical coefficient the ordinary-degree sums are finite, and

\[
\operatorname{Tr}\mathcal A
=\operatorname{Tr}\mathcal P_{\rm res}\mathcal A.
\tag{23}
\]

Scalar multiplication by \(D_N(x)\) commutes with this projection. Therefore the scalar numerator forcing is a resonant trace datum. The following calculation shows that this datum need not disappear in the target window after the complete Casimir difference.

## Exact scalar occupation identity

For real \(0<x<1\), use the scalar probability measure

\[
d\nu_{N,x}(U)
=\left[\prod_{j=1}^N(1-x^j)\right]
\det(1-x\,U\otimes U^{-1})^{-1}dU,
\]
\[
M_{N,m}(x)=\mathbb E_{\nu_{N,x}}\chi_m(U).
\tag{24}
\]

The scalar Cauchy character expansion and the Weyl determinant express this measure as a mixture of Slater densities with \(N\) occupied distinct levels \(k\in\mathbb Z_{\ge0}\). The occupation set has weight proportional to \(x^{\sum k}\), with partition function

\[
Z_N^{\rm F}(x)=\frac{x^{N(N-1)/2}}{(x;x)_N}.
\tag{25}
\]

No rank, full-column sector, or gauge configuration is discarded in this identity. Let \(n_k\in\{0,1\}\) be the occupation of level \(k\), and put

\[
S_{N,m}(x)=\mathbb E\sum_{k=0}^{m-1}n_k.
\]

For one Slater density,

\[
\mathbb E\bigl[|\operatorname{Tr}U^m|^2\mid(n_k)\bigr]
=N-\sum_{k\ge0}n_kn_{k+m}.
\]

The grand product \(\prod_{k\ge0}(1+y x^k)\), followed by the exact coefficient \([y^N]\), gives

\[
\mathbb E\sum_{k\ge0}n_kn_{k+m}
=N-\frac{S_{N,m}(x)}{1-x^m}.
\]

For example, the required elementary grand-product identity follows by setting \(a=yx^k\), \(t=x^m\) in

\[
\frac{t a^2}{(1+a)(1+ta)}
=\frac{ta/(1+ta)-t a/(1+a)}{1-t}
\]

and summing over \(k\). Consequently the full scalar moment obeys

\[
\boxed{(1-x^m)M_{N,m}(x)=S_{N,m}(x)-(1-x^m).}
\tag{26}
\]

This is an exact finite difference of a fully folded moment, not a replacement by an independent oscillator.

The finite occupation formula is equally explicit. Define

\[
d_{N,j}=jN-\frac{j(j+1)}2,
\qquad
R_{N,j}(x)=
\frac{\prod_{r=N-j+1}^N(1-x^r)}{1-x^j},
\qquad1\le j\le N.
\tag{27}
\]

The numerator contains a factor with index divisible by \(j\), so \(R_{N,j}\) is a polynomial of degree \(d_{N,j}\), with constant coefficient one and highest coefficient \((-1)^{j-1}\). Expanding the occupation factor \(yx^k/(1+yx^k)\) and extracting \([y^N]\) proves

\[
\boxed{
S_{N,m}(x)
=N-\sum_{j=1}^N(-1)^{j-1}
x^{jm-d_{N,j}}R_{N,j}(x).}
\tag{28}
\]

For \(m>N\), every displayed power is nonnegative. For smaller \(m\), negative powers in this finite formula cancel. The scalar-harmonic interpretation also gives the polynomial degree bound

\[
\deg M_{N,m}\le(N-1)m,
\tag{29}
\]

since the Adams character \(\chi_m\) is a virtual summand of the \(m\)-fold adjoint tensor power. All identities first hold on the strict positive scalar interval and then as their exact rational or polynomial continuations.

## A surviving target-grade resonant forcing

Let

\[
B_{N,L}^{[1]}(x)
=D_N(x)[u^Lv^Lp^0][z]I_N(z).
\tag{30}
\]

The complete first regular-source coefficient, including every divisor mode and the original SU subtraction, is

\[
\boxed{
B_{N,L}^{[1]}(x)
=-\sum_{m\mid L}\frac{x^{L-m}(1-x^{2m})}{m}
M_{N,m}(x).}
\tag{31}
\]

This follows by the exact transverse extraction in the coherent-convolution note. Combining (26) and (28) gives its complete finite expression

\[
\begin{aligned}
B_{N,L}^{[1]}(x)
={}&-\sum_{m\mid L}\frac{x^{L-m}(1+x^m)}m
(N-1+x^m)\\
&+\sum_{m\mid L}\sum_{j=1}^N
\frac{(-1)^{j-1}}m
x^{L+(j-1)m-d_{N,j}}(1+x^m)R_{N,j}(x).
\end{aligned}
\tag{32}
\]

Choose a prime integer \(P>544\), and set

\[
L=544P,\qquad A=3375P,\qquad
N=\left\lceil\sqrt{3375P}\right\rceil.
\tag{33}
\]

For every sufficiently large such prime, the exact forcing coefficient is

\[
\boxed{[x^A]B_{N,L}^{[1]}(x)=\frac2P\ne0.}
\tag{34}
\]

Here is the full divisor and occupation check. The divisors of \(L\) are exactly \(e\) and \(eP\), with \(e\mid544\).

* For \(m=e\le544\), equations (29) and (31) give degree at most \(L+Nm\). This is below \(A\) for sufficiently large \(P\).
* For \(m=eP\), the first line of (32) has degree at most \(2L<A\). In the second line, the two polynomial supports are
    \[
    [L+(j-1)m-d_{N,j},\ L+(j-1)m],
    \qquad
    [L+jm-d_{N,j},\ L+jm].
    \tag{35}
    \]
    Since \(d_{N,j}\le jN\) and \(P/N\to\infty\), only bounded \(j\) can meet \(A\). More explicitly, once \(P>2N\), any such \(j\) is at most \(5664\). Their support widths are then smaller than \(P\) for sufficiently large \(P\).
* Every upper endpoint in (35) is an integer multiple of \(P\). Therefore a support can contain \(A\) only when its upper endpoint is exactly \(A\). This requires \(e\mid3375-544=2831\). Since \(544=2^5\cdot17\), \(2831=19\cdot149\), their greatest common divisor is one. Thus only the mode \(m=P\) survives.
* Its two contributing indices are \(j=2832\) and \(j=2831\), respectively. Both lie below \(N\) eventually. The highest coefficient of \((-1)^{j-1}R_{N,j}\) is one, so each contributes exactly \(1/P\).

This proves (34) after the **entire** divisor sum and the **entire** occupation sum have been included. It is not the coefficient of a selected uncompleted scalar pole.

The charges in (33) satisfy

\[
\frac{(A,L,L,0)}{N^2}
\longrightarrow\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad 2L<N^2.
\tag{36}
\]

Thus (34) is an actual target-window source-order datum of the original coefficient array. On these charges, the physical endpoint of the complete scalar-pole carrier equals that array. The marker resolves its exact coefficient formula after this identification; no auxiliary scalar-pole prescription at \(z\ne1\) is assumed. The construction uses an unbounded integer-rank subsequence and makes no all-rank entropy lower claim.

By (23), the forcing in (34) belongs to the resonant **trace datum** after the full scalar Casimir difference. It is not a nonzero resonant projection of the right side of (21), which must vanish. The distinction matters: positive transverse grade makes the unequal-eigenvalue entries recursively accessible, but it does not set the target-grade diagonal trace to zero.

The magnitude \(2/P\) itself has zero quadratic rate. Every regular-source order at least two remains in the physical endpoint \(z=1\), and can cancel this term. The calculation therefore identifies a genuine surviving resonant input to the proposed closure, not a positive-index contribution or a pressure obstruction.

## Current limitation

Equations (5) and (10)–(12) preserve the complete original coefficient, its entire root packet, and its polynomial forcing. The sign examples rule out one proposed way of using the established real scalar amplitudes to control those coefficients. Equations (26)–(34) complete the first-source-order scalar pairing and show that an actual resonant trace forcing survives at target charges even after \(D_N\) is applied. These results give neither a pressure lower bound, a counterexample to the entropy proposition, nor a new upper rate.

The missing estimate remains a signed bound for the actual numerator forcing summed over **all** source orders in the quadratic scalar range, or an equivalent coherent bound for both sums in (12) together with (11). The polynomial degree \(O(N^3)\), the zero unit-root rate, the subquadratic Casimir kernels, and off-resonant spectral inversion do not supply that estimate. No automatic vanishing of the resonant forcing can be used in place of it.
