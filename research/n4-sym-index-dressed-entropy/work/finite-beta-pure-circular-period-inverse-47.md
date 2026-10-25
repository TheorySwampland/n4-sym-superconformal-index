# A uniform inverse for the consecutive-grid circular period matrix

Date: 2026-10-25. The bare circular period matrix for the consecutive-grid pattern has a uniform coercive inverse in the discrete strain norm. The proof uses its exact two-sawtooth Fourier representation and a Cesàro-operator estimate. It does not assume that the signed quadratic form is positive or that the spectrum is real.

The result resolves the bare circular obstruction left in [the spectral note](finite-beta-pure-period-spectrum-46.md), for this alternative protected pattern. The physical endpoint motion and complete analytic source still require the perturbation estimate described at the end.

## The matrix and its norm

Let \(M\ge3\), \(J=2M-3\), and take the ordered seams

\[
x=(a_1,b_1,a_2,b_2,\ldots,a_{M-2},b_{M-2},a_{M-1}),
\qquad
a_p=\frac pM,
\quad b_p=\frac p{M-1}.
\tag{1}
\]

The charges are \(\sigma_j=(-1)^{j+1}\), with total charge one. Zero is a regular wrapped point. Define

\[
L(x)=\log|2\sin\pi x|,
\qquad
(KU)_j=\sum_{k\ne j}\sigma_kL(x_j-x_k)(U_j-U_k),
\qquad
B=I-\frac i\pi K.
\tag{2}
\]

Set \(x_{J+1}=x_1+1\), \(U_{J+1}=U_1\), and \(g_j=x_{j+1}-x_j\). On endpoint vectors modulo common translation, use

\[
\langle U,V\rangle_X
=\sum_{j=1}^J\frac{\overline{U_{j+1}-U_j}(V_{j+1}-V_j)}{g_j},
\qquad X(U)^2=\langle U,U\rangle_X.
\tag{3}
\]

The wrapped gap is \(2/M\), and the smallest gap is \(1/[M(M-1)]\). Both are included in (3).

Put

\[
v_*=1+\sqrt{1+\frac{\pi^2}{6}}
=2.62632532626416\ldots,
\qquad
c_*=1-\frac{v_*}{\pi}
=0.164014684315248\ldots.
\tag{4}
\]

The result is

\[
\boxed{
|\operatorname{Im}\langle U,KU\rangle_X|
\le v_*X(U)^2,
\qquad
\operatorname{Re}\langle U,BU\rangle_X
\ge c_*X(U)^2.
}
\tag{5}
\]

Consequently \(B\) is invertible on the translation quotient, with

\[
\boxed{
X(B^{-1}V)\le c_*^{-1}X(V),
\qquad c_*^{-1}=6.09701505798058\ldots.
}
\tag{6}
\]

These constants are independent of \(M\). Since \(B\mathbf1=\mathbf1\), the full finite matrix is nonsingular as well. Every eigenvalue of \(K\) lies in \(|\operatorname{Im}\lambda|\le v_*<\pi\).

## The exact circular strain reduction

