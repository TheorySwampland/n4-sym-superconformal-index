# Unrestricted physical source coefficient on a paired chart

Date: 2026-10-23. Batch 36. The complete physical source restricted to an admissible radial-pair alphabet has an exact factorization into its Macdonald-face polynomial and a transverse series. Every coefficient of that series is a finite Laurent polynomial. At transverse degree \(D\), it has additional flavor degree at most \(2D\), anchor degree at most \(D\), and negative first-nome degree at most \((3a+1)D\) in the adapted physical chart. It introduces no first-nome denominator.

The coefficient count is bounded by a colored-partition generating function with \(4aN^2\) colors. Consequently its additional coefficient pressure through \(D\le\eta N^2\) is \(O_a(\eta\log(1/\eta))\), and the entire relative source has controlled pressure on a fixed sufficiently small transverse disk at \(p=e^{-\beta/N}\). These bounds retain every physical source degree and its negative nome grading; no finite-degree Pieri approximation is used.

These are exact source statements on a paired chart. Applying them to the full highest antipodal aggregate still requires a valid completed paired-current representation, including connected contacts and any normal derivative currents. The known regular matching period alone does not supply that representation.

The [entry](../ENTRY.md) was reread in full after commit f7515a8. The finite alphabet is derived in the companion [paired source alphabet note](macdonald-paired-source-alphabet-36.md). The distinction between a regular matching current and its missing connected completion is recorded in [the radial-color current](double-scalar-radial-color-current-34.md). The [batch-35 physical source-radius theorem](antipodal-source-radius-obstruction-35.md) is retained throughout: there is no assertion of a rank-independent physical source bidisc at fixed \(p<1\).

## Finite alphabet and physical source

Let \(N=2m\), \(a\ge1\), \(t_0=-p^{-a}\), and use an admissible paired gauge alphabet

\[
Z=\bigsqcup_{i=1}^{m}\{y_i,-p^{j_i}y_i\},
\qquad -a\le j_i\le a.
\tag{1}
\]

The \(y_i\) are independent nonzero anchor variables. Let \(\varepsilon\) denote the genuine sign letter, so \(p_n[\varepsilon]=(-1)^n\). Then

\[
C=-\frac{1-\varepsilon p^{-a}}{1-p}ZZ^*
\tag{2}
\]

is a finite alphabet with positive multiplicities and exactly

\[
M=aN^2
\tag{3}
\]

letters. The minus sign in (2) is virtual subtraction. Every actual letter of \(C\) has the form

\[
x=\sigma p^e\,y_i/y_k,
\qquad
\sigma\in\{1,-1\},\qquad
-3a\le e\le2a-1.
\tag{4}
\]

For completeness, its ordered pair block is

\[
\begin{aligned}
C_{jk}={}&
[a-k]_p(p^{j-a}+\varepsilon p^{-a})\\
&+[a+k]_p(p^{-k-a}+\varepsilon p^{j-k-a}),
\qquad [r]_p=1+p+\cdots+p^{r-1},
\end{aligned}
\tag{5}
\]

and \(C=\sum_{i,k}(y_i/y_k)C_{j_i j_k}\). Both integers \(a\pm k\) are nonnegative. Each block has \(4a\) letters, proving (3), and the displayed exponents prove (4).

Retain the complete physical relation

\[
q=-p^{-a-1}uz,\qquad
B=\frac{u+z-uz-q}{1-q}.
\tag{6}
\]

The physical source relative to the Macdonald axis, evaluated on (1), is exactly

\[
E_C(u,z;p)=\Omega[-CB]
=\prod_{x\in C}
\frac{(ux;q)_\infty(zx;q)_\infty}
{(uzx;q)_\infty(qx;q)_\infty}.
\tag{7}
\]

Here \(\Omega[A]=\exp(\sum_{n\ge1}p_n[A]/n)\), with all fugacities acted on by the Adams operations. At \(z=0\),

