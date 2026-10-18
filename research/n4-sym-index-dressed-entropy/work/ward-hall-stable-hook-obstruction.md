# Hall-axis obstruction in the stable hook range

At $q=0$ and real $t>1$, an individual rectangular Hall–Littlewood spectral projector already obstructs a character-tail bound with a spectral-rank-independent exponential base, even when the hook tail satisfies $b\leq d/2$. The proof uses an exact low-tail identity whose terms have a common sign. This is a whole-projector statement, extending the local and non-stable-range obstructions in [the spectral-rank note](ward-spectral-rank-obstruction.md). It does not extend the obstruction to the positive-$q$ auxiliary torus or to the recombined Ward trace. This new derivation awaits independent review.

## Statement

Fix $t>1$, put $u=t^{-1}$, and use the ordinary Hall–Littlewood normalization

$$
\begin{gathered}
P_\lambda=P_\lambda(X;0,t),\qquad
Q_\lambda=b_\lambda P_\lambda,\qquad
b_\lambda=\prod_{j\geq1}\phi_{m_j(\lambda)}(t),\\
\phi_k(t)=\prod_{j=1}^k(1-t^j),\qquad \phi_0(t)=1,\\
Y_{\mu,\lambda}
=b_\lambda\langle\mathsf K_\mu P_\lambda,P_\lambda\rangle_{0,t},
\qquad
\langle p_\nu,p_\nu\rangle_{0,t}
=z_\nu\prod_{m\in\nu}(1-t^m)^{-1}.
\end{gathered}
\tag{1}
$$

Here $\mathsf K_\mu p_\nu=\chi^\mu(\nu)p_\nu$. For integers $r\geq2$ and $N\geq1$, set

$$
b=rN,\qquad L=b+1,\qquad d=rL,\qquad
\lambda=(L^r),\qquad \mu=(d-b,1^b).
\tag{2}
$$

Then $\lambda$ has Durfee side $r$, $b<d/2$, and

$$
\boxed{
|Y_{\mu,\lambda}|
\geq \frac{t^{rb}}b(1-t^{-b})
\prod_{k=1}^{r-1}(1-t^{-k})^2
\geq \frac{c(t)}b\,t^{rb},
}
\tag{3}
$$

where the constant

$$
c(t)=(1-t^{-1})\prod_{k=1}^{\infty}(1-t^{-k})^2>0
\tag{4}
$$

is independent of both $r$ and $N$. Since $f^\mu=\binom{d-1}{b}$, this implies

$$
\boxed{
\frac{|Y_{\mu,\lambda}|}{f^\mu}
\geq \frac{c(t)}{e b}
\left(\frac{t^r}{e r}\right)^b.
}
\tag{5}
$$

## Exact low-tail identity

For this section let $\lambda=(L^r)$ and $d=rL$, and take any $0\leq b<L$. The hook identity

$$
s_{(d-b,1^b)}
=\sum_{n=0}^b(-1)^{b-n}h_{d-n}e_n
\tag{6}
$$

and the Hall–Littlewood coproduct give

$$
Y_{(d-b,1^b),\lambda}
=\sum_{n=0}^b(-1)^{b-n}
\sum_{\substack{\kappa\subseteq\lambda\\|\lambda/\kappa|=n}}
\frac{b_\lambda}{b_\kappa}
\langle P_{\lambda/\kappa},\omega P_{\lambda/\kappa}\rangle_{0,t}.
\tag{7}
$$

Indeed, pairing the degree-$(d-n,n)$ part of $P_\lambda[X+Y]$ against itself, with $\omega$ on the second factor, inserts the induced character with Frobenius characteristic $h_{d-n}e_n$. Orthogonality of the first factor leaves $1/b_\kappa$. This proves (7), including its normalization.

Because $n<L$, every inner shape $\kappa$ in (7) has $r$ positive rows. Its rotated complement

$$
\alpha=(L-\kappa_r,\ldots,L-\kappa_1)
\tag{8}
$$

runs through all partitions of $n$ with at most $r$ rows. In this range there is the exact skew identity

$$
P_{(L^r)/\kappa}=Q_\alpha.
\tag{9}
$$

For completeness, normalized finite Hall–Littlewood orthogonality in $r$ variables is

$$
\langle P_\rho,P_\sigma\rangle_r^{\mathrm{fin}}
=\delta_{\rho\sigma}
\frac{\phi_r(t)}{\phi_{r-\ell(\rho)}(t)b_\rho}.
\tag{10}
$$

