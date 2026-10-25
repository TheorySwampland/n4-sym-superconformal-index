# Paired giant residue with a physical-window remainder

Date: 2026-10-25. Batch 45, baseline fd973bf. The exploration entry was reread in full. This note gives an exact regrouping of the continued single-sum sectors on the balanced two-axis boundary. Pairing all poles at one radial level removes the zero-height angular divisor. An explicit remaining contour coefficient starts at degree \((K+1)(N+K+1)\), so a physical window has a finite paired-pole expression with rank \(O(H/N)\). A uniform Wiener bound is proved for each entire paired term, including its collision value.

The result supplies a concrete mechanism for repairing the filtration failure in [the continuation audit](cumulative-giant-continuation-filtration-44.md). It does not extend that mechanism to the complete physical source: the additional rank-generating pole current is not determined here. No entropy statement for the boundary is needed, and no improvement of the original full-index entropy bound is claimed. No numerical computation is used.

## Boundary and radial completion

Set \(x_1=t\), \(x_2=u\), and \(x_3=p=q=0\), so the balance relation holds and

$$
f_k=t^k+u^k-t^ku^k.
\tag{1}
$$

The exact rank-generating function and stable normalization from the preceding audit are

$$
\Xi(\zeta;t,u)
:=\sum_{N\ge0}Z_N(t,u)\zeta^N
=\frac1{(\zeta;t)_\infty(\zeta u;u)_\infty}
=\frac1{1-\zeta}
\prod_{j\ge1}\frac1{(1-\zeta t^j)(1-\zeta u^j)},
\tag{2}
$$

$$
S(t,u)=(t;t)_\infty(u;u)_\infty,
\qquad
R_N(t,u)=S(t,u)Z_N(t,u).
\tag{3}
$$

Use \(t=\rho T\), \(u=\rho U\). A series is radially admissible here when it belongs to

$$
\mathbb C[T^{\pm1},U^{\pm1}][[\rho]].
\tag{4}
$$

The power of \(\rho\) is scalar degree; the original physical height is twice that degree. Terms may have negative individual \(t\) or \(u\) exponents, but each fixed radial degree has only finitely many monomials. Positive-cone projection and radial truncation are therefore unambiguous. The sum \(R_N\) itself has only nonnegative individual exponents.

Write \(\mathsf T_D\) for truncation at scalar degree \(D\). The continued ordered sector in the preceding audit was

$$
C_a(t,u)
=\frac{(-1)^a t^{a(a+1)/2}}{(t;t)_a}
\frac{(u;u)_\infty}{(t^{-a}u;u)_\infty}.
\tag{5}
$$

In the construction below, a meromorphic expression such as (5) is first evaluated as a residue of (2), then the complete same-level pair is expanded radially. This prescription differs from expanding (5) in \(u\) with \(t\) fixed.

## Exact paired residue

For \(a\ge1\), the two poles at radial level \(a\) are

$$
\zeta=t^{-a},\qquad \zeta=u^{-a}.
\tag{6}
$$

Their combined normalized contribution is

$$
F_{a,N}(t,u)
=\bigl[t^{aN}C_a(t,u)+u^{aN}C_a(u,t)\bigr]_{\mathrm{paired\ radial}}.
\tag{7}
$$

The bracket will now be defined without a singular denominator. Set

$$
A_a=\frac{a(a-1)}2,
\qquad X=t^a,\qquad Y=u^a,
\tag{8}
$$

and introduce the auxiliary Laurent series

$$
K_a(z;t,u)
=\frac1{1-z}
\prod_{j=1}^{a-1}\frac1{(1-z/t^j)(1-z/u^j)}
\prod_{j=a+1}^{\infty}\frac1{(1-t^j/z)(1-u^j/z)}.
\tag{9}
$$

Give \(z\) radial degree \(a\). Every nonconstant factor in its geometric expansion then has strictly positive radial degree. The expression

$$
\boxed{
F_{a,N}
=-S(t,u)(tu)^{-A_a}
\frac{X^{N+2a}K_a(X;t,u)-Y^{N+2a}K_a(Y;t,u)}{X-Y}
}
\tag{10}
$$

defines the pair in (7) coefficientwise, with each integer-power divided difference taken before the radial sum. In particular, (10) remains defined when \(X=Y\), including every angular collision \((T/U)^a=1\).

To verify (10), remove both factors in (6) from (2), writing

$$
\Xi(\zeta)=\frac{Q_a(\zeta)}{(1-\zeta X)(1-\zeta Y)}.
\tag{11}
$$

The combined coefficient from the two simple poles is

$$
S(t,u)\frac{X^{N+1}Q_a(X^{-1})-Y^{N+1}Q_a(Y^{-1})}{X-Y}.
\tag{12}
$$

For \(z\) at radial degree \(a\), invert the factor at level zero and both factors at every lower level. Their exact product gives