\[
Q_C(u):=E_C(u,0;p)=\prod_{x\in C}(1-ux).
\tag{8}
\]

This is the entire original Macdonald-face source restricted to the paired alphabet, including its Cartan contribution. Its degree is \(M\).

## Exact transverse polynomial

Set \(\kappa=-p^{-a-1}\), so \(q=\kappa uz\). Removing only the \(k=0\) factor \(1-ux\) from the numerator product in (7) gives the formal factorization

\[
\boxed{
E_C(u,z;p)=Q_C(u)\sum_{D\ge0}z^DP_D(u;C,\kappa).
}
\tag{9}
\]

It holds even at zeros of \(Q_C\): the right-hand factor is defined directly by the product below, so no inverse of \(Q_C\) is introduced.

The complete relative product is

\[
\boxed{
\sum_{D\ge0}z^DP_D
=\prod_{x\in C}\prod_{n\ge1}
\frac{
(1-x\kappa^n u^{n+1}z^n)
(1-x\kappa^{n-1}u^{n-1}z^n)}
{
(1-x\kappa^{n-1}u^nz^n)
(1-x\kappa^nu^nz^n)}.
}
\tag{10}
\]

Equivalently it is \(\Omega[-Cz(1-u)(1-\kappa u)/(1-\kappa uz)]\). Formula (10) follows by reindexing the four products in (7); it retains both numerator subtractions and the denominator geometric series.

Every nonconstant monomial selected from a factor of transverse weight \(n\) has one letter \(x\), \(\kappa\)-degree at most \(n\), and \(u\)-degree at most \(n+1\le2n\). A repeated denominator selection has the corresponding repeated cost. Consequently, for every \(D\ge0\),

\[
\boxed{
\begin{aligned}
P_D&\in\mathbb Z[C,\kappa,u],\\
\deg_C P_D&\le D,\qquad
\deg_\kappa P_D\le D,\qquad
\deg_uP_D\le2D.
\end{aligned}
}
\tag{11}
\]

The notation \(\mathbb Z[C,\kappa,u]\) treats the finite letters as variables before their specialization in (4). It is symmetric under their permutation. At each fixed \(D\), only \(n\le D\) in (10) can occur, so (11) is an ordinary finite polynomial statement.

In particular,

\[
\deg_u[z^D]E_C\le aN^2+2D.
\tag{12}
\]

No first-nome Pochhammer denominator remains in \(P_D\). Thus a legitimate residue operation whose \(z=0\) boundary product is already controlled does not acquire extra first-nome denominators from this restricted source coefficient. This does not bound the denominators created by the residue operation itself.

## Adapted physical grading

Use the requested coordinate

\[
u=p^av,\qquad q=-vz/p.
\tag{13}
\]

Let \(\widetilde P_D(v;p,y)=P_D(p^av;C,-p^{-a-1})\). The four arguments in the \(n\)-th factor of (10), after their common \(z^n\) is omitted, become

\[
\begin{array}{c|c}
\text{factor}&\text{argument}\\ \hline
\text{first numerator}&(-1)^n x p^{a-n}v^{n+1}\\
\text{second numerator}&(-1)^{n-1}x p^{1-n}v^{n-1}\\
\text{first denominator}&(-1)^{n-1}x p^{a+1-n}v^n\\
\text{second denominator}&(-1)^n x p^{-n}v^n.
\end{array}
\tag{14}
\]

Each additional nome exponent in (14) is at least \(-n\). With (4) and at most \(D\) selected letter occurrences, this proves the full support statement

\[
\boxed{
\begin{gathered}
0\le\deg_v\widetilde P_D\le2D,\\
-(3a+1)D\le\deg_p\widetilde P_D\le(3a-1)D,\\
\sum_i\nu_i=0,\qquad
\sum_i|\nu_i|\le2D
\quad\text{for every anchor monomial }y^\nu.
\end{gathered}
}
\tag{15}
\]

