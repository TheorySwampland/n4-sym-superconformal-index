# Cubic Hall–Littlewood rank structure

Date: 2026-10-28. Status: exact algebraic identities and a rank-selection transfer lemma; no stand-alone resolution of the coefficient entropy problem. The derivations have not received independent review.

At a primitive cubic scalar root, the complete scalar-normalized index has an exact rank reduction from \(N\) to \(N\bmod 3\). Its Taylor coefficient of order \(k\), however, can involve Hall–Littlewood length \(3k+N\bmod3\). The radial problem therefore retains macroscopic rank through Taylor orders proportional to \(N\). Small root eigenvalues alone do not bound that full trace.

A separate exact Newton-inversion argument is useful for the full radial problem: a bound on every complete gauge rank \(j\le N\), evaluated at the common regulator \(x_N\), transfers to any selection of Newton-rank layers at a logarithmic cost \(O(N\log N)\). In particular, the complete-index bound derived in [cubic-trace.md](cubic-trace.md) retains its quadratic-scale conclusion after macroscopic rank selection.

## Source and convention

The unit [entry](../ENTRY.md), [input authority](../input/README.md), and [specified problem](../input/81-n4-sym-index-dressed-entropy.md) were read in full. The source decomposition and trace convention are those of [extensive-trace.md](extensive-trace.md):

\[
 q=xuv/p,\qquad f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\]
\[
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
 \qquad G=\sum_{m\ge1}\frac{g_m}{m}.
 \tag{1}
\]

The insertion marker \(w\) occurs once per source insertion, without an Adams substitution. For \(N\ge1\), put

\[
 P_N(x;w)=D_N(x)I_N(x;w),\qquad
 D_N(x)=\prod_{j=2}^{N}(1-x^j).
 \tag{2}
\]

The algebraic rank-zero normalization is \(P_0=e^{-wG}\); it is not the convention that would result from interpreting the empty product in (2) at \(N=0\). Rank one obeys \(P_1=1\), since its adjoint character is zero.