$$
Q_a(z^{-1})
=-z^{2a-1}(tu)^{-A_a}K_a(z;t,u),
\tag{13}
$$

which proves (10).

The absence of an angular denominator can also be checked purely algebraically. For every integer \(L\),

$$
\frac{X^L-Y^L}{X-Y}
=
\begin{cases}
\displaystyle\sum_{b=0}^{L-1}X^{L-1-b}Y^b,&L\ge1,\\[5pt]
0,&L=0,\\[5pt]
\displaystyle-(XY)^L\sum_{b=0}^{-L-1}X^{-L-1-b}Y^b,&L\le-1.
\end{cases}
\tag{14}
$$

Thus each coefficient of (10) is a finite Laurent polynomial. The lowest radial degree is at least

$$
\boxed{\operatorname{ord}_\rho F_{a,N}\ge a(N+a).}
\tag{15}
$$

Indeed, the constant term of \(K_a\) contributes degree
\(a(N+2a-1)-2A_a=a(N+a)\); every other term adds positive degree. This argument also applies when a term in (14) has negative exponent \(L\), because the divided difference reduces its total radial degree by exactly \(a\).

## Remaining contour coefficient

After crossing the pole at \(\zeta=1\) and the paired levels \(1,\ldots,K\), expand the rational factors in the annulus after level \(K\). Its rank-generating Laurent series is explicitly

$$
\begin{aligned}
\Xi^{[K]}(\zeta;t,u)
={}&-\zeta^{-(2K+1)}(tu)^{-K(K+1)/2}
\frac1{1-\zeta^{-1}}\\
&\times\prod_{j=1}^{K}
\frac1{(1-\zeta^{-1}t^{-j})(1-\zeta^{-1}u^{-j})}\\
&\times\prod_{j=K+1}^{\infty}
\frac1{(1-\zeta t^j)(1-\zeta u^j)}.
\end{aligned}
\tag{16}
$$

Define

$$
E_{K,N}(t,u)=[\zeta^N]\Xi^{[K]}(\zeta;t,u).
\tag{17}
$$

This is a well-defined radial series even though both signs of the \(\zeta\) exponent occur. To see its order directly, let \(B\) be the total occupation count from the last line of (16), and let \(A\) be the total count from the preceding reciprocal factors, including \((1-\zeta^{-1})^{-1}\). The required \(\zeta\) exponent imposes

$$
B-A-(2K+1)=N.
\tag{18}
$$

Every high factor has degree at least \(K+1\) per occupation; every low reciprocal factor has degree at least \(-K\) per occupation. Including the prefactor in (16), the degree is therefore at least

$$
\begin{aligned}
-K(K+1)+(K+1)B-KA
&=(K+1)(N+K+1)+A.
\end{aligned}
\tag{19}
$$

At a fixed degree this bounds \(A\), then \(B\), then all occupied high levels. There are only finitely many choices. In particular,

$$
\boxed{\operatorname{ord}_\rho E_{K,N}\ge(K+1)(N+K+1).}
\tag{20}
$$

The residue theorem, or a change of the geometric expansion of one pair of factors, now gives the exact identity

$$
\boxed{
R_N(t,u)
=1+\sum_{a=1}^{K}F_{a,N}(t,u)+S(t,u)E_{K,N}(t,u).
}
\tag{21}
$$

For a contour derivation take \(|T|=|U|=1\), \(|\rho|\) small, and an outer rank contour between levels \(K\) and \(K+1\). The pole at one contributes \(1\) after multiplication by \(S\). The next poles give (12). Equation (16) is the ordinary expansion on that outer contour. Distinct generic phases justify separate residues first; formula (14) extends their paired value to coincident phases. This contour argument is finite at each radial order by (19).

Equivalently, the initial deformation gives \(R_N=1+SE_{0,N}\), and subsequent deformations give

$$
S(E_{a-1,N}-E_{a,N})=F_{a,N}.
\tag{22}
$$

For a physical height cutoff \(H\), put \(D=\lfloor H/2\rfloor\) and

$$
M=\max\{a\ge0:a(N+a)\le D\}
=\left\lfloor\frac{\sqrt{N^2+4D}-N}{2}\right\rfloor.
\tag{23}
$$

Equations (20) and (21) prove the promised finite expression:

$$
\boxed{
\mathsf T_D R_N
=\mathsf T_D\left(1+\sum_{a=1}^{M}F_{a,N}\right).
}
\tag{24}
$$

One may apply the original positive-charge projection to both sides afterwards. Unlike the ordered single-sum sectors, the paired terms are individually radially admissible, and the cutoff is \(O(H/N)\) when \(H/N^2\) is small.

## Uniform Wiener estimate

For a radially admissible Laurent series define

$$
\|F\|_r=\sum_{i,j}|[t^iu^j]F|\,r^{i+j},
\qquad 0<r<1.
\tag{25}
$$

The weights use total degree, even for negative individual exponents. This is a submultiplicative norm when finite; radial truncation and positive-cone projection contract it.

