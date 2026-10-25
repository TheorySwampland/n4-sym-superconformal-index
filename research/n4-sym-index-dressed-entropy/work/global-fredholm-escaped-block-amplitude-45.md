# Bath-integrated amplitude of the first escaped block

Date: 2026-10-25. Batch 45, baseline fd973bf. The exploration entry was reread in full. This note exactly sums the native complex-\(p\) bath in the first reverse-degree block with \(k\) escaped Bernstein rows. The result factors into two rectangular symmetric functions. Applying the existing complex rectangle bound then gives a quantitative amplitude estimate, with complete cancellation of its finite-height normalization factors. Higher reverse excess and the growing-order physical heat action remain outside this estimate; no new complete physical-sector interval is claimed.

## Escaped block

Let \(m,N,k\ge1\), \(M=m+k\), \(0<|p|<1\), and \(\phi_h(p)=(p;p)_h\). Use the \(q\)-Whittaker and transformed Hall–Littlewood conventions of [batch 43](global-fredholm-charged-periodic-schur-43.md):

$$
P^{\mathrm W}_\lambda(X;p)=P_\lambda(X;p,0),
\qquad
\omega Q'_\lambda=P^{\mathrm W}_{\lambda'}.
\tag{1}
$$

The exact charged periodic kernel restricts the upper partition to \(\nu_1\le m\). In its unrestricted Bernstein extension, replace that restriction by the generalized skew Schur function \(s_{(m^N,\nu)/\mu}\), defined by Jacobi–Trudi straightening. The escaped correction is the sum of the nonzero terms with \(\nu_1>m\):

$$
\mathcal R_{m,N}(X,Y;p)
=\sum_{\substack{\mu\subseteq\nu\\\nu_1>m}}
p^{|\mu|}s_{(m^N,\nu)/\mu}(X)s_{\nu/\mu}(Y).
\tag{2}
$$

Terms killed by straightening contribute zero. In a nonzero term, exactly \(k\) rows escape above the \(N\) prefixed rows precisely when

$$
\nu=(A+(N^k),\tau),
\qquad
\ell(A)\le k,\quad A_k\ge M,\quad \tau_1\le M,
\tag{3}
$$

where \(A\) is padded to \(k\) parts. The straightened partition, sign, and intersection with \(\nu\) are

$$
\lambda=(A,M^N,\tau),
\qquad
s_{(m^N,\nu)/\mu}=(-1)^{kN}s_{\lambda/\mu},
\qquad
\kappa=\lambda\cap\nu=(A,\tau).
\tag{4}
$$

Indeed, the shifted row coordinates of the prefix are \(m-1,\ldots,m-N\). Each escaped tail coordinate lies above this interval, every remaining nonzero tail coordinate lies below it, and each of the \(k\) escaped rows crosses all \(N\) prefix rows.

The reverse degree is

$$
j=|\nu|-|\mu|=kN+|\kappa|-|\mu|\ge kN.
\tag{5}
$$

Write \(\mathcal R^{(k)}_{m,N;j}\) for the component with exactly \(k\) escaped rows and reverse degree \(j\).

## Exact native-bath sum

At the first reverse degree, \(j=kN\), one must have \(\mu=\kappa\). The full sum is

$$
\boxed{
\mathcal R^{(k)}_{m,N;kN}(X,Y;p)
=(-1)^{kN}
\frac{p^{k(m+k)}}{\phi_{m+k}(p)\phi_k(p)}
P^{\mathrm W}_{((m+k)^N)}(X;p)
Q'_{(N^k)}(Y;p).
}
\tag{6}
$$

This retains the complete complex bath. It is not merely the first power of \(p\) in that block.

To prove (6), put \(A=(M^k)+\rho\), with \(\ell(\rho)\le k\). Since the first \(k\) rows of \(\lambda/\kappa\) are empty,

$$
s_{\lambda/\kappa}(X)
=s_{(M^N,\tau)/\tau}(X).
\tag{7}
$$

The second skew shape has identical lower tails, and its first \(k\) rows may be translated horizontally by \(M\):

$$
s_{\nu/\kappa}(Y)
=s_{(\rho+(N^k))/\rho}(Y).
\tag{8}
$$

Meanwhile

$$
p^{|\kappa|}=p^{kM}p^{|\rho|}p^{|\tau|}.
\tag{9}
$$

The independent sums over \(\rho,\tau\) are the reverse-degree-zero cases of the two equivalent charged periodic identities in batch 43:

