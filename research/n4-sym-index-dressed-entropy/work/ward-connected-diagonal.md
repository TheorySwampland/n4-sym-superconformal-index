# Connected Ward diagonal after Gaussian subtraction

The exact Haar representation of [ward-finite-time.md](ward-finite-time.md) gives a quotient formula for the generating function of all same-cycle Ward diagonals. Its Laguerre prefactor cancels the stable Gaussian partition function exactly. The resulting connected coefficients are Gaussian-subtracted cumulants. The quotient also proves a finite-support theorem: for a nonempty partition $\nu\vdash d$, the coefficient $[q^au^b]r_\nu$ is divisible by $1-\xi$ and has $\xi$ degree at most $a+b+d$. These are formal identities with complete derivations below; they do not establish a new absolute bound or convergence domain. The derivations await independent review.

## Formal partition function

Give an independent variable $c_m$ weight $m$. For a Haar unitary matrix of size $N$, put

$$
X_m=\frac{|p_m|^2}{m},\qquad
Z(\xi;\mathbf c)=\sum_{N\ge0}\xi^N
\mathbb E_{U(N)}\exp\left(\sum_{m\ge1}c_mX_m\right),
$$

and define

$$
F(\xi;\mathbf c)
=(1-\xi)Z(\xi;\mathbf c)\prod_{m\ge1}(1-c_m).
\tag{1}
$$

These expressions are interpreted in the completion for the stated positive weights. Every weighted coefficient of $Z$ is a polynomial in $\xi$ divided by $1-\xi$; thus every weighted coefficient of $F$ is a polynomial in $\xi$.

Here is an explicit character formula that proves these assertions. For $\lambda=(1^{k_1}2^{k_2}\cdots)$, write $c_\lambda=\prod_m c_m^{k_m}$ and $z_\lambda=\prod_m m^{k_m}k_m!$. Haar orthogonality and Frobenius expansion give

$$
\mathbb E_{U(N)}|p_\lambda|^2
=\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}
\chi^\mu(\lambda)^2.
$$

Consequently

$$
(1-\xi)Z(\xi;\mathbf c)
=\sum_\lambda\frac{c_\lambda}{z_\lambda}
\sum_{\mu\vdash|\lambda|}\xi^{\ell(\mu)}\chi^\mu(\lambda)^2.
\tag{2}
$$

The empty partition contributes one. In particular, every weighted-degree-$w$ coefficient of $F$ has $\xi$ degree at most $w$. Character column orthogonality gives $\sum_\mu\chi^\mu(\lambda)^2=z_\lambda$, so evaluation at $\xi=1$ is defined coefficientwise and yields

$$
\boxed{F(1;\mathbf c)=1.}
\tag{3}
$$

No analytic interchange at $\xi=1$ is used: equation (3) is an identity between weighted formal series with polynomial coefficients in $\xi$.

## Diagonal quotient

Use the Ward normalization

$$
G(\xi;q,u)=\frac1{(\xi;q)_\infty(\xi u;u)_\infty},\qquad
G\mathsf R_\xi=\sum_{N\ge0}\xi^N\mathsf A_N,
$$

and set

$$
M_m=(1-q^m)(1-u^m),\qquad
c_m=1-M_m=q^m+u^m-(qu)^m.
$$

For $\nu=(1^{k_1}2^{k_2}\cdots)$, let $r_\nu=[p_\nu]\mathsf R_\xi p_\nu$. The exact normal-ordering calculation in [ward-finite-time.md](ward-finite-time.md) says

$$
[p_\nu]\mathsf A_Np_\nu
=\mathbb E_{U(N)}
\left[e^{\sum_m c_mX_m}\prod_mL_{k_m}(M_mX_m)\right],
\qquad
L_k(x)=\sum_{j=0}^k\binom kj\frac{(-x)^j}{j!}.
\tag{4}
$$

The vacuum case gives $Z(\xi;\mathbf c)=G(\xi;q,u)$ at this specialization. Therefore

$$
\boxed{
F(\xi;\mathbf c(q,u))
=\prod_{m\ge1}
\frac{(1-q^m)(1-u^m)}{(1-\xi q^m)(1-\xi u^m)}.
}
\tag{5}
$$

Introduce independent occupation markers $t_m$, also of weight $m$, and write

$$
D(\mathbf t)=\sum_{\mathbf k}r_{(1^{k_1}2^{k_2}\cdots)}\prod_m t_m^{k_m},
\qquad
c_m(\mathbf t)=\frac{c_m-t_m}{1-t_m}
=c_m-\frac{M_mt_m}{1-t_m}.
$$

The Laguerre generating function $\sum_{k\ge0}L_k(x)t^k=(1-t)^{-1}\exp[-xt/(1-t)]$ applied to (4) gives

$$
D(\mathbf t)
=\prod_m(1-t_m)^{-1}
\frac{Z(\xi;\mathbf c(\mathbf t))}{Z(\xi;\mathbf c)}.
$$