All coefficients of the geometric expansion of \(K_a\) are nonnegative. At \(|t|=|u|=r\), with \(z\) assigned modulus \(r^a\), its weighted coefficient sum is

$$
Z_a(r)
=\frac1{(1-r^a)(r;r)_{a-1}^{2}(r;r)_\infty^{2}}.
\tag{26}
$$

Let

$$
D_a(r)
=\frac{r^a}{1-r^a}
+2\sum_{j=1}^{a-1}\frac{r^j}{1-r^j}
+2\sum_{j\ge1}\frac{r^j}{1-r^j}.
\tag{27}
$$

The sum of the absolute \(z\)-exponent times its coefficient weight is at most \(Z_aD_a\): the exponent is bounded by the total occupation count, whose mean in each geometric factor is its parameter divided by one minus that parameter.

For an integer power, (14) has coefficient norm \(|L|r^{a(L-1)}\). Apply this term by term to (10), using
\(|N+2a+n|\le N+2a+|n|\) for a term with \(z\)-exponent \(n\). Since

$$
\|S\|_r\le\prod_{j\ge1}(1+r^j)^2,
\tag{28}
$$

we obtain the explicit bound

$$
\boxed{
\|F_{a,N}\|_r
\le r^{a(N+a)}
\prod_{j\ge1}(1+r^j)^2\,
Z_a(r)\,[N+2a+D_a(r)].
}
\tag{29}
$$

In particular, this estimate has no loss at \(t^a=u^a\). The cancellation was taken before the norm.

For a uniform simpler bound put \(r=e^{-\tau}\), \(\tau>0\), and define

$$
\begin{aligned}
\mathcal C(\tau)&=\frac{\exp(5\pi^2/(6\tau))}{1-e^{-\tau}},\\
\mathcal D(\tau)&=\frac{5e^{-\tau}}{1-e^{-\tau}}
-\frac4\tau\log(1-e^{-\tau}).
\end{aligned}
\tag{30}
$$

Then

$$
\boxed{
\|F_{a,N}\|_{e^{-\tau}}
\le \mathcal C(\tau)
\,[N+2a+\mathcal D(\tau)]
\,e^{-\tau a(N+a)}.
}
\tag{31}
$$

For the constants, use
\(-\log(r;r)_\infty\le\pi^2/(6\tau)\),
\(2\sum_{j\ge1}\log(1+e^{-\tau j})\le\pi^2/(6\tau)\),
and the decreasing-function estimate

$$
\sum_{j\ge1}\frac1{e^{\tau j}-1}
\le\frac1{e^\tau-1}-\frac1\tau\log(1-e^{-\tau}).
\tag{32}
$$

Consequently the shell cost is \(\exp[O(\tau^{-1})]\) times a polynomial factor, uniformly in \(a,N\). It is stronger on this boundary than an \(\exp[O(a^2\tau^{-2})]\) estimate.

Equation (31) also proves absolute convergence of the paired series in (25). Together with (20), it yields

$$
R_N=1+\sum_{a\ge1}F_{a,N}
\tag{33}
$$

in that Wiener space. For example, with \(b=K+1\) and \(q=e^{-\tau(N+2b+1)}\),

$$
\left\|R_N-1-\sum_{a=1}^{K}F_{a,N}\right\|_{e^{-\tau}}
\le\mathcal C(\tau)e^{-\tau b(N+b)}
\left[
\frac{N+2b+\mathcal D(\tau)}{1-q}
+\frac{2q}{(1-q)^2}
\right].
\tag{34}
$$

This follows from \((b+n)(N+b+n)\ge b(N+b)+n(N+2b+1)\) for nonnegative integer \(n\).

## Full-source boundary

The essential operations in this proof are explicit: cross every pole at a fixed radial level, combine its complete residue before an angular norm, and keep the remaining contour as the coefficient (16). The onset in (20) follows from the balance between occupied lower and higher rank modes, rather than from an ordered giant-sector Taylor series.

For the complete physical index, the Hall–Littlewood rank-generating expression is

$$
\sum_{N\ge0}I_N\zeta^N
=\frac1{(\zeta;t)_\infty}
\sum_\lambda a_\lambda(t;g)\zeta^{\ell(\lambda)},
\qquad
g_k=1-\frac{(1-u^k)(1-v^k)}{(1-p^k)(1-q^k)}.
\tag{35}
$$

On the boundary (1), \(g_k=u^k\) makes \(a_\lambda=u^{|\lambda|}\), giving the second product in (2). This simplification does not hold for the complete source. Thus (16), the complete pole list (6), and the resulting norm estimate have not been established for (35). One cannot insert the full source into (29) without deriving its additional collective pole current and its remaining-contour order.

The concrete result is (24), with the bound (29) or (31), for the entire paired residue on the stated balanced boundary. The useful next object for the full problem is the analogue of the explicit remaining contour (16); a letterwise estimate of the dual source alone does not identify it.