$$
\begin{aligned}
\sum_{\tau_1\le M}p^{|\tau|}
s_{(M^N,\tau)/\tau}(X)
&=\frac{P^{\mathrm W}_{(M^N)}(X;p)}{\phi_M(p)},\\
\sum_{\ell(\rho)\le k}p^{|\rho|}
s_{(\rho+(N^k))/\rho}(Y)
&=\frac{Q'_{(N^k)}(Y;p)}{\phi_k(p)}.
\end{aligned}
\tag{10}
$$

Equations (7)–(10) prove (6). In particular, the first escaped family is

$$
\mathcal R^{(1)}_{m,N;N}
=(-1)^N
\frac{p^{m+1}}{(1-p)\phi_{m+1}(p)}
P^{\mathrm W}_{((m+1)^N)}(X;p)h_N(Y).
\tag{11}
$$

The two Hall degrees in (6) are \(N(m+k)=mN+kN\) and \(kN\), as required.

## Amplitude after bath integration

Use the ordinary Hermitian Hall norm in both alphabets, so the tensor norm is the Hilbert–Schmidt norm of the complete Schur coefficient matrix. Let \(s=|p|\), and retain the already proved constant from [batch 42, equations (1)–(3)](global-fredholm-transpose-norm-42.md):

$$
\begin{aligned}
C(p)
&=\sum_{r\ge1}\frac1r
\left|\frac1{|1-p^r|^2}-1\right|
+2\sum_{r\ge1}\frac1r
\left(-\Re\frac{p^r}{1-p^r}\right)_+,\\
\|Q'_{(N^h)}(p)\|_0^2
&\le
\left|\frac{\phi_h(p)}{\phi_\infty(p)}\right|^2
e^{C(p)N^2}.
\end{aligned}
\tag{12}
$$

Ordinary transposition gives the same bound for \(P^{\mathrm W}_{(h^N)}\). Applying it to both factors in (6) cancels \(\phi_{m+k}\) and \(\phi_k\) exactly:

$$
\boxed{
\left\|\mathcal R^{(k)}_{m,N;kN}\right\|_{\mathrm{HS}}^2
\le
|\phi_\infty(p)|^{-4}
s^{2k(m+k)}
\exp[2C(p)N^2].
}
\tag{13}
$$

The bound is uniform in \(m,k\). No replacement of \(p\) by \(s\) occurs inside either rectangular function before its bath-integrated norm is estimated.

At the physical nome \(p=9/10-i/4\), batch 42 gives \(C(p)<16.402054<16.403\). Thus the explicit quadratic allowance in (13) is less than \(32.806N^2\), together with the native suppression \(s^{2k(m+k)}\) and a rank-independent prefactor.

The different values of \(k\) in (6) have different reverse degrees. Consequently, for any \(K\ge1\) and \(0\le z<1\), their weighted squared amplitudes satisfy

$$
\boxed{
\begin{aligned}
\sum_{k\ge K}z^{kN}
\left\|\mathcal R^{(k)}_{m,N;kN}\right\|_{\mathrm{HS}}^2
&\le
|\phi_\infty(p)|^{-4}e^{2C(p)N^2}
\frac{z^{KN}s^{2K(m+K)}}
{1-z^Ns^{2(m+2K+1)}}.
\end{aligned}
}
\tag{14}
$$

For the geometric comparison, write \(k=K+\ell\) and use
\(k(m+k)-K(m+K)=\ell(m+2K)+\ell^2\ge\ell(m+2K+1)\).
Equation (14) only sums the first block of each escaped family.

## Higher excess and physical scope

For reverse excess \(e=j-kN\ge0\), the exact remaining expression is

$$
\mathcal R^{(k)}_{m,N;kN+e}
=(-1)^{kN}
\sum_{\substack{\ell(\rho)\le k,\ \tau_1\le M\\
\mu\subseteq\kappa,\ |\kappa|-|\mu|=e}}
p^{|\mu|}s_{\lambda/\mu}(X)s_{\nu/\mu}(Y),
\tag{15}
$$

where \(A=(M^k)+\rho\) and \(\lambda,\nu,\kappa\) are given in (3)–(4). The factorization in (10) uses \(\mu=\kappa\); it does not by itself extend to \(e>0\).

There is an exact occupation-projector interface for all excess. In the charge-zero Schur basis, let \(L_0|\mu\rangle=|\mu|\,|\mu\rangle\), let \(\Gamma_-(Y)\) and \(\Gamma_+(X)\) have the usual skew Schur matrix elements, and define the Bernstein prefix operator by

$$
\mathsf B_m^{(N)}s_\nu=s_{(m^N,\nu)}.
\tag{16}
$$

The Maya momenta of \(\nu\) are \(\nu_i-i\). The prefix operator annihilates any state with an occupied mode in \(I=\{m,\ldots,m+N-1\}\). On its nonzero domain, the number of escaped rows is exactly the occupation number \(n_A\) of \(A=\{m+N,m+N+1,\ldots\}\). Therefore

$$
\begin{aligned}
\mathcal Z(\xi;X,Y)
&=\operatorname{Tr}_{\mathcal F_0}
\left[p^{L_0}\Gamma_+(X)\mathsf B_m^{(N)}
\xi^{n_A}\Gamma_-(Y)\right],\\
\mathcal R^{(k)}_{m,N}(X,Y;p)
&=[\xi^k]\mathcal Z(\xi;X,Y),\qquad k\ge1,\\
\mathcal K_{m,N}(X,Y;p)&=\mathcal Z(0;X,Y),\\
\mathcal U_{m,N}(X,Y;p)&=\mathcal Z(1;X,Y).
\end{aligned}
\tag{17}
$$

These traces are understood coefficientwise in the alphabets. They include every \(e\) in (15). The gap expansion is a different grading:

$$
\xi^{n_A}
=\sum_{r\ge0}(\xi-1)^r{n_A\choose r},
\qquad
\mathcal F_r
=\sum_{k\ge r}{k\choose r}\mathcal R^{(k)}_{m,N}.
\tag{18}
$$

Thus exact-\(k\) occupied sectors are not the \(r\)-th factorial-moment or Fredholm-gap term. Equation (17) identifies the insertion that a future bath contraction must retain; it does not assert a Wick factorization or an operator bound for that insertion.

The complete self multiplier acts by the exact heat operator from [batch 43, equation (19)](global-fredholm-charged-periodic-schur-43.md). Its action on (15) or (17), followed by the signed forward/reverse contraction, remains to be bounded. Native bath suppression in (13) must not be promoted to a bound for that full physical operation, or to a separately controlled unrestricted-bulk jet. The new result here is the explicit bath-integrated amplitude of every first escaped block, with its complex phase and normalization retained.