The finite form is the constant-term form divided by its value on $1$. Its identities can first be taken at $0<t<1$ and then continued rationally to $t>1$. Rectangle inversion gives $(x_1\cdots x_r)^L P_\eta(x^{-1})=P_{\eta^c}(x)$ whenever $\eta\subseteq(L^r)$. Therefore the coefficient of $P_{(L^r)}$ in $P_\kappa P_\eta$ is zero unless $\eta=\alpha$, in which case it equals $\phi_r/b_\kappa$, since $\ell(\kappa)=r$. Partitions $\eta$ with more than $r$ rows vanish in this specialization; the remaining degree-$n$ partitions fit inside the rectangle because $n<L$. The skew duality identity and $b_{(L^r)}=\phi_r$ now give

$$
P_{(L^r)/\kappa}
=\frac{b_\kappa}{b_{(L^r)}}
\sum_\eta[P_{(L^r)}](P_\kappa P_\eta)Q_\eta
=Q_\alpha,
$$

which proves (9).

Writing $\ell=\ell(\alpha)$, the multiplicities of the parts in (8) give

$$
b_\kappa=\phi_{r-\ell}(t)b_\alpha,
\qquad
D_r(\alpha)=\frac{\phi_r(t)}{\phi_{r-\ell}(t)}.
\tag{11}
$$

Substitution into (7) yields the exact whole-hook formula

$$
\boxed{
Y_{(d-b,1^b),(L^r)}
=\sum_{n=0}^b(-1)^{b-n}
\sum_{\substack{\alpha\vdash n\\\ell(\alpha)\leq r}}
D_r(\alpha)Y_{(1^n),\alpha},
\qquad b<L.
}
\tag{12}
$$

The empty partition contributes one at $n=0$.

## Common sign and a rectangular summand

For $P_\alpha=\sum_{\nu\vdash n}a_{\alpha\nu}p_\nu$, all coefficients are real. Since $\omega p_\nu=(-1)^{n-\ell(\nu)}p_\nu$,

$$
\langle P_\alpha,\omega P_\alpha\rangle_{0,t}
=(-1)^n\sum_{\nu\vdash n}
a_{\alpha\nu}^{\,2}z_\nu
\prod_{m\in\nu}(t^m-1)^{-1}.
\tag{13}
$$

Both $D_r(\alpha)$ and $b_\alpha$ have sign $(-1)^{\ell(\alpha)}$. Hence every nonzero summand $D_r(\alpha)Y_{(1^n),\alpha}$ in (12) has sign $(-1)^n$. The Bernstein factor $(-1)^{b-n}$ makes the sign of every term in the whole formula equal to $(-1)^b$. In particular,

$$
|Y_{(d-b,1^b),(L^r)}|
=\sum_{n=0}^b
\sum_{\substack{\alpha\vdash n\\\ell(\alpha)\leq r}}
|D_r(\alpha)Y_{(1^n),\alpha}|.
\tag{14}
$$

