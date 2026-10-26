# Scalar crossing-current coefficient norm

Date: 2026-10-27. Batch 52. The normalized exterior determinant has a coefficient-norm bound \(N!\) after its permutation average, uniformly in every gauge Fourier mark. Summing the complete proper-string current costs at most \(2^{N-1}N!=e^{O(N\log N)}\). Thus the determinant and its moving scalar poles do not themselves cause a quadratic exponential loss in this coefficient norm. The proof identifies their exact polynomial coefficients with graded characters of the symmetric-group coinvariant algebra.

Together with the [long-string source factor](scalar-long-string-source-factor-52.md), this confines the difficult mass comparison to the physical source and its gauge projection. The source factor involving strings longer than \(L\), as well as its inverse, has weighted coefficient norm \(e^{O(N^2/L)}\). Those bounds are invertible on the complete space of marked currents. They do not supply an inverse on the original gauge-projected index. An actual two-scalar face exhibits a quadratic exponential gap between the source norm and the physical numerator norm, so the kernel bound cannot simply be reversed. The required four-charge pressure capture remains open.

The [entry](../ENTRY.md) was reread in full; the Markdown style skill is used. The scalar crossing formula and normalization are taken from [the complete exterior current](scalar-exterior-reciprocal-current-51.md). The old edge-flow proof in [scalar-chain-continuation.md](scalar-chain-continuation.md) is an input, not a new continuation claim. All ranks \(N\ge2\), both parity subsequences, the SU adjoint source, and the original four-charge grading are retained.

## Exact marked determinant

Let \(\ell=(\ell_1,\ldots,\ell_k)\) be a composition of \(N\), and put

\[
E_N=\frac{N(N-1)}2,
\qquad
K^\ell_{ab}(x,z)=\frac1{1-x^{\ell_a}z_a/z_b}.
\]

For a finite Laurent polynomial \(A(x,z)\), define the normalized exterior functional

\[
\mathcal T_\ell[A]
=(x;x)_N x^{-E_N}
\operatorname{CT}_z\!\left(\det K^\ell(x,z)A(x,z)\right),
\qquad |x|>1.
\tag{1}
\]

The constant term is the actual common-circle exterior integral. Each transverse coefficient of the physical source is a finite Laurent polynomial, so (1) applies to it directly.

Consider the permutation term \(\sigma\in S_k\) and a monomial \(x^s z^\nu\). Its exterior geometric expansion has indices \(m_a\ge1\), and the gauge balance equations are

\[
m_a-m_{\sigma^{-1}(a)}=\nu_a.
\tag{2}
\]

There is no contribution unless \(\sum_{a\in c}\nu_a=0\) on every cycle \(c\) of \(\sigma\). When this condition holds, choose the unique integer solution \(h_a\) of (2) whose minimum on each cycle is zero. Then every solution is \(m_a=h_a+t_c\), \(t_c\ge1\), on that cycle. Define

\[
L_c=\sum_{a\in c}\ell_a,
\qquad H_{\ell,\sigma}(\nu)=\sum_a\ell_a h_a\ge0.
\tag{3}
\]

The lengths \(L_c\) form a partition \(\lambda\vdash N\). Summing the geometric variable \(t_c\) on each cycle gives

\[
\boxed{
\mathcal T_{\ell,\sigma}[x^s z^\nu]
=x^{s-E_N-H_{\ell,\sigma}(\nu)}Q_\lambda(x),
\qquad
Q_\lambda(x)=\frac{\prod_{j=1}^N(1-x^j)}
{\prod_{c\in\operatorname{cycle}(\sigma)}(1-x^{L_c})}.
}
\tag{4}
\]

