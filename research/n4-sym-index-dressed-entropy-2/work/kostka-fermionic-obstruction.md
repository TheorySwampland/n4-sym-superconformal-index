# Extensive low-degree Kostka Gram weight

Date: 2026-10-28. Status: new analytic lower bound for an auxiliary positive Kostka Gram polynomial, awaiting independent review. This is an obstruction to a uniform subquadratic Gram estimate, not a lower bound for the signed index.

The unit entry, authoritative problem, and current report were read in full. The Markdown style skill is applied. No numerical study was used.

## Result

Write

\[
K_{\mu\lambda}(q)=\sum_{r\ge0}k_{\mu\lambda,r}q^r,
\qquad
T_\lambda(A)=\sum_\mu\sum_{r+s\le A}
k_{\mu\lambda,r}k_{\mu\lambda,s}.
\tag{1}
\]

There is a family of partitions \(\lambda_N\), for every sufficiently large integer \(N\), such that

\[
\ell(\lambda_N)\le N,\qquad
|\lambda_N|\le5N^2,\qquad
\frac{|\lambda_N|}{N^2}\longrightarrow5,
\]

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log T_{\lambda_N}(5N^2)
\ge\frac14\log14>0.
}
\tag{2}
\]

A single Kostka–Foulkes polynomial in this Gram sum has full degree \(\Theta(N^3)\). Its coefficients below degree \(O(N^2)\) nevertheless produce the positive rate in (2). Consequently, the large full polynomial degree does not by itself make the retained scalar-degree Gram norm subquadratic. The family has macroscopic length and area, and its multinomial dimension satisfies \(\log M_{\lambda_N}/N^2\to\infty\), so it is outside the previously removed low-area and small-multinomial shape classes.

## Fermionic input