The background finite-rank Hall–Littlewood identity is stated in [Huang, Section 2.3](https://arxiv.org/html/2610.18452v1#S2.SS3). In the present notation it reads

\[
 P_N=e^{-wG}\operatorname{Tr}_{\Lambda}(C_N(x)T_w),
 \qquad T_wp_\nu=w^{\ell(\nu)}h_\nu p_\nu,
 \tag{3}
\]
\[
 C_N(x)P_\lambda(X;x)=d_{N,\ell(\lambda)}(x)P_\lambda(X;x),
\]
\[
 d_{N,\ell}(x)=
 \begin{cases}
 \displaystyle\prod_{j=N-\ell+1}^{N}(1-x^j),&0\le\ell\le N,\\
 0,&\ell>N.
 \end{cases}
 \tag{4}
\]

The empty product at \(\ell=0\) is one. The trace is first interpreted on each finite symmetric-function degree block. Hall–Littlewood \(P_\lambda\) is a unitriangular polynomial basis over \(\mathbb Z[x]\) relative to the monomial basis. Its inverse transition matrix is therefore also polynomial on every finite degree block. This elementary basis fact avoids the poles that appear if normalized Hall–Littlewood vectors are used at a root of unity. Standard Hall–Littlewood basis and root-specialization background appears in [Désarménien–Leclerc–Thibon](https://www.mat.univie.ac.at/~slc/s/s32leclerc.pdf).

Let \(\Pi_\ell(x)\) denote the polynomial projector onto Hall–Littlewood length \(\ell\), and define

\[
 B_\ell(x;w)=e^{-wG}\operatorname{Tr}_{\Lambda}
                  (\Pi_\ell(x)T_w).
 \tag{5}
\]

Then (3) is the complete finite Newton sum

\[
 P_N=\sum_{\ell=0}^{N}d_{N,\ell}B_\ell.
 \tag{6}
\]

Each \(B_\ell\) is independent of \(N\). All physical transverse compositions, all source orders, and the singlet exponential remain present. Under common transverse scaling \((u,v,p,q)\mapsto a(u,v,p,q)\), a coefficient of degree \(H\) receives only symmetric-function degrees at most \(H\), so all claims below are finite algebraic identities at each transverse degree.

## Rank collapse

Let \(\zeta=e^{2\pi i/3}\) and write \(N=3M+s\), with \(s\in\{0,1,2\}\). For \(\ell\le s\), the residues modulo three of the indices in (4) coincide with those for \(d_{s,\ell}\). For \(\ell>s\), the interval includes a positive multiple of three, so \(d_{N,\ell}(\zeta)=0\). Consequently

\[
 \boxed{C_{3M+s}(\zeta)=C_s(\zeta)}
 \tag{7}
\]

on every symmetric-function degree block. Taking the full formal source trace gives

\[
 \boxed{P_{3M+s}(\zeta,u,v,p;w)=P_s(\zeta,u,v,p;w).}
 \tag{8}
\]

In particular,

\[
 P_{3M}(\zeta;w)=e^{-wG(\zeta)},\qquad
 P_{3M+1}(\zeta;w)=1,\qquad
 P_{3M+2}(\zeta;w)=P_2(\zeta;w).
 \tag{9}
\]

This includes the complete physical source. It is not an assertion that the unnormalized index at \(x=\zeta\) is a finite-rank index: the original \(D_N^{-1}\) has a pole there. The statement is about the scalar-normalized numerator, or equivalently the corresponding highest scalar-pole coefficient when it is nonzero.

Equation (8) is initially formal in the transverse variables. It also holds wherever the scalar-normalized transverse series converge at \(x=\zeta\). The polynomial-degree continuation argument in [nonreal-trace.md](nonreal-trace.md#exterior-analytic-disk) supplies such continuation on strict transverse domains; its construction uses only strict transverse radii for this purpose, not the antipodal trace estimate used later in that note.

The collapse follows directly from the finite-rank eigenvalue product. No parafermionic positivity or positive Hall–Littlewood inner product at complex parameter is assumed.

## Taylor depth

Every factor \(1-x^j\) with \(3\mid j\) has a simple zero at \(x=\zeta\); every other factor is nonzero. Thus the exact zero order is

\[
 v_{N,\ell}:=\operatorname{ord}_{x=\zeta}d_{N,\ell}
 =\left\lfloor\frac N3\right\rfloor
  -\left\lfloor\frac{N-\ell}{3}\right\rfloor
 =\max\left\{0,\left\lceil\frac{\ell-s}{3}\right\rceil\right\}.
 \tag{10}
\]

Since the complete \(B_\ell\) has no scalar pole coefficientwise, differentiating (6) gives the exact restriction

\[
 \boxed{
 [ (x-\zeta)^k ]P_{3M+s}
 =[(x-\zeta)^k]
   \sum_{\ell=0}^{\min(N,s+3k)}d_{N,\ell}B_\ell.}
 \tag{11}
\]

Thus a fixed root Taylor jet sees only bounded Hall–Littlewood length, while length \(\ell\ge\eta N\) first becomes visible at order at least \(\eta N/3+O(1)\). This is an exact rank-depth statement, not a saddle estimate.

There is also a useful polynomial dependence on the large rank. Fix \(s,k\), and take \(M\ge k\). In (11), only \(\ell\le s+3k\) can contribute. Each derivative of \(x^{N-j}\) at \(\zeta\) is a polynomial in \(N-j\), multiplied by a root phase depending only on its residue modulo three. A derivative of total order \(a\le k\) has polynomial degree at most \(a\) in \(M\). Therefore, coefficientwise in the full transverse source,

\[
 \boxed{\partial_x^kP_{3M+s}(\zeta)
 \text{ is a polynomial in }M\text{ of degree at most }k.}
 \tag{12}
\]

The coefficient functions in this polynomial are built from \(B_\ell^{(b)}(\zeta)\) with \(\ell\le s+3k\), \(b\le k\), and do not depend on \(M\).

For example, at the endpoint length \(\ell=s+3k\), \(k\le M\), the leading coefficient of the vanishing eigenvalue is explicit:

\[
 [(x-\zeta)^k]d_{3M+s,s+3k}(x)
 =(-\zeta^{-1})^k9^k(M)_{\underline{k}}
                       (\zeta;\zeta)_s,
 \tag{13}
\]

where \((M)_{\underline{k}}=M(M-1)\cdots(M-k+1)\). Indeed, the \(k\) zero factors contribute \((-\zeta^{-1})^k3^k(M)_{\underline{k}}\); the remaining factors contribute \(3^k(\zeta;\zeta)_s\).

At \(x_N=\zeta e^{-\tau/N^2}\), the displacement is \(-\zeta\tau/N^2+O(N^{-4})\). Equations (11)–(12) make every fixed Taylor order coefficientwise small on that scale. They do not control the Taylor tail when \(k\) grows with \(N\), or justify exchanging that tail with the source degrees relevant to quadratic charges. The coefficients in (12) are not bounded uniformly in \(k\) by this argument.

## Radial eigenvalue

At \(x=r\zeta\), \(0<r<1\),

\[
 |1-x^j|=
 \begin{cases}
 1-r^j,&3\mid j,\\
 \sqrt{1+r^j+r^{2j}}\le\sqrt3,&3\nmid j.
 \end{cases}
 \tag{14}
\]

Partition a consecutive interval of length \(\ell\) into \(\lfloor\ell/3\rfloor\) complete triples and at most two leftover indices. Each complete triple includes one multiple of three and is bounded by \(3(1-r^N)\); the leftover product is at most three. Thus

\[
 |d_{N,\ell}(r\zeta)|
 \le3[3(1-r^N)]^{\lfloor\ell/3\rfloor}.
 \tag{15}
\]

For the physical radial regulator this becomes

\[
 \boxed{
 |d_{N,\ell}(\zeta e^{-\tau/N^2})|
 \le3\left(\frac{3\tau}{N}\right)^{\lfloor\ell/3\rfloor}.}
 \tag{16}
\]

Macroscopic length has an \(N\log N\) suppression in this eigenvalue. That is not a quadratic-scale bound on the full source trace. A bound using (16) would still need control of \(\operatorname{Tr}(\Pi_\ell T_w)\), uniformly in source degree and rank. The common positive-metric obstruction in [nonreal-trace.md](nonreal-trace.md#obstruction-to-a-common-positive-metric) explains why the real-scalar contraction cannot be inserted at this step. Small eigenvalues of a nonnormal operator do not themselves control its product with the noncommuting substitution \(T_w\).

## Rank selection

The following transfer bypasses a direct norm estimate for the complex Hall–Littlewood projector. It applies to every scalar phase, with the same radial modulus \(r_N=e^{-\tau/N^2}\).

Suppose that, at the common scalar point \(x_N\) with \(|x_N|=r_N\), a complete-rank bound is known:

\[
 \sup_{0\le j\le N}|P_j(x_N;w)|\le M_N(w).
 \tag{17}
\]

All ranks here use the same regulator \(x_N\), rather than a different radius depending on \(j\). Define an arbitrary subset \(\Lambda_N\subset\{0,\ldots,N\}\) and

\[
 P_{N,\Lambda}=
   \sum_{\ell\in\Lambda_N}d_{N,\ell}B_\ell.
 \tag{18}
\]

The exact finite Newton inversion, imported with its recorded evidence status in [nonreal-trace.md](nonreal-trace.md#exterior-analytic-disk), is

\[
 B_\ell=
 \sum_{j=0}^{\ell}
 \frac{(-1)^{\ell-j}x^{(\ell-j)(\ell-j-1)/2}P_j}
      {(x;x)_j(x;x)_{\ell-j}}.
 \tag{19}
\]

For \(k\le N\),

\[
 |1-x_N^k|\ge1-r_N^k
 \ge\frac{\tau k}{N^2}e^{-\tau k/N^2}.
 \tag{20}
\]

Consequently

\[
 \frac1{|(x_N;x_N)_j(x_N;x_N)_{\ell-j}|}
 \le
 \frac{(N^2/\tau)^\ell}{j!(\ell-j)!}
 \exp\!\left[
 \frac{\tau\{j(j+1)+(\ell-j)(\ell-j+1)\}}{2N^2}
 \right].
 \tag{21}
\]

The exponential is at most \(e^\tau\) for \(N\ge1\). Also \(|d_{N,\ell}|\le2^\ell\), and the power of \(x_N\) in (19) has modulus at most one. For sufficiently large \(N\), (17)–(21) give the convenient coarse estimate

\[
 \boxed{
 |P_{N,\Lambda}(x_N;w)|
 \le (N+1)^2\,2^N(N^2/\tau)^N e^\tau M_N(w).}
 \tag{22}
\]

Every factor introduced by inversion and rank selection has logarithm \(O_\tau(N\log N)\). The scalar denominator likewise obeys

\[
 |D_N(x_N)|^{-1}
 \le\prod_{j=2}^{N}(1-r_N^j)^{-1}
 =\exp\{O_\tau(N\log N)\}.
 \tag{23}
\]

Thus, if (17) is uniform on a transverse domain and a marker disk \(|w|\le w_0\), with \(w_0>1\), and \(\log\sup M_N=o(N^2)\), then

\[
 \sup_{\Lambda_N,\ |w|\le w_0}
  \frac1{N^2}\log(1+|I_{N,\Lambda}(x_N;w)|)\longrightarrow0.
 \tag{24}
\]

Cauchy's formula in the marker also preserves extensive-source suppression:

\[
 \limsup_{N\to\infty}\frac1{N^2}
 \log\sup_{\Lambda_N}
 |I_{N,\Lambda}^{\ge\lceil\varepsilon N^2\rceil}(x_N;1)|
 \le-\varepsilon\log w_0.
 \tag{25}
\]

The proof is to multiply the bound on \(|w|=w_0\) by \(w_0^{-\lceil\varepsilon N^2\rceil}/(1-w_0^{-1})\). No positivity of a selected layer is needed. The selection can depend on \(N\), include an arbitrary macroscopic rank interval, or omit all small ranks.

## Limitation

The exact cubic collapse and its Taylor hierarchy determine which rank layers occur at every fixed root order. They do not replace the full radial trace by a bounded-rank trace at quadratic charge. Equations (16) and (12) leave the growing-degree, growing-derivative tail uncontrolled.

The transfer lemma is stronger for the radial problem: combined with a bound on all complete ranks, it controls the actual assembled trace after any macroscopic rank selection. The complete-index comparison in [cubic-trace.md](cubic-trace.md) supplies such a bound on its stated transverse domain. The companion note also extends its complete-index estimate to a fixed scalar arc chosen after the retained source fraction. The algebraic argument here does not supply the missing uniform resummation of the root Taylor hierarchy. Neither this hierarchy nor the rank-selection transfer provides a coefficient lower bound, an entropy-preserving four-charge deletion of the cubic arc, or a counterexample to the proposed dressed entropy.

No numerical search, finite-rank sampling, independent review, or repository commit was performed for this note.