For the upper nome bound, the extra exponent in (14) is at most \(a\), while the letter exponent is at most \(2a-1\), and there are at most \(D\) occurrences. The lower bound instead uses the total transverse weight \(\sum n=D\), so it retains the correlation between the nome and transverse degrees.

The anchor estimate follows because every selected letter in (4) is one root monomial \(y_i/y_k\). Thus the positive anchor degree is at most \(D\), independently of the gauge rank.

Equation (15) is before any anchor contact residue or radial substitution. A later substitution such as \(y_i/y_k=p^\ell\) with \(|\ell|=O(N)\) can produce the additional \(O(ND)\) nome shift observed in the actual mixed source divisor. It would be incorrect to discard that subsequent shift.

## Coefficient count without an occupation cutoff

Let \(\|P_D\|_1\) denote the sum of the absolute integer coefficients before the letter specialization; its specialization can only reduce this norm by collisions and cancellations. Taking absolute values of the finite product coefficients in (10) gives

\[
\sum_{D\ge0}\|P_D\|_1s^D
\ \preccurlyeq\
\prod_{n\ge1}
\left(\frac{1+s^n}{1-s^n}\right)^{2M}
\ \preccurlyeq\
\prod_{n\ge1}(1-s^n)^{-4M}.
\tag{16}
\]

The symbol \(\preccurlyeq\) means coefficientwise inequality of nonnegative series. The first majorant keeps the two fermionic numerators and the two geometric denominators per letter. The second follows from \(1+s^n\preccurlyeq(1-s^n)^{-1}\).

If \(p_K(D)\) is the \(K\)-colored partition number, then

\[
\boxed{\|\widetilde P_D\|_1\le p_{4aN^2}(D).}
\tag{17}
\]

This counts all occupation vectors and all mode numbers at once; there is no factor \(D!\) or a separate \(N^{2D}\) estimate.

For \(0<s\le1/2\),

\[
\log\prod_{n\ge1}(1-s^n)^{-4M}
\le\frac{4Ms}{(1-s)^2}\le16Ms.
\tag{18}
\]

Cauchy coefficient extraction with \(s=D/(16M)\) therefore gives, for \(1\le D\le8M\),

\[
\boxed{
\log p_{4M}(D)
\le D\left[1+\log\frac{16M}{D}\right].
}
\tag{19}
\]

There is also the unrestricted bound

\[
\log p_{4M}(D)
\le2\pi\sqrt{\frac{2MD}{3}}\qquad(D\ge1).
\tag{20}
\]

Indeed, at \(s=e^{-\gamma}\), expanding the logarithm gives
\(\log\prod_n(1-e^{-\gamma n})^{-1}\le\pi^2/(6\gamma)\); minimizing
\(\gamma D+2\pi^2M/(3\gamma)\) proves (20).

Thus, for \(0<\eta\le a\),

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+\sum_{0\le D\le\eta N^2}
\|\widetilde P_D\|_1\right)
\le\eta\left[1+\log\frac{16a}{\eta}\right].
}
\tag{21}
\]

The right side tends to zero as \(\eta\downarrow0\). This is a bound for the additional complete source polynomial, not for an isolated geometric term of the index.

## A full transverse norm at the entropy nome scale

Fix \(\beta>0\) and set \(\rho_N=e^{-\beta/N}\). Give \(v\) and \(p\) radius \(\rho_N\), and all formal anchors radius one. For the Laurent-polynomial coefficient norm in these variables, (15) and (17) imply

\[
\|\widetilde P_D\|_{\rho_N}
\le
e^{(3a+1)\beta D/N}\,p_{4aN^2}(D).
\tag{22}
\]

No unit-torus prescription for the physical current is made here; radius one for the formal anchors only specifies a coefficient norm.

In particular the complete relative source, with every \(D\ge0\) retained, satisfies