Now impose (2) and keep only $n=b$, $\alpha=(N^r)$, followed by only the cycle type $(b)$ in (13). The evaluation identity used and derived in [the spectral-rank note](ward-spectral-rank-obstruction.md#the-one-part-coefficient) specializes to

$$
P_{(N^r)}\!\left[\frac{1-z}{1-t}\right]
=\frac{t^{(N-1)r(r-1)/2}}{\phi_r(t)}
\prod_{i=0}^{r-1}(t^i-z).
\tag{15}
$$

Taking the coefficient of $1-z$, and using $p_b[(1-z)/(1-t)]=b(1-z)/(1-t^b)+O((1-z)^2)$, gives

$$
[p_b]P_{(N^r)}
=\frac{(-1)^r(1-t^b)}{b(t^r-1)}
t^{(N-1)r(r-1)/2}.
\tag{16}
$$

Here $D_r(\alpha)=b_\alpha=\phi_r(t)$. Equations (13), (14), and (16) consequently imply

$$
\begin{aligned}
|Y_{\mu,\lambda}|
&\geq \phi_r(t)^2\frac{b}{t^b-1}
\bigl([p_b]P_{(N^r)}\bigr)^2\\
&=\frac{t^b-1}{b}\,
t^{(N-1)r(r-1)}
\prod_{k=1}^{r-1}(t^k-1)^2\\
&=\frac{t^{rb}}b(1-t^{-b})
\prod_{k=1}^{r-1}(1-t^{-k})^2.
\end{aligned}
\tag{17}
$$

The infinite product in (4) is positive because $\sum_k t^{-k}<\infty$. This proves (3).

## Consequence and scope

The hook dimension satisfies

$$
f^\mu=\binom{d-1}{b}
\leq\left(\frac{e(d-1)}b\right)^b
\leq (er)^b(1+1/b)^b
\leq e(er)^b,
\tag{18}
$$

which proves (5). Suppose a finite base $B(t)$, independent of $r$, gave

$$
|Y_{\mu,\lambda}|
\leq F_r(t)(d+1)^{M_r}B(t)^b f^\mu
\tag{19}
$$

for all these stable-range hooks, with $F_r(t)$ finite and $M_r$ finite for each fixed $r$. Choose $r$ so large that $t^r/(er)>B(t)$, then let $N$ tend to infinity. Equation (5) grows exponentially faster than (19), a contradiction. Thus even arbitrary fixed-$r$ prefactors and polynomial powers cannot rescue a rank-independent base. In particular, $F_r=\exp(C(t)r^4)$ and $M_r=O(r^2)$ do not suffice. The stronger variant with $f^\tau$ in place of $f^\mu$ also fails, since the tail $\tau=(1^b)$ has $f^\tau=1$.

## Generic rectangle normalization

The rectangle reduction also has an exact generic-$q$ form, but its extra ratio prevents the preceding sign argument from transferring automatically. Restore the ordinary Macdonald parameters $(q,t)$ and define

$$
D_r(\rho;q,t)
=\prod_{i=1}^r
\frac{(t^{r-i+1};q)_{\rho_i}}
{(qt^{r-i};q)_{\rho_i}},
\qquad
\nu_r(\rho)=\langle P_\rho,P_\rho\rangle_r^{\mathrm{fin}}
=\frac{D_r(\rho;q,t)}{b_\rho(q,t)},
\tag{20}
$$

where $(a;q)_m=\prod_{j=0}^{m-1}(1-aq^j)$. For complementary shapes $\kappa,\alpha\subseteq\lambda=(L^r)$, finite rectangle inversion gives $\nu_r(\kappa)=\nu_r(\alpha)$ and $\nu_r(\lambda)=1$. The same coefficient extraction as above therefore proves

$$
Q_{\lambda/\kappa}=\nu_r(\alpha)Q_\alpha,
\qquad
P_{\lambda/\kappa}
=\frac{b_\kappa}{b_\lambda}\nu_r(\alpha)Q_\alpha.
\tag{21}
$$

For any character $\theta$ of degree $|\alpha|$, the exact local contraction is consequently

$$
\boxed{
\frac{b_\lambda}{b_\kappa}
\langle P_{\lambda/\kappa},\mathsf K_\theta P_{\lambda/\kappa}\rangle_{q,t}
=\frac{D_r(\kappa;q,t)}{D_r(\lambda;q,t)}
D_r(\alpha;q,t)Y_{\theta,\alpha}.
}
\tag{22}
$$

In particular, for $b<L$, the generic whole-hook formula is the right side of (12) with each summand multiplied by $D_r(\kappa(\alpha);q,t)/D_r(\lambda;q,t)$. This ratio depends on the complementary inner shape. At $q=0$ both its numerator and denominator are $\phi_r(t)$, recovering (12).

For comparison with the Ward eigenvalue, set $u=t^{-1}$, $\xi=t^r$, and define the cell product $E_\alpha(z)=\prod_{(i,j)\in\alpha}(1-zq^{j-1}u^{i-1})$, using one-based cell coordinates. Then

$$
D_r(\alpha;q,t)
=\frac{E_\alpha(\xi)}{E_\alpha(qu\xi)}.
\tag{23}
$$

Thus $D_r$ is the Ward eigenvalue evaluated at $\xi=t^r$; $E$ denotes the individual numerator product, rather than the ratio. Equations (20)–(23) are rational identities wherever the displayed normalizations are defined. They make no generic-$q$ sign assertion. Already

$$
D_r((1);q,t)=\frac{1-t^r}{1-qt^{r-1}}
\longrightarrow \frac tq
\quad (r\longrightarrow\infty, q>0),
\tag{24}
$$

whereas $D_r((1);0,t)=1-t^r<0$.

The obstruction (3)–(5) is therefore restricted to the Hall axis $q=0$: (19) has not been disproved on the auxiliary parameter tori with $|q|\geq1/2$. The full Ward trace also sums different spectral projectors with additional weights, and (14) gives no common-sign statement for that spectral sum. The original entropy proposition remains unaffected by this obstruction alone.
