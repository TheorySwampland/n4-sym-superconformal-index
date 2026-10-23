# Multiplicity of the degenerate two-color cell

Date: 2026-10-23. Fix positive integers \(n\le k\), and impose the monic cell equation
\[
E_{n,k}(A,B)=z(AB)''-(n-1)A'B-(2n+k-1)AB'=0.
\]
In the scale chart \(B(0)=-1\), the degenerate cell
\[
A=z^n,\qquad B=z^k-1
\]
is an isolated scheme point of exact local length
\[
\boxed{\frac{k}{\gcd(n,k)}.}
\]
For \(n<k\), a one-variable reduction has a strictly positive first allowed coefficient after the sign convention below. The proof uses a positive coefficient recursion and the finite rotation symmetry. It does not assume that a generic critical-point count remains valid at the physical parameter. The new deduction awaits separate independent review.

## Deficit coordinate

Write
\[
A(z)=z^n+\sum_{p=1}^na_pz^{n-p},\qquad
B(z)=z^k+\sum_{q=1}^{k-1}b_qz^{k-q}-1.
\tag{1}
\]
Use \(a_0=b_0=1\) and \(b_k=-1\). The coefficient of \(z^{n+k-h-1}\) in \(E_{n,k}\) is
\[
-\sum_{\substack{0\le p\le n,\ 0\le q\le k\\p+q=h}}
W(p,q)a_pb_q,
\qquad 1\le h\le n+k-1,
\tag{2}
\]
where
\[
\begin{aligned}
W(p,q)
&=(n+2k)p+kq-(p+q)^2\\
&=p(n-p)+(k-q)(2p+q).
\end{aligned}
\tag{3}
\]
The coefficients of the two excluded extreme deficits \(h=0,n+k\) vanish identically.

Formula (3) proves \(W\ge0\) throughout the coefficient rectangle. Its only zeros there are
\[
(p,q)=(0,0),\ (0,k),\ (n,k).
\tag{4}
\]
Equivalently, \(W\) is concave on the rectangle, and its four corner values are \(0,0,0,2nk\); the displayed decomposition also proves the strict statement needed below.

Suppose first that \(n<k\). Set
\[
u=-a_n,\qquad
a_p=-\alpha_p\ (1\le p<n),\qquad
\alpha_n=u,\qquad b_q=\beta_q\ (1\le q<k).
\tag{5}
\]
The functions \(\alpha_p,\beta_q\) will be solved near \(u=0\), with zero constant terms. The minus sign on the \(A\) coefficients makes all remaining nonlinear terms positive in the recursions.

## Analytic elimination

For the deficits \(h=k+p\), \(1\le p<n\), equation (2) is equivalent to
\[
\boxed{
p(n-p)\alpha_p
=
\sum_{\substack{p<i\le n\\j=k+p-i}}
W(i,j)\alpha_i\beta_j .
}
\tag{6}
\]
Every \(j\) in this sum lies in \(1,\ldots,k-1\).

For the deficits \(1\le h<k\), the equation is
\[
\boxed{
h(k-h)\beta_h
=
h(n+2k-h)\alpha_h
+
\sum_{\substack{i+j=h\\i,j\ge1,\ i\le n}}
W(i,j)\alpha_i\beta_j,
}
\tag{7}
\]
where \(\alpha_h=0\) when \(h>n\), and \(\alpha_n=u\).

The \(n-1\) equations (6) and \(k-1\) equations (7) determine the \(n+k-2\) unknown coefficients other than \(a_n\). Their derivative at the degenerate point is invertible: first (6) determines every \(\alpha_p\), \(p<n\), and then (7) determines every \(\beta_h\). Each diagonal coefficient is strictly positive. The holomorphic implicit-function theorem therefore supplies unique convergent series
\[
\alpha_p(u),\qquad \beta_q(u)
\tag{8}
\]
in a neighborhood of zero.

All coefficients of all these series are nonnegative real numbers. To prove this, proceed in order of the power of \(u\). Every nonlinear product in (6) and (7) has two factors with zero constant term, so its coefficient at order \(r\) depends only on coefficients of orders below \(r\). Equation (6) first determines the order-\(r\) coefficient of each \(\alpha_p\) by a sum of nonnegative known coefficients divided by \(p(n-p)>0\). Equation (7) then determines the order-\(r\) coefficient of each \(\beta_h\) by the same rule, with the newly determined \(\alpha_h\) entering linearly with a positive coefficient. The prescribed \(\alpha_n=u\) starts the induction.

The only unsolved coefficient equation is the deficit \(h=k\). Since
\[
W(p,k-p)=(n+k)p,
\]
its actual coefficient in \(E_{n,k}\), with convention (5), is
\[
(n+k)\mathcal H(u),\qquad
\mathcal H(u)=\sum_{p=1}^np\,\alpha_p(u)\beta_{k-p}(u).
\tag{9}
\]
Thus \(\mathcal H\) also has nonnegative Taylor coefficients. The sign in (9) includes both the minus sign in (2) and \(a_p=-\alpha_p\).

## Rotation selection rule

For \(\mu^k=1\), common multiplication of every exponential root by \(\mu\) preserves the chart \(B(0)=-1\). In coefficient coordinates it sends
\[
a_p\longmapsto\mu^pa_p,\qquad
b_q\longmapsto\mu^qb_q,\qquad
u\longmapsto\mu^nu.
\tag{10}
\]
The eliminated equations are equivariant under this action. Uniqueness in the implicit-function theorem gives
\[
\alpha_p(\mu^nu)=\mu^p\alpha_p(u),\qquad
\beta_q(\mu^nu)=\mu^q\beta_q(u).
\tag{11}
\]
In particular,
\[
\mathcal H(\mu^nu)=\mathcal H(u).
\tag{12}
\]