\[
\begin{aligned}
\sum_{D\ge0}R^D\|\widetilde P_D\|_{\rho_N}
&\le
\prod_{n\ge1}(1-r_N^n)^{-4aN^2},\\
r_N&=R\,e^{(3a+1)\beta/N}<1.
\end{aligned}
\tag{23}
\]

For each fixed \(0<R<1\), the inequality applies for all sufficiently large \(N\). It gives the explicit additional pressure bound

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(\sum_{D\ge0}R^D
\|\widetilde P_D\|_{\rho_N}\right)
\le4a\sum_{n\ge1}-\log(1-R^n).
}
\tag{24}
\]

The right side is \(4aR+O_a(R^2)\) as \(R\downarrow0\). Keeping the first majorant in (16) can improve the bound, but is unnecessary for its vanishing at the source origin.

The bounded-degree norm version of (21) is unchanged by (22), since its extra logarithmic cost is \(O_a(\eta N)\). Thus both a full small-radius source estimate and the original finite transverse grading are available on every admissible paired chart.

## Normal jet with the full source retained

The source estimate also permits finitely many derivatives normal to the paired locus. Introduce independent local variables

\[
t=t_0e^\tau,\qquad
Z_l=Z_l^0e^{\xi_l},\qquad
\vartheta=(\tau,\xi_1,\ldots,\xi_N),
\tag{25}
\]

where \(Z^0\) is the paired alphabet (1), and keep \(u=p^av\). Let \(\mathscr R(\vartheta)\) be the ratio of the full physical source to the full \(z=0\) source at the same \(t,Z,u,p\). Its exact logarithm is

\[
\log\mathscr R(\vartheta)
=\sum_{n\ge1}
\frac{1-t^n}{1-p^n}
X_n(Z)\,
\frac{z^n(1-u^n)(1-(tu/p)^n)}
{n(1-(tuz/p)^n)},
\qquad
X_n(Z)=p_n(Z)p_{-n}(Z).
\tag{26}
\]

At \(\vartheta=0\), this is precisely the relative source in (10). Thus the baseline remains the complete \(z=0\) integrand even when normal derivatives are taken.

There is an exact denominator-count statement. For every multi-index \(\alpha\) with \(J=|\alpha|\), and every \(D\), the coefficient
\([\vartheta^\alpha z^D]\mathscr R\) is a finite sum of Laurent-polynomial numerators divided by products of the form

\[
\boxed{
\prod_{r=1}^{s}(1-p^{n_r}),\qquad
s\le J,\qquad 1\le n_r\le D.
}
\tag{27}
\]

Numerical constants from divided derivatives are not counted in (27). For \(J=0\), the empty denominator is the polynomial theorem (11).

To prove (27), write

\[
\mathscr R(\vartheta)
=\mathscr R(0)
\exp\{\log\mathscr R(\vartheta)-\log\mathscr R(0)\}.
\tag{28}
\]

Each positive-normal-degree coefficient of the logarithmic difference in (28) comes directly from (26), hence has one factor \((1-p^n)^{-1}\). At fixed \(z^D\), expanding the \(q\)-denominator is finite and only \(n\le D\) can appear. A normal coefficient of total order \(J\) in the exponential uses at most \(J\) such logarithmic factors. Finally \(\mathscr R(0)\) has polynomial coefficients by (11). This proves (27) without expanding a singular Macdonald eigenbasis.

The derivative operation changes coefficients but not their fugacity exponents. Before expanding the positive-nome denominators in (27), the lower nome degree remains at least \(-(3a+1)D\), the flavor degree is at most \(2D\), and the positive anchor degree is at most \(D\). Expanding \((1-p^n)^{-1}\) adds only nonnegative nome powers.

There is also a norm estimate retaining every transverse degree. Fix \(\beta>0\), \(R_0<1/4\), and

\[
\rho_N=e^{-\beta/N},\qquad r_N=cN^{-2}
\tag{29}
\]