Since $1-c_m(\mathbf t)=M_m/(1-t_m)$, the Gaussian normalization in (1) cancels the entire Laguerre prefactor. Thus

$$
\boxed{
D(\mathbf t)=\frac{F(\xi;\mathbf c(\mathbf t))}{F(\xi;\mathbf c)}.
}
\tag{6}
$$

All substitutions are valid in the joint completion with $q,u$ of weight one and $t_m$ of weight $m$. In particular, (6) makes no assertion that the deformed grand-rank series converges analytically near an arbitrary complex parameter pair.

## Finite-support theorem

For every $a,b\ge0$ and nonempty $\nu\vdash d$,

$$
\boxed{
[q^au^b]r_\nu(\xi;q,u)\in(1-\xi)\mathbb Q[\xi],
\qquad
\deg_\xi[q^au^b]r_\nu\le a+b+d.
}
\tag{7}
$$

Indeed, every monomial in the substituted $c_m(\mathbf t)$ has joint weight at least $m$. Equation (2) therefore implies that the coefficient of $q^au^b\prod_m t_m^{k_m}$ in the numerator of (6) has $\xi$ degree at most $a+b+d$. The denominator has constant term one in $q,u$, and the same degree filtration is preserved by its formal inverse. This proves the degree bound. Equation (3) gives $D(\mathbf t)|_{\xi=1}=1$, so every nonempty-marker coefficient vanishes at $\xi=1$ and has the stated factor.

There is an equivalent finite-rank support statement:

$$
\boxed{
[q^au^b][p_\nu]\mathsf A_Np_\nu=0
\qquad\text{if }N\ge a+b+d.
}
\tag{8}
$$

To derive it from (7), write

$$
\sum_{N\ge0}\xi^N[p_\nu]\mathsf A_Np_\nu
=\frac{r_\nu}{1-\xi}
\prod_{m\ge1}(1-\xi q^m)^{-1}(1-\xi u^m)^{-1}.
$$

The $q^au^b$ coefficient of the final product has $\xi$ degree at most $a+b$. After convolution with (7), the full coefficient has degree at most $a+b+d-1$, proving (8).

The underlying cancellation can also be read directly from (4). A $q^au^b$ coefficient uses Haar moments of total power-sum degree at most $a+b+d$, so they are all stable when $N\ge a+b+d$. In the stable Gaussian model the $X_m$ are independent exponential variables of mean one, and

$$
\mathbb E\left[e^{c_mX_m}L_k(M_mX_m)\right]
=\frac1{1-c_m}\left(1-\frac{M_m}{1-c_m}\right)^k.
$$

At $1-c_m=M_m$, this vanishes whenever $k>0$. This is a coefficientwise explanation of (8), rather than a positive majorant.

## Connected cumulant

For a nonzero multiindex $\mathbf j$, let $l=\sum_mj_m$ and define

$$
\kappa_{\mathbf j}
=\left.\partial_{\mathbf c}^{\mathbf j}\log Z(\xi;\mathbf c)\right|_{\mathbf c=\mathbf c(q,u)},
\qquad
\widehat\kappa_{\mathbf j}
=\left.\partial_{\mathbf c}^{\mathbf j}\log F(\xi;\mathbf c)\right|_{\mathbf c=\mathbf c(q,u)}.
$$

Here the derivatives of $\log Z$ are the formal connected cumulants of the grand-rank insertion variables $X_m$. Equation (1) gives the exact subtraction

$$
\widehat\kappa_{\mathbf j}
=\kappa_{\mathbf j}
-\begin{cases}
(l-1)!/M_m^l,&\mathbf j=l\mathbf e_m,\\
0,&\text{otherwise}.
\end{cases}
\tag{9}
$$

The subtracted term is precisely the cumulant of the independent exponential Gaussian model. Taylor expansion of (6) now gives

$$
\boxed{
\log D(\mathbf t)
=\sum_{\mathbf j\ne0}\frac{\widehat\kappa_{\mathbf j}}{\prod_mj_m!}
\prod_m\left(-\frac{M_mt_m}{1-t_m}\right)^{j_m}.
}
\tag{10}
$$

Thus division by the vacuum and subtraction of the stable Gaussian contribution happen before an absolute value is taken. The multiplicity factorials from the original $z_\nu$ normalization remain explicit.

## Second-cumulant identity

Write $\mu_m=\kappa_{\mathbf e_m}$ and $\kappa_{mn}=\partial_{c_m}\partial_{c_n}\log Z$ at the same specialization. Define

$$
B_m=1-r_{(m)}=M_m\mu_m,
\qquad
a_m(q)=\frac{mq^m}{1-q^m},
$$

and set $C_{mn}=M_mM_n\kappa_{mn}$. Extracting one or two markers in (4) expresses these quantities entirely through Ward diagonals:

