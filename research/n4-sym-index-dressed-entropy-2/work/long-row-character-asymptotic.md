# Long-row character and cubic stabilization

Date: 2026-10-28. Seventh analytic batch. Status: exact signed long-row generating function, sharp eventual-quasipolynomial onset, and a subquadratic endpoint-defect estimate, awaiting independent review. No new positive lower bound at a fixed intensive charge is obtained. No numerical study was used.

The [entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. The complete [flavor extraction](flavor-character.md), [signed derivative completion](signed-bmn-character.md), and [scalar numerator theorem](../../n4-sym-index-dressed-entropy/work/scalar-degree.md) are retained with their recorded scope. This note applies the Markdown style skill.

## Result

Fix integers $N\ge2$, $k\ge0$, and $v\ge-k$, and put

\[
H=2k+v,\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
\sigma_N=\deg D_N=\frac{N(N+1)}2-1.
\tag{1}
\]

Consider the actual signed physical flavor multiplicities along the long row,

\[
\mathcal M_{N;k,v}(x)
=\sum_{L\ge0}m_N((k+L,k,k),v)x^L.
\tag{2}
\]

Every derivative sector and the full $SU(N)$ subtraction remain in (2). The series has an integral polynomial numerator

\[
\mathcal M_{N;k,v}(x)=\frac{Q_{N;k,v}(x)}{D_N(x)}.
\tag{3}
\]

Whenever $NH>\sigma_N-3$,

\[
\boxed{\deg Q_{N;k,v}=NH,
\qquad [x^{NH}]Q_{N;k,v}=1.}
\tag{4}
\]

In particular, suppose $NH\ge\sigma_N$ and set

\[
L_0=NH-\sigma_N.
\tag{5}
\]

There is a unique eventual quasipolynomial $q_{N;k,v}(L)$ for the sequence in (2). Its period divides $\operatorname{lcm}(2,\ldots,N)$ and its degree is at most $N-2$. Its onset is exactly

\[
\boxed{
m_N((k+L,k,k),v)=q_{N;k,v}(L)
\quad\text{for every }L\ge L_0+1,
}
\tag{6}
\]

and the equality fails at the immediately preceding coefficient by the explicit amount

\[
\boxed{
m_N((k+L_0,k,k),v)-q_{N;k,v}(L_0)
=(-1)^{N-1}.}
\tag{7}
\]

For sequences $k_N/N^2\to\kappa>0$ and $v_N/N^2\to\nu\ge-\kappa$,

\[
\frac{L_0}{N^3}\longrightarrow2\kappa+\nu>0.
\tag{8}
\]

Thus the exact eventual quasipolynomial cannot begin at row excess $O(N^2)$ in this regime. This does **not** rule out an approximate entropy plateau at quadratic charge or accidental agreement on an initial segment. In particular, the unit-size discrepancy (7) has zero quadratic rate and occurs at a first electric charge of order $N^3$, outside the specified fixed-intensive-charge limit.

## Full scalar numerator

For transverse physical charge $(b,c,v)$, define

\[
F_{N;b,c,v}(x)
=\sum_{a\ge0}c_N(a,b,c,v)x^a
=\frac{P_{N;b,c,v}(x)}{D_N(x)}.
\tag{9}
\]

Unsupported coefficients are zero. In particular, $P=0$ if $b<0$, $c<0$, $b+v<0$, or $c+v<0$.

Here is the representation-theoretic origin of the exact polynomiality and leading degree needed below. Work directly with the traceless adjoint $\mathfrak g=\mathfrak{sl}_N$ and split the complete physical letter as

\[
f=x+(1-x)\widetilde g,
\qquad
\widetilde g=
\frac{u+w-uw-p-q+pq}{(1-p)(1-q)},
\qquad q=xuw/p.
\tag{10}
\]

The separate symbol $w$ in (10) denotes the third electric fugacity; $v$ continues to denote the integer spin difference. Scalar harmonic separation gives

\[
S(\mathfrak g^*)\cong\mathcal H_N\otimes
\mathbb C[\operatorname{Tr}X^2,\ldots,\operatorname{Tr}X^N].
\]

The invariant factor is precisely $D_N^{-1}$. Expanding the complete residual Fock character at fixed $(b,c,v)$ produces finitely many virtual adjoint tensor constructions, each with a polynomial intrinsic scalar weight. Their harmonic multiplicities are polynomials, proving (9). This uses the traceless adjoint throughout and does not pass through an uncorrected $U(N)$ integral.

Temporarily retain $p,q$ independently. A residual letter can be written as

\[
x^\delta u^e w^f p^r q^s,
\qquad \delta\in\{0,1\},\quad e,f,r,s\ge0,
\quad e+f+r+s\ge1.
\]

For a residual Fock monomial with $m$ letters at transverse charge $(b,c,v)$,

\[
m\le b+c+v,\qquad
S:=\sum s\le\min(b,c),\qquad
\deg_x^{\rm intrinsic}\le m+S.
\]

Every color representation occurs in $\mathfrak g^{\otimes m}$, so its harmonic multiplicity degree is at most $(N-1)m$. This yields the full-source bound

\[
\deg P_{N;b,c,v}\le N(b+c+v)+\min(b,c).
\tag{11}
\]

At balanced charge $(k,k,v)$, with $v\ge-k$, the unique maximal-degree occupation consists of $k+v$ bosonic $xp$ letters and $k$ bosonic $xq$ letters. Its color representation is

\[
\operatorname{Sym}^{k+v}\mathfrak g\otimes
\operatorname{Sym}^{k}\mathfrak g.
\]

It contains the Cartan component $V_{H\theta}$ once, where $\theta$ is the highest root. Every other highest weight is strictly lower. The harmonic multiplicity of $V_{H\theta}$ is monic of degree $H(N-1)$, while the intrinsic scalar degree of this occupation is $H+k$. Therefore

\[
\boxed{
\deg P_{N;k,k,v}=NH+k,
\qquad [x^{NH+k}]P_{N;k,k,v}=1.
}
\tag{12}
\]

The harmonic assertion follows directly from the alternating root-partition formula in [Hesselink, *Characters of the Nullcone*, theorem](https://pure.rug.nl/ws/portalfiles/portal/3431452/1980MathAnnHesselink.pdf#page=2): the identity Weyl term has one maximal-length decomposition into simple roots, and every other Weyl term has smaller height. The full degree argument and source conventions are also recorded in [scalar-degree.md](../../n4-sym-index-dressed-entropy/work/scalar-degree.md). No derivative letter is omitted from the upper bound or from the proof that the maximal occupation is unique.

## Six-term long-row numerator

Let $\widetilde m_N(A;k,v)$ denote the six-term Weyl expression at the possibly nondominant triple $(A,k,k)$. Exact flavor extraction gives

\[
\begin{aligned}
\widetilde m_N(A;k,v)={}&c_N(A,k,k,v)
-c_N(A,k+1,k-1,v)\\
&-c_N(A+1,k-1,k,v)
+c_N(A+1,k+1,k-2,v)\\
&+c_N(A+2,k-1,k-1,v)
-c_N(A+2,k,k-2,v).
\end{aligned}
\tag{13}
\]

It equals the actual $m_N((A,k,k),v)$ when $A\ge k$. Summing over all integers $A$ gives a Laurent series with possible negative powers only $x^{-2}$ and $x^{-1}$:

\[
\sum_{A\in\mathbb Z}\widetilde m_N(A;k,v)x^A
=\frac{\widetilde P_{N;k,v}(x)}{D_N(x)},
\tag{14}
\]

where

\[
\begin{aligned}
\widetilde P_{N;k,v}={}&P_{N;k,k,v}-P_{N;k+1,k-1,v}\\
&-x^{-1}P_{N;k-1,k,v}
+x^{-1}P_{N;k+1,k-2,v}\\
&+x^{-2}P_{N;k-1,k-1,v}
-x^{-2}P_{N;k,k-2,v}.
\end{aligned}
\tag{15}
\]

Put $M=NH+k$. The six summands in (15) have respective degree bounds

\[
M,\quad M-1,\quad M-N-2,\quad M-N-3,
\quad M-2N-3,\quad M-2N-4.
\tag{16}
\]

Zero terms are harmless in this list. Equation (12) consequently gives

\[
\deg\widetilde P_{N;k,v}=M,
\qquad [x^M]\widetilde P_{N;k,v}=1.
\tag{17}
\]

The leading scalar degree cannot cancel in the full flavor Weyl sum: it occurs only in its balanced first term.

## Dominant-row correction

For $k\ge1$, Weyl alternation determines every nondominant term in (14). At $A=k-1$ and $A=k-2$, two entries of $(A,k,k)+(2,1,0)$ coincide, so

\[
\widetilde m_N(k-1;k,v)=\widetilde m_N(k-2;k,v)=0.
\]

For $-2\le A\le k-3$, sorting the same shifted triple uses an even three-cycle and gives

\[
\widetilde m_N(A;k,v)
=m_N((k-1,k-1,A+2),v).
\tag{18}
\]

For $A<-2$ every coefficient in (13) is unsupported. Define the finite polynomial

\[
T_{N;k,v}(x)
=\sum_{C=0}^{k-1}m_N((k-1,k-1,C),v)x^C
\quad(k\ge1),
\tag{19}
\]

and set $T_{N;0,v}=0$. Then the exact dominant-row correction is

\[
\boxed{
Q_{N;k,v}(x)
=x^{-k}\widetilde P_{N;k,v}(x)
-x^{-k-2}D_N(x)T_{N;k,v}(x).
}
\tag{20}
\]

Although written as a Laurent expression, it is an integral polynomial: its negative powers cancel because its quotient by $D_N$ is exactly the nonnegative-power series (2).

The first term in (20) has degree $NH$ and leading coefficient one. The second has degree at most $\sigma_N-3$. This proves (4). It also makes explicit why the dominance correction costs only a quadratic scalar degree, whereas the surviving balanced source term reaches cubic degree.

The elementary vacuum case is consistent: for $k=v=0$, $\mathcal M_{N;0,0}=D_N^{-1}$ and $Q_{N;0,0}=1$. The high-degree hypotheses in (4)–(7) are not imposed on that vacuum case.

## Sharp eventual tail

Assume $NH\ge\sigma_N$ and divide the polynomials in (3):

\[
\frac{Q_{N;k,v}(x)}{D_N(x)}
=A_{N;k,v}(x)+\frac{R_{N;k,v}(x)}{D_N(x)},
\qquad \deg R_{N;k,v}<\sigma_N.
\tag{21}
\]

Since the leading coefficient of $D_N$ is $(-1)^{N-1}$, (4) gives

\[
\boxed{
\deg A_{N;k,v}=L_0,
\qquad [x^{L_0}]A_{N;k,v}=(-1)^{N-1}.}
\tag{22}
\]

All poles of the proper fraction in (21) are roots of unity whose orders divide $\operatorname{lcm}(2,\ldots,N)$, and every pole has order at most $N-1$. Partial fractions show that its coefficients are finite sums of $\omega^L$ times polynomials in $L$ of degree at most $N-2$. They define the quasipolynomial $q_{N;k,v}(L)$ for every $L\ge0$.

Equation (21) now proves (6) and (7). It also proves the claimed sharpness of the onset. Two quasipolynomials that agree for all sufficiently large integers agree everywhere on nonnegative integers: take a common period, then compare their polynomials on each residue class. Thus no different eventual quasipolynomial can absorb the nonzero final correction in (22).

Cancellation between the numerator and denominator cannot change this conclusion. Common factors remove the same degree from both, so the order at infinity $NH-\sigma_N$ and the leading coefficient of the polynomial part are unchanged. In particular, the statement does not rely on $D_N$ being a minimal denominator.

## Endpoint-defect estimate

There is a quantitative reason not to mistake the exact onset obstruction for a positive-entropy obstruction. Suppose $k=O(N^2)$, $v=O(N^2)$, and $H\ge cN^2$ for a fixed $c>0$. For every $W_N=o(N^3)$,

\[
\boxed{
\log\left(1+
\sum_{\substack{L\ge0\\L\ge L_0-W_N}}
|[x^L]A_{N;k,v}(x)|\right)=o(N^2).
}
\tag{23}
\]

Here $A_{N;k,v}$ is the actual signed defect between the long-row multiplicity and its eventual quasipolynomial. A uniform bound behind (23) is

\[
O\!\left(N\log(N+1)+\log(H+1)+\sqrt{N(W_N+1)}\right),
\tag{24}
\]

for sufficiently large $N$ along the specified sequences.

To justify the extension of the scalar endpoint estimate to (15), use the same Fock-deficit functional as in [the scalar numerator proof](../../n4-sym-index-dressed-entropy/work/scalar-degree.md#fock-deficit):

\[
\mathcal L(b,c,v)=N(b+c+v)+\frac{b+c}{2}.
\]

For a residual letter and an adjoint weight $\mu$, its deficit from intrinsic scalar degree plus $\operatorname{ht}\mu$ is

\[
N(h-1)+1-\delta+\frac{e+f}{2}
+N-1-\operatorname{ht}\mu\ge0.
\tag{25}
\]

This inequality does not require $b=c$. Only the two highest-weight $xp,xq$ modes have zero deficit; their occupations at fixed transverse degree contribute at most $(H+1)^2$, up to the bounded charge shifts in (15). The other Fock modes and the reversed harmonic partition formula therefore give the same bound

\[
\exp\!\left[O\bigl(N\log(N+1)+\log(H+1)+\sqrt{NW}\bigr)\right]
\tag{26}
\]

for the absolute coefficient mass of each term of (15) within width $W\le N^3$ of the common degree $M$. The proof is the recorded scalar deficit calculation: before optimizing, its exponent is $O(\tau^{-2}+N/\tau+\tau W)$ for $\tau N\ge1$; choose $\tau=1$ for $W\le N$ and $\tau=\sqrt{N/W}$ otherwise. The finite six-term sum changes no exponential scale.

The dominant-row correction in (20) has degree at most $\sigma_N-3$, so it is absent from the top $W_N=o(N^3)$ coefficients of $Q$ for sufficiently large $N$. Write $B=NH$ and $\widehat Q(z)=z^BQ(z^{-1})$. Since

\[
D_N(x)=(-1)^{N-1}x^{\sigma_N}D_N(x^{-1}),
\]

the polynomial part in (21) obeys

\[
[x^{L_0-d}]A_{N;k,v}(x)
=(-1)^{N-1}[z^d]\frac{\widehat Q(z)}{D_N(z)}
\qquad(0\le d\le L_0).
\tag{27}
\]

The reciprocal $D_N^{-1}$ has coefficient-prefix logarithm $O(\sqrt{W+1})$, by the ordinary partition bound. Convolving this with (26) proves (23)–(24). No individual signed coefficient was replaced by a lower dimension estimate.

Thus the exact final discrepancy (7), and indeed this entire top subcubic-width defect strip, is non-entropic at speed $N^2$. The strip remains at first electric charge of order $N^3$. It does not bound the defect in the target range $L=\Theta(N^2)$.

## Remaining quadratic-charge problem

For the requested scaling $A_N-k_N=\Theta(N^2)$ and $k_N=\Theta(N^2)$, the exact source still lies well before its cubic stabilization threshold. Equations (13)–(20) retain its full physical Euler signs and all derivative sectors, but they do not estimate the low-degree portion of $Q$ or the signed polynomial part there.

The long first row therefore supplies an exact finite-difference and rational representation, not a new noncancellation theorem. Classical eventual row stability or a fixed-rank quasipolynomial asymptotic cannot be substituted at this scaling. Approximate stability at the $N^2$ entropy scale remains possible and would require a quantitative estimate for the completed low-degree signed numerator; the present sharp endpoint theorem neither proves nor refutes it.

No actual positive lower family at a new unequal or dressed intensive density was found. The established ordinary-core and high-density scalar-dressed regions are not enlarged by these results. No report file was edited and no commit was made.