with a fixed sufficiently small \(c>0\). Use the joint coefficient norm with \(p,v\) radius \(\rho_N\), \(z\) radius \(R\le R_0\), and formal anchors radius one. Uniformly on \(|\vartheta_l|\le r_N\), for sufficiently large \(N\),

\[
\left\|
\log\mathscr R(\vartheta)-\log\mathscr R(0)
\right\|_{\rho_N,R}
\le C_{a,\beta,R_0}N^3r_NR.
\tag{30}
\]

Here is a direct majorant. The numerator and gauge factors in the \(n\)-th term of (26) have coefficient norm at most \(C N^2\rho_N^{-3an}\) times \(e^{Cnr_N}\). Their variation supplies a factor \(Cnr_N\). Varying the \(q\)-denominator obeys the same bound after replacing its power by two. The factor \(n\) cancels the \(1/n\) in (26). Consequently the norm of the logarithmic difference is bounded by

\[
C N^2r_N
\sum_{n\ge1}
\frac{\rho_N^{-3an}e^{Cnr_N}R^n}
{(1-\rho_N^n)(1-e^{nr_N}R^n)^2}.
\tag{31}
\]

The elementary inequality
\((1-e^{-x})^{-1}\le1+x^{-1}\), with \(x=\beta n/N\), makes this sum \(O_{a,\beta,R_0}(NR)\). This proves (30). All denominators are estimated in the coefficient norm on the whole nome circle, rather than at one favorable real phase.

Combining (23), (28), and (30) yields

\[
\boxed{
\sup_{|\vartheta_l|\le r_N}
\|\mathscr R(\vartheta)\|_{\rho_N,R}
\le
\exp\{C_aN^2R+C_{a,\beta,R_0}NR\}.
}
\tag{32}
\]

For total normal order \(J\le C_0N\), Cauchy extraction costs \(r_N^{-J}=\exp[O_{C_0}(N\log N)]\). The number of multi-indices of total order at most \(C_0N\) in \(N+1\) variables is \(\exp[O_{C_0}(N)]\). Extracting \(D\le\eta N^2\) with \(R\) a sufficiently small constant times \(\eta\) therefore gives

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(
1+\sum_{\substack{D\le\eta N^2\\|\alpha|\le C_0N}}
\|[z^D\vartheta^\alpha]\mathscr R\|_{\rho_N}
\right)
\le C_a\eta+\eta\log\frac{C_a}{\eta},
}
\tag{33}
\]

for sufficiently small \(\eta>0\). The source cost still tends to zero with \(\eta\).

Thus a completed current of normal order \(O(N)\) need not be assumed to depend only on values on the paired locus. Its action on the additional physical source can use (27) and (33): the source adds at most \(O(N)\) first-nome denominator factors and a vanishing near-facet coefficient pressure. The existence, incidence, and norm of that completed current, and the cost of its unchanged \(z=0\) core, remain separate inputs.

## Exact limitation

The source factor \(Q_C\) in (9) is retained without taking a separate norm. Bounding its \(aN^2\) factors independently would already discard the Macdonald-face cancellation that produces the known subquadratic complete aggregate. Equations (21) and (24) therefore quantify only the cost of the additional source after that full \(z=0\) factor has been preserved.

A complete aggregate application needs an estimate for the actual paired anchor functional acting on \(Q_C\widetilde P_D\), with its contact boundaries, source-dependent poles, and unchanged filter. A bound only for its value on \(Q_C\) does not imply a bound on \(Q_C\widetilde P_D\). Likewise, an evaluation alphabet covering a critical locus does not prove that all normal derivative currents factor through its value there.

The [exact mixed pole](antipodal-source-radius-obstruction-35.md) is consistent with (15)–(24): its rank-dependent source divisor can arise from the subsequent anchor operation, which can shift a degree-\(D\) anchor polynomial by \(O(ND)\) in the nome. The source calculation itself neither removes that divisor nor transfers an isolated \(U(N)\) component to the original \(SU(N)\) coefficient chamber.