$$
C_{mn}=
\begin{cases}
r_{(m,n)}-r_{(m)}r_{(n)},&m\ne n,\\
2r_{(m,m)}+1-2r_{(m)}-r_{(m)}^2,&m=n.
\end{cases}
\tag{11}
$$

The factor two in the repeated-mode case comes from the $x^2/2$ term of $L_2(x)$ and cannot be omitted.

Since $Z(\xi;\mathbf c(q,u))=G(\xi;q,u)$ and $\log G$ is a sum of a function of $q$ and a function of $u$, its mixed derivative vanishes. Applying $q\partial_q\,u\partial_u$ and the chain rule gives

$$
\sum_{m,n}mnq^mu^n(1-u^m)(1-q^n)\kappa_{mn}
=\sum_m m^2(qu)^m\mu_m.
$$

Equivalently,

$$
\boxed{
\sum_{m,n\ge1}a_m(q)a_n(u)C_{mn}
=\sum_{m\ge1}a_m(q)a_m(u)B_m.
}
\tag{12}
$$

This is an exact connected cancellation over all modes, interpreted formally. It is not a coefficientwise positivity statement.

## Sufficient connected bound

There is a useful quantitative distinction between a parameter-dependent prefactor outside a connected estimate and a parameter-dependent cost for each mark. The former is compatible with a fixed activity radius.

Fix a grand-fugacity radius $0\le\rho<1$ and strict parameter radii $Q,U<1$. For an ordered list $m_1,\ldots,m_r$ of positive integers, put $h=\sum_i m_i$ and

$$
\mathcal K(m_1,\ldots,m_r)
=\left(\prod_{i=1}^rM_{m_i}\right)
\left.\partial_{c_{m_1}}\cdots\partial_{c_{m_r}}
\log F(\xi;\mathbf c)\right|_{\mathbf c=\mathbf c(q,u)}.
$$

Suppose constants $A=A(\rho,Q,U)<\infty$ and $C=C(\rho)\ge1$ satisfy

$$
\boxed{
\|\mathcal K(m_1,\ldots,m_r)\|_{\rho,Q,U}
\le A C^h(r-1)!\prod_{i=1}^r m_i
\quad\text{for every ordered list}.
}
\tag{13}
$$

This is a sufficient hypothesis, not an estimate established here. It implies the desired form of diagonal bound,

$$
\boxed{
\|r_\nu\|_{\rho,Q,U}
\le e^{A/3}(8C)^{|\nu|}.
}
\tag{14}
$$

To prove this implication, set $s=(8C)^{-1}$ and give each marker $t_m$ radius $s^m$. Rewrite (10) as a sum over ordered lists divided by $r!$. Submultiplicativity and (13) give

$$
\|\log D\|
\le A\sum_{r\ge1}\frac{S^r}{r},
\qquad
S=\sum_{m\ge1}\frac{mC^ms^m}{1-s^m}.
$$

Since $s\le1/8$ and $Cs=1/8$,

$$
S\le\frac1{1-s}\frac{Cs}{(1-Cs)^2}
\le\frac{64}{343}<\frac14.
$$

Therefore $\|\log D\|\le A\log(4/3)<A/3$ and $\|D\|\le e^{A/3}$. Extracting the coefficient of $\prod_m t_m^{k_m}$ costs $s^{-|\nu|}$ and proves (14). In particular, divergence of $A$ as $Q,U\uparrow1$ changes only the prefactor in (14), whereas the activity radius remains fixed.

A weighted spanning-tree estimate would suffice for (13). For $r\ge2$, the weighted Cayley identity is

$$
\sum_{T\text{ tree on }\{1,\ldots,r\}}
\prod_{\{i,j\}\in E(T)}m_im_j
=h^{r-2}\prod_{i=1}^rm_i.
\tag{15}
$$

If $\mathcal K$ obeyed a bound $AC^h$ times the left side of (15), then

$$
h^{r-2}\le e^h(r-1)!
$$

would imply (13) with $C$ replaced by $eC$. The last inequality follows directly from the $(r-1)$st term of the exponential series and $h\ge1$. For a single mark, the empty-tree weight is one and is bounded by $m_1$. This specifies a concrete forest mechanism whose factorial count is absorbed by the normalization in (10); no such tree representation for the full two-parameter cumulants is asserted.

## Remaining estimate

Equation (10) isolates a possible route to the required degree-exponential diagonal bound: control the absolute joint parameter norm of the Gaussian-subtracted connected cumulants while retaining their multiplicity factorials. The sufficient condition (13), or the weighted tree estimate described after it, would finish this route. Neither the finite-support theorem nor the mixed identity (12) supplies such a bound. In particular, the explicit value (5) controls the vacuum specialization but does not control derivatives transverse to that specialization. A degree-exponential bound at each fixed strict parameter pair is already available in [ward-macdonald-allmode.md](ward-macdonald-allmode.md). The missing result here is an exponential base independent of $Q,U$ as both radii approach one, with their dependence confined to a single prefactor.