Let
\[
g=\gcd(n,k),\qquad d=\frac{k}{g}.
\tag{13}
\]
The numbers \(\mu^n\), as \(\mu\) ranges through the \(k\)-th roots of unity, comprise the \(d\)-th roots of unity. Consequently every nonzero Taylor term of \(\mathcal H\) has order divisible by \(d\). Since \(n<k\), \(d\ge2\), and
\[
\operatorname{ord}_0\mathcal H\ge d.
\tag{14}
\]
This selection rule alone would not exclude an accidentally vanishing first coefficient. The positive recursion supplies the missing strict inequality.

## Strict first coefficient

For \(1\le r\le d-1\), let
\[
p_r=rn\bmod k,\qquad 1\le p_r\le k-1.
\tag{15}
\]
There is no zero residue before \(r=d\). We claim
\[
[u^r]\beta_{p_r}(u)>0.
\tag{16}
\]

At \(r=1\), equation (7) with \(h=n\) gives
\[
[u]\beta_n=\frac{2k}{k-n}>0.
\tag{17}
\]
Assume (16) at \(r-1\), and put \(q=p_{r-1}\).

If \(q+n<k\), then \(p_r=q+n\). The product \(\alpha_n\beta_q=u\beta_q\) appears in the right side of (7) for \(h=p_r\). Its coefficient is \(W(n,q)>0\), so it gives a strictly positive contribution at order \(r\).

If \(q+n>k\), then \(p_r=q+n-k\) lies strictly between zero and \(n\). The same product appears in the right side of (6) for \(p=p_r\), and therefore
\[
[u^r]\alpha_{p_r}>0.
\]
The positive linear term in (7) then gives (16). The equality \(q+n=k\) occurs only at the excluded next step \(r=d\). In both cases, other terms cannot cancel the displayed contribution because every coefficient is nonnegative.

At the final step \(p_{d-1}=k-n\). The \(p=n\) term in (9) is
\[
n\,u\,\beta_{k-n}(u),
\]
whose coefficient at order \(d\) is strictly positive by (16). Hence
\[
\boxed{
\mathcal H(u)=\gamma_{n,k}u^d+O(u^{2d}),
\qquad \gamma_{n,k}>0.
}
\tag{18}
\]
The remainder starts at \(2d\) by the rotation rule.

The argument is quantitative at the coefficient level. Define \(L_1=2k/(k-n)\). At a nonwrapping step, with \(p=q+n<k\), one may take
\[
L_r=\frac{W(n,q)}{p(k-p)}L_{r-1}.
\tag{19}
\]
At a wrapping step, with \(p=q+n-k\), one may take
\[
L_r=
\frac{n+2k-p}{k-p}
\frac{W(n,q)}{p(n-p)}L_{r-1}.
\tag{20}
\]
Then \([u^r]\beta_{p_r}\ge L_r>0\) and
\[
\gamma_{n,k}\ge nL_{d-1}>0.
\tag{21}
\]
These are explicit rational lower bounds for the first obstruction coefficient. They are not lower bounds for physical root separation or for a full cell Jacobian away from the degenerate point.

## Local length

The equations other than deficit \(k\) define a smooth analytic curve parameterized by \(u\). Equation (18) cuts this curve by a unit times \(u^d\). Its local analytic algebra is therefore
\[
\mathbb C\{u\}/(\mathcal H)
\cong\mathbb C\{u\}/(u^d),
\tag{22}
\]
and has complex vector-space dimension \(d\). Equivalently, the degenerate point has local intersection multiplicity \(d\) in the scale chart.

When \(n=k\), the point is already simple. The linear equations at deficits \(k+p\), \(1\le p<k\), force \(a_p=0\). The linear equations at deficits \(p\), \(1\le p<k\), then force \(b_p=0\). The remaining deficit \(k\) has linear coefficient
\[
-2k^2a_k,
\tag{23}
\]
so it forces \(a_k=0\). The square coefficient Jacobian is invertible, and the local length is one, again equal to \(k/\gcd(n,k)\).

This proves the stated multiplicity for every \(1\le n\le k\), including \(n=1\). The \(n=1\) case does not produce a regular cell; its larger boundary multiplicity is retained rather than silently dropped from any global count.

## Exact local calculation

For \((n,k)=(3,4)\), the recursion through the first permitted obstruction order gives
\[
\begin{aligned}
\alpha_1(u)&=2592u^3+O(u^7),&
\alpha_2(u)&=36u^2+O(u^6),&
\alpha_3(u)&=u,\\
\beta_1(u)&=8640u^3+O(u^7),&
\beta_2(u)&=162u^2+O(u^6),&
\beta_3(u)&=8u+O(u^5).
\end{aligned}
\tag{24}
\]
It follows that
\[
\mathcal H(u)=58320u^4+O(u^8),
\qquad
[z^{n-1}]E_{3,4}=408240u^4+O(u^8).
\tag{25}
\]
The [exact symbolic program](finite-beta-cell-boundary-multiplicity-30.py) derives these coefficients directly from (6)–(7), verifies the eliminated equations through order four, and checks the original polynomial equation's remaining coefficient. Its [saved data](finite-beta-cell-boundary-multiplicity-30.json) contain the rational result. This is one bounded illustration of the analytic all-\((n,k)\) proof, not a numerical search or a survey of ranks.

The result isolates the exact amount of intersection multiplicity carried by the unique degenerate cell. It supplies the local input for comparing that boundary contribution with a global algebraic count. It does not itself choose a regular physical cell or control the interaction of many such cells.