The left side includes the determinant sign of \(\sigma\). To check that no extra sign is missing, each exterior entry supplies a minus sign; conversion of the cycle denominators from \(1-x^{-L_c}\) to \(1-x^{L_c}\) supplies one more per cycle. Their product with \(\operatorname{sgn}\sigma=(-1)^{k-\#c}\) is one.

The quotient \(Q_\lambda\) is an integral polynomial. For each cyclotomic factor \(\Phi_d\), the denominator multiplicity is the number of cycle lengths divisible by \(d\), which is at most \(\lfloor N/d\rfloor\), the multiplicity in the numerator. Moreover

\[
\deg Q_\lambda=\frac{N(N+1)}2-N=E_N,
\qquad Q_\lambda(0)=1.
\tag{5}
\]

Thus each marked permutation contribution is a translate of a polynomial supported in an interval of width exactly \(E_N\). Its largest scalar exponent is \(s-H_{\ell,\sigma}(\nu)\le s\). The translation can be large and negative; (5) is not a statement that the original physical scalar charge is small.

## Coinvariant norm bound

Let \(\mathcal R_N=\mathbb C[t_1,\ldots,t_N]/(e_1,\ldots,e_N)\) be the symmetric-group coinvariant algebra. For a permutation \(w\in S_N\) with cycle lengths \(\lambda\), its graded trace is

\[
\sum_{j\ge0}x^j\operatorname{tr}(w\mid\mathcal R_{N,j})
=Q_\lambda(x).
\tag{6}
\]

This formula is recorded in [Morita–Nakajima, Section 2](https://www-igm.univ-mlv.fr/~fpsac/FPSAC03/ARTICLES/12.pdf). It also follows directly from the invariant regular sequence: the polynomial-ring trace is \(\det(1-xw)^{-1}=\prod_c(1-x^{L_c})^{-1}\), and the invariant Koszul generators of degrees \(1,\ldots,N\) multiply it by \(\prod_j(1-x^j)\). The common zero of these elementary symmetric polynomials is the origin, so this is the finite complete-intersection quotient. Its Hilbert series is \(\prod_{j=1}^N(1+x+\cdots+x^{j-1})\), and its dimension is \(N!\).

Each graded piece is a representation of a finite group. Hence the absolute value of its character is at most its dimension. Equation (6) therefore proves

\[
\boxed{\|Q_\lambda\|_1\le N!\qquad(\lambda\vdash N).}
\tag{7}
\]

For a Laurent series define the coefficient norm

\[
\|A\|_r=\sum_{s,\nu}|[x^s z^\nu]A|r^s,
\qquad r\ge1.
\tag{8}
\]

Additional nonnegative weights on the unchanged original transverse labels may be included throughout. The support (5), the nonnegativity of \(H\), and (7) imply

\[
\|x^{s-E_N-H}Q_\lambda\|_r
\le r^sN!.
\]

Summing all compatible permutation terms yields the operator estimate

\[
\boxed{
\frac1{k!}\|\mathcal T_\ell[A]\|_r\le N!\|A\|_r.
}
\tag{9}
\]

This is a bound for the complete coefficient norm after the actual gauge constant term. It is uniform in the mark \(\nu\), the scalar monomial degree, the composition, and \(r\ge1\). It contains no inverse distance to a scalar root. Absolutely convergent series follow by completion in the norm (8).

The physical proper-string current is

\[
\mathcal C_N
=\sum_{k=1}^{N-1}\frac{(-1)^{N-k}}{k!}
\sum_{\substack{\ell_1+\cdots+\ell_k=N\\\ell_a\ge1}}
\mathcal T_\ell[A_\ell],
\tag{10}
\]

where \(A_\ell\) is the complete signed physical insertion evaluated on the strings of \(\ell\). There are \(2^{N-1}-1\) proper compositions. Consequently

\[
\boxed{
\|\mathcal C_N\|_r
\le (2^{N-1}-1)N!\max_\ell\|A_\ell\|_r.
}
\tag{11}
\]

For the complete physical numerator, include the all-singleton exterior term; the same estimate holds with \(2^{N-1}N!\). Signs in (10) are retained in its definition and are discarded only for this upper bound. Equation (11) does not imply a matching lower bound for any individual composition or for the signed sum.

## Regulator and long string

The boundary problem uses scalar radii \(r_- =e^{-\kappa/N^2}\). At transverse cutoff \(K\le B N^2\), the exact scalar-degree bound gives \(\deg P_{N,\beta}\le (N+1)K\). Moving the scalar coefficient norm to \(r_+=e^{\kappa/N^2}\) therefore costs at most

\[
\exp\!\left(\frac{2\kappa(N+1)K}{N^2}\right)
=e^{O_{B,\kappa}(N)}.
\tag{12}
\]

Thus (11) can be used on the exterior side without changing the quadratic pressure of the actual scalar polynomial at this cutoff. The original transverse labels are not specialized. The scalar denominator and its inverse have their separate subexponential prefix bounds; they do not provide the missing cutoff.

There are only polynomially many original four-charge coefficients in this transverse cutoff and the exact scalar support \(a_1\le(N+1)K\). The weighted coefficient \(\ell^1\) norm and the square root of the weighted \(\ell^2\) norm consequently differ by at most a polynomial in \(N\). Thus using a coefficient norm here does not introduce a different quadratic pressure for the actual polynomial. The additional gauge marks and composition labels in the intermediate upper bound remain the separate issue.

If every string length in \(\ell\) is at most \(L\), a residual source monomial at transverse charge \(\beta=(b,c,d)\) and degree \(K=b+c+d\) has scalar exponent at most

\[
S_\beta+(L-1)K,
\qquad S_\beta=K+\min(b,c)\le2K.
\tag{13}
\]

The string evaluation of each adjoint factor adds at most \(L-1\) to its intrinsic scalar degree, and there are at most \(K\) such factors. By (4), integration cannot increase this upper scalar degree. Hence every contribution at scalar charge above \((L+1)K\) belongs to a composition containing a string longer than \(L\).

For such a composition, the companion [source-factor theorem](scalar-long-string-source-factor-52.md) writes

\[
A_\ell=A_{\ell,\mathrm{short}}\,\mathcal E_{\ell,L}.
\tag{14}
\]

Both orientations of every pair incident to a long string are included in \(\mathcal E\), and the SU singlet subtraction stays in \(A_{\ell,\mathrm{short}}\). If \(k_L\) is the number of long strings, the exact grouped endpoint count is

\[
Q_{\ell,L}
=2\sum_{(a,b):\ \ell_a>L\ \mathrm{or}\ \ell_b>L}
\min(\ell_a,\ell_b)
\le4Nk_L\le\frac{4N^2}{L+1}.
\tag{15}
\]

At any fixed strict transverse radii, including the boundary benchmark with its \(O(N^{-2})\) shifts, the complete weighted coefficient norms obey

\[
\boxed{
\|\mathcal E_{\ell,L}^{\pm1}\|_{r_+,\mathrm{transverse}}
\le\exp\!\left(\frac{C N^2}{L+1}\right).
}
\tag{16}
\]

Combining (11), (14), and (16) gives a genuine upper estimate for the complete long-string current in terms of the short-source coefficient norm, with loss \(C N^2/(L+1)+O(N\log N)\). Thus long-string source dressing itself can carry only a vanishing additional quadratic pressure as \(L\to\infty\).

This statement remains an upper estimate before the required physical comparison. Although the short source has the degree bound (13), its determinant image can include negative scalar translates \(-H\), and the factor \(\mathcal E\) carries nonzero gauge Fourier marks. Multiplication by \(\mathcal E^{-1}\) is invertible on the full marked-current space, as proved in the companion note. It does not commute with the physical zero-mark projection or with the signed sum (10). No inequality comparing its complete marked norm to an original four-charge prefix is established here.

## Actual source-to-index norm loss

The failure of a reverse kernel estimate can already be seen on an exact physical face. Take the semigroup face \(v=p=q=0\), keeping the independent original variables \((x,u)\). Equivalently retain the original coefficients with \(a_3=a_4=0\); no substitution into the formal quotient \(q=xuv/p\) at \(p=0\) is needed. Then

\[
f=x+u-xu,
\qquad g=(1-x)u,
\qquad W_N(x,u;z)=\operatorname{PE}[(1-x)u\chi_{\rm adj}(z)].
\tag{17}
\]

Use the complete coefficient norm with scalar radius \(r\), transverse radius \(t\in(0,1)\), and all gauge Laurent coefficients. Every coefficient of scalar degree \(j\) in this source has the same sign \((-1)^j\). Therefore its norm is exact:

\[
\boxed{
\|W_N\|_{r,t}
=\left(\frac{1+rt}{1-t}\right)^{N^2-1}.
}
\tag{18}
\]

At \(r=e^{\kappa/N^2}\), this has strictly positive quadratic rate \(\log((1+t)/(1-t))\).

The physical normalized numerator has a different rate. The exact two-scalar formula quoted in [scalar-module.md](scalar-module.md) gives

\[
P_N^U(x,u)
=\sum_{\ell=0}^N
\frac{u^\ell\prod_{j=N-\ell+1}^N(1-x^j)}{(u;u)_\ell}.
\tag{19}
\]

At the same radii,

\[
\begin{aligned}
\|P_N^U\|_{r,t}
&\le\frac{e^{\kappa(N+1)/(2N)}}{(t;t)_\infty}
\sum_{\ell=0}^N(2t)^\ell\\
&=\exp[O_{t,\kappa}(N)].
\end{aligned}
\tag{20}
\]

The SU numerator equals \((1-u)(1-xu)^{-1}P_N^U\), whose extra coefficient norm is at most \((1+t)/(1-rt)\), bounded independently of sufficiently large \(N\). It therefore also has zero quadratic rate. Moving to the interior scalar regulator and dividing by \(D_N\) costs at most \(e^{O(N\log N)}\), so the original physical index has zero rate in this norm as well.

Equations (18)–(20) preserve the actual source, its fermionic signs, and the original face charge labels. They show that the normalized gauge functional can remove an entire quadratic exponent. This is an obstruction to reversing (9) on the physical source family; it is not a counterexample to pressure capture, nor a proof that the same loss occurs at the interior transverse benchmark. In particular, a small norm for an invertible dressing factor cannot by itself replace the missing comparison after gauge projection.

## Remaining pressure comparison

The determinant conditioning is now explicit and subexponential. Long-string source dressing adds at most \(O(1/L)\) to the quadratic pressure. The unproved step is a bound for the complete signed physical projection that relates the full marked short-source family to

\[
\sum_{\substack{a_1\le R N^2\\a_2+a_3+a_4\le R N^2}}
|c_N(a)|^2e^{-2b_N\cdot a}
\]

at some fixed \(R\), with a loss tending to zero as \(R\to\infty\). The norm bounds above retain all marks while obtaining their upper estimates, but provide no lower bound for that zero-mark, signed, original-charge projection. Such a comparison, or a different argument controlling its cancellations, is still required for pressure capture.