The only external theorem used is the positive fermionic formula in [Kirillov, *Ubiquity of Kostka polynomials*, Corollary 4.4, equations (4.2)–(4.3)](https://arxiv.org/pdf/math/9912094#page=41). In the notation needed here, a configuration for \(K_{\mu\lambda}(q)\) has \(\nu^{(0)}=\lambda\),

\[
|\nu^{(i)}|=\sum_{r>i}\mu_r,
\qquad
P_j^{(i)}=Q_j(\nu^{(i-1)})-2Q_j(\nu^{(i)})+Q_j(\nu^{(i+1)})\ge0,
\]

where \(Q_j(\rho)=\sum_r\min(j,\rho_r)\). Its contribution is

\[
q^{c(\nu)}
\prod_{i,j\ge1}
\begin{bmatrix}P_j^{(i)}+m_j(\nu^{(i)})\\m_j(\nu^{(i)})\end{bmatrix}_q,
\qquad
c(\nu)=\sum_{i,j\ge1}
\binom{(\nu^{(i-1)})'_j-(\nu^{(i)})'_j}{2}.
\tag{3}
\]

Every summand has nonnegative coefficients. Thus one explicit admissible configuration supplies a coefficientwise lower bound.

## Explicit configuration

Fix integers \(L\ge2\), \(k\ge1\), and put

\[
B=\frac{L(L-1)}2,\qquad C=k(L-1)+1,
\]

\[
a_i=C+L-i,\qquad b_i=k(L-i),\qquad1\le i\le L.
\tag{4}
\]

The positive \(a_i\)'s strictly decrease, the positive \(b_i\)'s strictly decrease, and \(a_L>b_1\). Define

\[
\lambda=(a_1,\ldots,a_L,b_1,\ldots,b_{L-1}),
\qquad
\mu=(a_1+b_1,\ldots,a_L+b_L).
\tag{5}
\]

Both are partitions, and

\[
\ell(\lambda)=2L-1,\quad\ell(\mu)=L,\quad
D=|\lambda|=|\mu|
=LC+(k+1)B
=\frac{3k+1}{2}L(L-1)+L.
\tag{6}
\]

Let \(\nu^{(i)}\) be the partition whose parts are

\[
a_{i+1},\ldots,a_L,b_{i+1},\ldots,b_L,
\qquad0\le i\le L,
\tag{7}
\]

with zero parts omitted, and set all subsequent configurations to the empty partition. Formula (7) gives \(\nu^{(0)}=\lambda\) and the required size constraint. With \(a_{L+1}=b_{L+1}=0\), its vacancy number is

\[
P_j^{(i)}
=\min(j,a_i)+\min(j,b_i)
-\min(j,a_{i+1})-\min(j,b_{i+1})\ge0.
\tag{8}
\]

Thus the configuration is admissible at every \(i,j\). All of its strings have multiplicity one, since the positive \(a\)- and \(b\)-ranges are disjoint. For \(r>i\), a string of length \(a_r\) has

\[
P_{a_r}^{(i)}=b_i-b_{i+1}=k,
\tag{9}
\]

because \(a_r\le a_{i+1}\) and \(a_r>b_i\). A string of positive length \(b_r\) instead has \(P_{b_r}^{(i)}=0\), since \(b_r\le b_{i+1}<a_{i+1}\).

The difference of consecutive column lengths in (3) is

\[
(\nu^{(i-1)})'_j-(\nu^{(i)})'_j
=\mathbf1_{j\le a_i}+\mathbf1_{j\le b_i}.
\tag{10}
\]

Its binomial contribution is one precisely when \(j\le b_i\). Therefore

\[
c(\nu)=\sum_i b_i=kB.
\tag{11}
\]

There are \(\sum_{i=1}^{L-1}(L-i)=B\) strings of the first kind (9). Each supplies \(\begin{bmatrix}k+1\\1\end{bmatrix}_q=1+q+\cdots+q^k\). Every string of the second kind contributes one. The single summand (3) is consequently

\[
\boxed{
K_{\mu\lambda}(q)
\succeq q^{kB}(1+q+\cdots+q^k)^B,
}
\tag{12}
\]

where \(\succeq\) denotes coefficientwise domination.

## Scalar prefix

Since the Gram polynomial contains \(K_{\mu\lambda}(q)^2\), positivity gives

\[
\sum_\eta K_{\eta\lambda}(q)^2
\succeq q^{2kB}(1+q+\cdots+q^k)^{2B}.
\tag{13}
\]

The polynomial after the displayed monomial is symmetric around degree \(kB\), and its total coefficient mass is \((k+1)^{2B}\). Hence at least half of that mass occurs at degrees at most its center. For every integer \(A\ge3kB\),

\[
\boxed{
T_\lambda(A)\ge\frac12(k+1)^{2B}.
}
\tag{14}
\]

This finite-size bound uses only the symmetric coefficient pairing; no central-limit estimate or saddle approximation is needed.

Now take \(L=\lfloor N/2\rfloor\) and \(k=13\). The area, length, and required scalar cutoff are exactly

\[
D=20L^2-19L\le5N^2,
\qquad\ell(\lambda)=2L-1\le N,
\]

\[
3kB=\frac{39}{2}L(L-1)
\le\frac{39}{8}N^2<5N^2.
\tag{15}
\]

Thus (14) applies to the original proposed scalar cutoff \(A=5N^2\) through every integer rank. Since \(2B/N^2\to1/4\), it proves (2).

For comparison, a uniformly spaced staircase gives a slightly weaker version with a simpler content partition. Take \(a_i=k(2L-i)\), \(b_i=k(L-i)\). Then \(\lambda=k(2L-1,2L-2,\ldots,1)\), the same argument proves (12), and \(D=kL(2L-1)\). The choice \(k=12\) obeys \(D\le6N^2\), \(3kB\le(9/2)N^2\), and gives rate at least \(\frac14\log13\) below scalar cutoff \(5N^2\).

## Full degree and shape size

The standard degree formula is \(\deg K_{\mu\lambda}=n(\lambda)-n(\mu)\). Here the \(a\)-parts precede the \(b\)-parts in \(\lambda\), while \(\mu_i=a_i+b_i\), so direct subtraction gives

\[
n(\lambda)-n(\mu)
=L\sum_i b_i=kLB=\Theta(N^3).
\tag{16}
\]

The finite-degree summand isolated in (12) has degrees only from \(kB\) through \(2kB\), all quadratic in rank. This explicitly realizes the disparity between full polynomial degree and substantial low-degree coefficient weight.

Finally \(\max_i\lambda_i=O_k(N)\), while \(D\asymp_k N^2\). The multinomial dimension satisfies

\[
M_\lambda=\frac{D!}{\prod_i\lambda_i!}
\ge\left(\frac{D}{e\max_i\lambda_i}\right)^D,
\]

using \(D!\ge(D/e)^D\) and \(\lambda_i!\le\lambda_i^{\lambda_i}\). Therefore \(\log M_\lambda\ge D\log N-O_k(D)\), which verifies the claimed escape from every fixed \(M_\lambda\le e^{cN^2}\) cutoff.

## Scope

This result rules out a bound \(T_\lambda(A)=e^{o(N^2)}\) that is uniform over \(D=O(N^2)\), \(\ell(\lambda)\le N\), and retained scalar degree \(A=O(N^2)\), including the benchmark-relevant restrictions \(D\le6N^2\), \(A\le5N^2\). It does not rule out a finite positive Gram-pressure bound that improves the previous complete coefficient norm.

The actual trace also contains cycle characters, the complete physical source, scalar denominators, and the SU factor. Equation (2) neither lower-bounds that signed assembly nor supplies a coefficient-window lower bound for the original index. Any argument that succeeds after this obstruction must use a quantitative positive Gram rate or additional cancellation beyond low-degree support alone.