Let \(u\) be the periodic piecewise linear interpolant of \(U\), and set \(f=u'\). Thus \(f\) has zero mean and \(\|f\|_2=X(U)\). Define

\[
\begin{aligned}
\mu&=\sum_j\sigma_j\delta_{x_j},\\
g(x)&=\sum_j\sigma_jL(x-x_j),\\
F(x)&=\sum_j\sigma_jL(x-x_j)[u(x)-U_j],\\
(Af)(x)&=\sum_j\sigma_j\pi\cot\pi(x-x_j)[u(x)-U_j].
\end{aligned}
\tag{7}
\]

At each seam the vanishing displacement difference cancels its own logarithm. Hence \(F(x_j)=(KU)_j\). On every open band, \(F'=g f+Af\). Since \(f\) is constant on that band,

\[
\boxed{
\langle U,KU\rangle_X
=\int_0^1g(x)|f(x)|^2dx+\langle f,Af\rangle_{L^2}.
}
\tag{8}
\]

The first term is real. This is an exact finite-dimensional identity, including the band through the regular point zero.

For the consecutive grids,

\[
q(x)=\lfloor Mx\rfloor-\lfloor(M-1)x\rfloor\in\{0,1\},
\qquad
d(x)=x-q(x)=\{Mx\}-\{(M-1)x\},
\qquad
\mu=1-d'.
\tag{9}
\]

Use Fourier modes \(e^{2\pi inx}\), with
\(\widehat L_n=-1/(2|n|)\) for \(n\ne0\). The uniform part of \(\mu\) contributes the selfadjoint multiplier \(1/(2|n|)\) to \(A\). The variable part has matrix entries

\[
A_{mn}^{\rm var}
=\pi i\,
\frac{|m-n|-(m-n)\operatorname{sgn}m}{n}\,
d_{m-n},
\qquad m,n\ne0.
\tag{10}
\]

For example, (10) follows by inserting one mode of \(d\) and one mode of \(f\) into (7), using that \(\pi\cot\pi x\) has multiplier \(-i\pi\operatorname{sgn}n\). The coefficient is zero when \(m\) and \(n\) have opposite signs.

On positive frequencies, the Hermitian skew part is therefore

\[
\left.\frac{A-A^*}{2i}\right|_{H_+}
=\pi C_d,
\qquad
(C_d)_{mn}
=\left(1-\frac{\min(m,n)}{\max(m,n)}\right)d_{m-n}.
\tag{11}
\]

The negative-frequency block is the conjugate counterpart, with the opposite sign. The mean output of \(A\) does not enter the quadratic form because \(f\) has zero mean. The remaining task is the operator bound \(\pi\|C_d\|\le v_*\).

## A uniform sawtooth estimate

Write \(s_L(x)=\{Lx\}\) for a positive integer \(L\). Its nonzero Fourier coefficients are

\[
(s_L)_n=
\begin{cases}
-L/(2\pi i n),&L\mid n,\\
0,&L\nmid n.
\end{cases}
\tag{12}
\]

Consequently \(C_{s_L}\) splits into residue classes modulo \(L\). In the class \(n=r+kL\), \(1\le r\le L\), \(k\ge0\), put \(\alpha=r/L\). The block is

\[
\left.C_{s_L}\right|_r=-\frac1{2\pi i}V_\alpha,
\qquad
(V_\alpha)_{kl}=
\begin{cases}
\dfrac{\operatorname{sgn}(k-l)}{\max(k+\alpha,l+\alpha)},&k\ne l,\\
0,&k=l,
\end{cases}
\qquad 0<\alpha\le1.
\tag{13}
\]

We prove the uniform estimate

\[
\boxed{\|V_\alpha\|\le v_*.}
\tag{14}
\]

First consider the generalized Cesàro matrix on indices \(n,k\ge0\),

\[
(C_\beta a)_n=\frac1{n+\beta}\sum_{k=0}^n a_k,
\qquad \beta\ge1.
\tag{15}
\]

For a finitely supported sequence, put \(S_n=\sum_{k=0}^n a_k\). Summation by parts gives

\[
\begin{aligned}
2\operatorname{Re}\langle a,C_\beta a\rangle
-\|C_\beta a\|_2^2
={}&\sum_{n\ge0}\frac{|a_n|^2}{n+\beta}\\
&-\sum_{n\ge0}
\frac{|S_n|^2}{(n+\beta)^2(n+\beta+1)}.
\end{aligned}
\tag{16}
\]

By Cauchy–Schwarz,

\[
|S_n|^2\le(n+1)\sum_{k\le n}|a_k|^2
\le(n+\beta)\sum_{k\le n}|a_k|^2.
\tag{17}
\]

After summing the telescoping weight \(1/[(n+\beta)(n+\beta+1)]\), the second term in (16) is at most the first. Hence

\[
\|C_\beta-I\|\le1,
\qquad
\|C_\beta-C_\beta^*\|\le2.
\tag{18}
\]

The submatrix of \(V_\alpha\) on \(k,l\ge1\) is \(C_{\alpha+1}-C_{\alpha+1}^*\), after reindexing, and thus has norm at most two. Its coupling to index zero is the vector \(r\) with

\[
r_n=\frac1{n+\alpha},\quad n\ge1,
\qquad
\|r\|_2^2\le\sum_{n\ge1}\frac1{n^2}=\frac{\pi^2}{6}.
\tag{19}
\]

Because \(V_\alpha\) is skew-adjoint, its norm is the norm of the Hermitian matrix \(iV_\alpha\). For a vector \((a,v)\), the absolute quadratic form is bounded by

\[
2\|r\|_2|a|\|v\|_2+2\|v\|_2^2.
\tag{20}
\]

The largest eigenvalue of the scalar comparison matrix
\(\begin{pmatrix}0&\|r\|_2\\\|r\|_2&2\end{pmatrix}\)
is \(1+\sqrt{1+\|r\|_2^2}\). This proves (14). In particular,

\[
\boxed{
\|C_{s_L}\|\le\frac{v_*}{2\pi}
\quad\text{for every positive integer }L.
}
\tag{21}
\]

## Completion of the bare inverse

Equation (9) gives \(d=s_M-s_{M-1}\). Linearity and (21) imply

\[
\pi\|C_d\|
\le\pi\bigl(\|C_{s_M}\|+\|C_{s_{M-1}}\|\bigr)
\le v_*<\pi.
\tag{22}
\]

Combine (8), (11), and (22) to obtain the first inequality in (5). The second follows from

\[
\operatorname{Re}\langle U,BU\rangle_X
=X(U)^2+\frac1\pi\operatorname{Im}\langle U,KU\rangle_X.
\tag{23}
\]

Cauchy–Schwarz and finite dimensionality give (6). In particular, no real-spectrum assertion is needed. The two exact zero modes of \(K\) identified in the preceding note merely become eigenvectors of \(B\) with eigenvalue one.

## The perturbation required by the physical contour

Let \(\widetilde B\) be the complex period operator for the actual moved interfaces and complete source, normalized to send common translations to common translations. If

\[
\|\widetilde B-B\|_{X\to X}<c_*,
\tag{24}
\]

then

\[
\operatorname{Re}\langle U,\widetilde BU\rangle_X
\ge\bigl(c_*-\|\widetilde B-B\|_{X\to X}\bigr)X(U)^2,
\tag{25}
\]

and the actual complex period map is nonsingular modulo translation.

The normalization in (24) matters. In the notation of [the native period reduction](finite-beta-pure-contour-period-kernel-46.md), the matrix suitable for the translation quotient is

\[
\boxed{
B_{\rm per}=(I+D)^{-1}B_{\rm eff}=-Q^{-1}D\Psi.
}
\tag{26}
\]

It satisfies \(B_{\rm per}\mathbf1=\mathbf1\). The raw matrix \(B_{\rm eff}\) instead sends \(\mathbf1\) to \((I+D)\mathbf1\), which need not be constant. Estimating its quotient seminorm without this distinction would not establish (24).

The bound (24) is a separate complete-source statement. Physical \(\delta=0\) does not remove the analytic source. Its derivative can create low Fourier modes even though the real consecutive-grid baseline has an exact low-frequency gap. The theorem proved here is the uniform bare circular inverse, with an explicit positive perturbation margin; it does not by itself assert the physical determinant or the particle theorem.
