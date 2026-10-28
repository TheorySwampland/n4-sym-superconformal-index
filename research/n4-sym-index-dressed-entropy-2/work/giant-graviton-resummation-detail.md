# Exact boundary resummation of the wrapping tail

Date: 2026-10-28. Status: analytic identity and coefficient bound; not an entropy asymptotic. The derivation has not received independent review.

This note gives an explicit finite expression for the infinite wrapping tail attached to every Hall–Littlewood partition length forbidden by the original rank. It is valid before the physical source is specialized, so it retains all source species. The formula identifies the exact scalar valuation of the tail and gives a uniform subquadratic coefficient bound for its normalized kernel when the wrapping cutoff is \(O(N)\). The normalization includes a potentially \(O(N^3)\) scalar charge shift, which must not be discarded in a local entropy argument.

## Convention and source

Use the authoritative [original problem](../input/81-n4-sym-index-dressed-entropy.md), with independent variables \((x,u,v,p)\), \(q=xuv/p\), and

\[
 f_m=x^m+(1-x^m)h_m,
 \qquad
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
 \tag{1}
\]

Write \(g_m=(1-x^m)h_m\) and \(G=\sum_{m\ge1}g_m/m\). Let \(a_\lambda\) be the diagonal coefficient of the power-sum substitution \(p_m\mapsto h_mp_m\) in the Hall–Littlewood basis of parameter \(x\). The finite-rank formula and the single-sum expansion used here are the established identities in [Huang, Section 2](https://arxiv.org/html/2610.18452v1#S2). Their interpretation is coefficientwise in transverse degree, with rational continuation of the smaller-rank factors; retaining their original gauge contours after \(x\mapsto x^{-1}\) is not the same prescription.

The two identities combine to give

\[
 I_{SU(N)}
 =\frac{(1-x)e^{-G}}{(x;x)_\infty}
 \sum_\lambda a_\lambda
 \sum_{k\ge0}
 \frac{(-1)^k x^{k(k-1)/2}
       (x^{N+1-\ell(\lambda)})^k}{(x;x)_k}.
 \tag{2}
\]

For a transverse monomial of degree \(H=b+c+d\), only symmetric-function degrees at most \(H\), and hence only finitely many partitions, contribute. Every inner sum in (2) is the ordinary Euler product at fixed \(0<|x|<1\). This is the setting of the resummation below. No limit in \(N\), source degree, or wrapping number is interchanged.

## Finite boundary identity

Define the truncated Euler series

\[
 S_M(y;x)=\sum_{k=0}^{M}
       \frac{(-1)^k x^{k(k-1)/2}y^k}{(x;x)_k},
 \qquad M\in\mathbb Z_{\ge0}.
 \tag{3}
\]

Coefficient comparison gives the exact recurrence

\[
 \boxed{
 S_M(y;x)=(1-y)S_M(xy;x)
 +\frac{(-1)^M x^{M(M+1)/2}y^{M+1}}{(x;x)_M}.}
 \tag{4}
\]

Indeed, if \(c_k=(-1)^kx^{k(k-1)/2}/(x;x)_k\), then

\[
 (1-x^k)c_k=-x^{k-1}c_{k-1}\qquad(k\ge1).
\]

These relations cancel every coefficient through \(y^M\) in the difference between the two sides of (4); the remaining coefficient of \(y^{M+1}\) is \(x^Mc_M\). The case \(M=0\) is included.

Take a forbidden partition length \(\ell=N+d\), \(d\ge1\). The complete Euler series is

\[
 S_\infty(x^{1-d};x)=(x^{1-d};x)_\infty=0,
 \tag{5}
\]

because one of its factors is \(1-x^0\). Its entire wrapping tail beyond \(M\) is therefore exactly \(-S_M(x^{1-d};x)\). Iterating (4) until its argument reaches one yields

\[
 \boxed{
 S_M(x^{1-d};x)
 =\frac{(-1)^M x^{M(M+1)/2}}{(x;x)_M}
 \sum_{r=0}^{d-1}(x^{1-d};x)_r
                  x^{(1-d+r)(M+1)}.}
 \tag{6}
\]

The last term uses \(S_M(1;x)=(-1)^Mx^{M(M+1)/2}/(x;x)_M\), which follows directly from (4) at \(y=1\). Formula (6) contracts an infinite wrapping tail to precisely \(d\) finite boundary terms. It multiplies the same complete \(a_\lambda\) as (2); none of its source content is removed or replaced.

## Exact scalar valuation

For a nonzero Laurent series regular after a finite scalar shift, let \(v_x\) denote its smallest power of \(x\). Put

\[
 v_{M,d}:=v_xS_M(x^{1-d};x).
\]

The valuation and leading coefficient are

\[
 \boxed{
 v_{M,d}=
 \begin{cases}
 \displaystyle\frac{M(M+1)}2-Md,&0\le M<d-1,\\[2mm]
 \displaystyle(M+1)\left(\frac M2-d+1\right),&M\ge d-1,
 \end{cases}
 \qquad
 [x^{v_{M,d}}]S_M(x^{1-d};x)=(-1)^M.}
 \tag{7}
\]

For \(M<d-1\), the \(k\)-th term of (3) has valuation

\[
 e_k=\frac{k(k+1)}2-kd.
\]

Its successive differences are \(e_{k+1}-e_k=k+1-d<0\), so the last term has the unique smallest valuation and proves the first line of (7).

For \(M\ge d-1\), rewrite (6) as

\[
 S_M(x^{1-d};x)
 =\frac{(-1)^M x^{(M+1)(M/2-d+1)}}{(x;x)_M}
 P_{M,d}(x),
 \tag{8}
\]
\[
 P_{M,d}(x)=\sum_{r=0}^{d-1}(-1)^r
 x^{r(M-d+2)+r(r-1)/2}
 \frac{(x;x)_{d-1}}{(x;x)_{d-1-r}}.
 \tag{9}
\]

Each quotient in (9) is a product of \(r\) ordinary polynomial factors. Every term with \(r>0\) contains a strictly positive power of \(x\), because \(M-d+2\ge1\). Hence \(P_{M,d}\) is an integer polynomial with constant term one, and the second line of (7) follows. The two lines agree when \(M=d-1\) is assigned to either formula.

For example, the first forbidden length \(d=1\) gives the particularly simple exact identity

\[
 \sum_{k>M}\frac{(-1)^kx^{k(k-1)/2}}{(x;x)_k}
 =-\frac{(-1)^Mx^{M(M+1)/2}}{(x;x)_M}.
 \tag{10}
\]

This cancellation concerns the complete signed tail. A bound on the sum of absolute values of the individual wrapping contributions need not reflect it.

## Uniform normalized coefficient bound

For a power series \(F\), define

\[
 \|F\|_{\le A}=\sum_{a=0}^{A}|[x^a]F|,
 \qquad A\in\mathbb Z_{\ge0},
\]

and let \(p(A)\) be the ordinary partition number, with \(p(0)=1\). All coefficients of \(1/(x;x)_j\) are nonnegative and at most \(p(a)\), so

\[
 \left\|\frac1{(x;x)_j}\right\|_{\le A}
 \le(A+1)p(A).
 \tag{11}
\]

The explicitly normalized null-block tail obeys

\[
 \boxed{
 \big\|x^{-v_{M,d}}S_M(x^{1-d};x)\big\|_{\le A}
 \le
 \begin{cases}
 (M+1)(A+1)p(A),&M<d-1,\\
 (2^d-1)(A+1)p(A),&M\ge d-1.
 \end{cases}}
 \tag{12}
\]

In the first case, use the original \(M+1\) summands in (3): after shifting by their common minimum \(v_{M,d}=e_M\), every scalar exponent is nonnegative, and (11) applies. In the second case, the \(r\)-th quotient in (9) has coefficient norm at most \(2^r\). Thus \(\|P_{M,d}\|_1\le\sum_{r=0}^{d-1}2^r=2^d-1\), after which (11) gives (12).

In particular, if \(M\le C_1N\) and \(A\le C_2N^2\), then uniformly in every \(d\ge1\), including \(d=O(N^2)\),

\[
 \log\left(1+
 \big\|x^{-v_{M,d}}S_M(x^{1-d};x)\big\|_{\le A}\right)
 =O_{C_1,C_2}(N+\log(N+1))=o(N^2).
 \tag{13}
\]

Here the second case of (12) automatically has \(d\le M+1=O(N)\). For completeness, evaluating the partition generating product at \(x=e^{-\beta}\) gives

\[
 p(A)\le\exp\left(\beta A+
 \sum_{m\ge1}\frac1{m(e^{\beta m}-1)}\right)
 \le\exp(\beta A+2/\beta).
\]

Taking \(\beta=(A+1)^{-1/2}\) proves \(\log p(A)\le3\sqrt{A+1}\) and completes (13). This is a coefficient bound in the actual scalar power-series chamber, not only a pointwise estimate at real \(x\).

## Use and limitation

Equation (6) can be inserted into (2) at each finite transverse prefix. It gives the exact correction to a wrapping cutoff from every excluded length. Alternatively, sum each excluded length completely using (5) before introducing any cutoff. The remaining lengths satisfy \(\ell\le N\); their \(k\)-th Euler kernel starts at scalar degree

\[
 k(N-\ell)+\frac{k(k+1)}2\ge\frac{k(k+1)}2.
 \tag{14}
\]

This supports the projected finite wrapping representation recorded in [the assembly note](giant-graviton-assembly.md). Its projection depends on the original rank and therefore cannot be identified with the original unmodified smaller-rank brane index.

The charge shift in (13) is essential. When \(d=O(N^2)\) and \(M=O(N)\) with \(M<d-1\), (7) gives \(v_{M,d}=-Md+O(M^2)=O(-N^3)\). Multiplication by a source coefficient then samples scalar source degrees far outside the original \(O(N^2)\) window. Thus the subquadratic normalized kernel bound does not by itself prove that an unprojected wrapping tail is negligible in a local coefficient window. It makes the required resummation exact and explicit; the macroscopic signed source trace still requires a separate asymptotic analysis.
