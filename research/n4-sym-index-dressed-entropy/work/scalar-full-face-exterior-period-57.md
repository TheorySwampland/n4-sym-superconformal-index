# Full exterior period on the two-scalar face

Date: 2026-10-27. Batch 57. The complete residual source of the exterior singleton core can be summed exactly on the original two-scalar face. Its effective letter is a specialization of the deformed Schur index, so a convergent finite-rank Macdonald sum evaluates the full heat evolution. At the actual fifth-root regulator, the scalar-normalized period has a uniform bounded limit depending only on the core rank modulo five, with error \(O(n/N^2)\).

This closes the denominator distinction left in [the conditioning calculation](scalar-fifth-root-conditioning-obstruction-56.md): on its explicit physical face, the isolated exterior singleton itself has exponentially large total-variation-to-value ratio. The new formula also gives actual zeros of that full-source exterior denominator inside a fixed strict transverse disk for core ranks congruent to two modulo five. These are statements about the full physical face source, not its first derivative or its scalar-only projection.

The [full paired-current analysis](scalar-full-face-paired-current-57.md) independently evaluates the rank-two numerator, including its scalar cross factor, and proves that it does not share these denominator zeros. This excludes a uniform relative comparison over the whole face and string-length family. The extensive-core comparison and original four-charge capture remain open.

## Exact full-source embedding

Take the original semigroup face \(a_3=a_4=0\). Its complete letter and regular source are
\[
f=x+u-xu,
\qquad g=(1-x)u.
\tag{1}
\]
The fermionic term remains present. This is coefficient restriction in the original four-charge family; no division by a vanishing fugacity is performed.

For core rank \(n\), use the exterior functional and scalar inversion recalled in [batch 56](scalar-fifth-root-conditioning-obstruction-56.md):
\[
\mathscr P_n^{\rm out}[F]
=y^{E_n}\mathscr L_{n,y}[\mathcal A_gF],
\qquad y=x^{-1},\quad E_n=n(n-1)/2,
\qquad \mathscr L_{n,y}[1]=1.
\tag{2}
\]
Introduce the auxiliary Macdonald nome
\[
a=xu,\qquad u=ya.
\tag{3}
\]
It is a monomial in the original variables, not the original derivative fugacity \(q\) or a new physical charge. Assume \(|y|<1\) and \(|a|<1\).

The complete effective Adams letter in (2) is
\[
b_j=y^j+u^j-a^j
=\frac{y^j+a^{2j}-y^ja^{2j}-a^j}{1-a^j}.
\tag{4}
\]
Thus the actual exterior core is the deformed Schur integral with parameters \((t,U;q)=(y,a^2;a)\). Equation (4) includes every mode of the residual physical source. It does not identify the exterior core with the original physical index at \(y\).

Applying [Hatsuda's finite-rank Macdonald evaluation, equation (24)](https://arxiv.org/html/2503.03952v1#S2.SS2), and then retaining the SU scalar factor, gives
\[
\boxed{
\begin{aligned}
Z_n(y,a)
&:=y^{-E_n}\mathscr P_n^{\rm out}[1]\\
&=\frac{(1-ya)(a^2;a)_\infty}{(ay^n;a)_\infty}
\sum_{l(\lambda)\le n}
a^{2|\lambda|}
\prod_{i=1}^{l(\lambda)}
\frac{(y^{n-i+1};a)_{\lambda_i}}
{(ay^{n-i};a)_{\lambda_i}}.
\end{aligned}
}
\tag{5}
\]
Here \((z;a)_k=\prod_{j=0}^{k-1}(1-za^j)\). The corresponding U(n) integral has prefactor \((a;a)_\infty/\{(y;y)_n(ay^n;a)_\infty\}\). Its abelian index is \((1-a)/\{(1-y)(1-ya)\}\), and \(D_n(y)=(y;y)_n/(1-y)\). These factors produce precisely the prefactor in (5), followed by the exterior monomial \(y^{E_n}\) in (2).

Formula (5) is an all-orders evaluation of the heat evolution in [the scalar-projected response](scalar-projected-paired-response-56.md). Its partition sum converges absolutely on compact subsets of \(|a|<1\), \(|y|<1\). In particular it evaluates the isolated exterior denominator that was not given by the two-scalar formula for the completed physical numerator.

## Uniform fifth-root limit

Keep the regulator rank \(N\) distinct from the core rank \(n\):
\[
\zeta=e^{2\pi i/5},\qquad \omega=\zeta^{-1},\qquad
x_N=\zeta e^\delta,\quad y_N=\omega e^{-\delta},\quad
\delta=\kappa/N^2,\qquad 1\le n\le N.
\tag{6}
\]
Let \(s\) be the remainder of \(n\) modulo five. For fixed \(0<r<1\), define
\[
F_s(u)=Z_s(\omega,\zeta u),\qquad 1\le s\le4,
\qquad
F_0(u)=\frac{1-u}{1-\zeta u}.
\tag{7}
\]
The values at \(\omega\) are the analytic boundary values of (5), not raw integrals on a gauge torus containing scalar poles. Each \(F_s\) is holomorphic on \(|u|<1\).

The full-source period obeys
\[
\boxed{
\sup_{|u|\le r}
\left|
x_N^{E_n}\mathscr P_n^{\rm out}[1](x_N,u)-F_s(u)
\right|
\le C_{r,\kappa}\frac n{N^2}.
}
\tag{8}
\]
Consequently \(\mathscr P_n^{\rm out}[1]\) is uniformly bounded throughout that strict face disk, for all \(1\le n\le N\) and sufficiently large \(N\).

Here is a proof that retains every partition size. First fix a compact nome disk \(|a|\le\rho<1\), large enough to contain \(a=x_Nu\) for \(|u|\le r\). Each active row of the summand in (5) satisfies
\[
\left|
\frac{(y^{n-i+1};a)_{\lambda_i}}
{(ay^{n-i};a)_{\lambda_i}}
\right|
\le K_\rho\,|1-y^{n-i+1}|,
\qquad
K_\rho=\prod_{j\ge1}\frac{1+\rho^j}{1-\rho^j}<\infty.
\tag{9}
\]
The initial numerator factor is kept separately; every remaining factor is bounded by a convergent geometric product. For a partition of length \(l\), the number of initial factors whose exponent is divisible by five is
\[
A_n(l)=\left\lfloor\frac n5\right\rfloor
-\left\lfloor\frac{n-l}5\right\rfloor.
\tag{10}
\]
Each such factor is at most \(\delta n\); all others are at most two. Since
\[
\sum_{l(\lambda)=l}\rho^{2|\lambda|}
=\frac{\rho^{2l}}{(\rho^2;\rho^2)_l},
\tag{11}
\]
the contribution of length \(l\) is bounded by
\[
C_\rho B_\rho^l(\delta n)^{A_n(l)},
\qquad B_\rho=2K_\rho\rho^2.
\tag{12}
\]
For \(l\le s\), no small factor is forced. For \(l>s\), there is one in every next block of five active rows. Summing those blocks gives
\[
\sum_{l>s}C_\rho B_\rho^l(\delta n)^{A_n(l)}
\le C'_{\rho,\kappa}\delta n,
\tag{13}
\]
because \(B_\rho^5\delta n\le B_\rho^5\kappa/N<1/2\) for sufficiently large \(N\). No cutoff in \(|\lambda|\) was used.

For the remaining lengths \(l\le s\le4\), each row ratio is uniformly analytic in its two initial arguments. Their displacement from \(\omega^{s-i+1}\) and \(a\omega^{s-i}\) is \(O(\delta n)\). Bounds on their derivatives follow from the same convergent products as (9). The prefactor in (5) likewise changes by \(O(\delta n)\). At the exact root, the row \(i=s+1\), when present, has initial factor \(1-\omega^{n-s}=0\), so only lengths \(l\le s\) survive. This is exactly the rank-\(s\) sum in (7), with the displayed \(F_0\) when \(s=0\). Finally \(a=x_Nu\) differs from \(\zeta u\) by \(O(\delta)\). Uniform holomorphy on a slightly larger nome disk absorbs that last displacement and proves (8).

## Actual exterior conditioning

The low-remainder limits include
\[
F_0(u)=\frac{1-u}{1-\zeta u},
\qquad F_1(u)=1.
\tag{14}
\]
Both are uniformly nonzero on every closed disk \(|u|\le r<1\). Since
\(|y_N^{E_n}|\ge e^{-\kappa/2}\), equation (8) makes the complete exterior period bounded away from zero for \(n\equiv0,1\pmod5\), uniformly on such a disk.

At the explicit source
\[
u_0=\frac35(1-\overline\zeta),
\qquad \gamma=\frac{1-\cos(2\pi/5)}{80},
\tag{15}
\]
the actual exterior singleton measure from [batch 56](scalar-fifth-root-conditioning-obstruction-56.md) has
\[
\int|d\nu_n^{\rm out}|
\ge\exp[\gamma n^2-O_{\kappa,u_0}(n\log N)].
\tag{16}
\]
Equation (8) now controls its own denominator, including the complete residual source. Therefore
\[
\boxed{
\frac{\int|d\nu_n^{\rm out}|}
{|\mathscr P_n^{\rm out}[1](x_N,u_0)|}
\ge\exp[\gamma n^2-O_{\kappa,u_0}(n\log N)].
}
\tag{17}
\]
The ratio is assigned value \(+\infty\) when its denominator vanishes. For \(n\equiv0,1\pmod5\), the preceding lower bound on the period shows that this exponential conditioning occurs with a uniformly nonzero denominator. If \(n=N-\ell\) and \(\ell=o(N)\), its quadratic rate remains at least \(\gamma\).

Thus all three measures are now distinguished and controlled on this face: the original interior physical kernel, the full exterior composition measure, and the isolated exterior singleton measure. The last statement uses the new all-orders formula (5), not the formula for the completed physical numerator. It still gives no lower bound for a particular signed paired current.

## Full-source denominator zero

The remainder-two function is explicit. Direct evaluation of the rank-two exterior integral, or specialization of (5), gives
\[
Z_2(y,a)
=\frac{(1-a)\{1+(1-y)a+(1-y-y^2)a^2\}}
{(1-a^2y^2)(1-ay^2)}.
\tag{18}
\]
For example, in the actual exterior chamber the rank-two relative gauge variable has only the inner poles \(z=y\), \(z=u\), and the residue at zero. Combining those residues and the SU Cartan factor yields (18); no contour continuation of the completed index is substituted.

At \(y=\omega\), the two nontrivial numerator zeros are the roots of
\[
Q(a)=A a^2+B a-1,
\qquad A=\omega^2+\omega-1,
\qquad B=\omega-1.
\tag{19}
\]
They are simple: its discriminant is
\[
B^2+4A=(\omega+1)(5\omega-3)\ne0.
\]
Both roots lie strictly inside \(|a|<9/10\). A short algebraic root count establishes this without relying on numerical root locations. Put
\[
\mathcal A=|A|^2=\frac{7+\sqrt5}{2},
\qquad
\mathcal B=|B|^2=\frac{5-\sqrt5}{2},
\qquad \rho=\frac9{10}.
\]
For \(p(z)=A\rho^2z^2+B\rho z-1\), let
\(p^\#(z)=z^2\overline{p(1/\overline z)}\). The constant term of \(\overline{A}\rho^2p+p^\#\) is zero, and its other zero has modulus less than one precisely when
\[
\mathcal A\rho^4-1>0,
\qquad
(\mathcal A\rho^4-1)^2
>\rho^2\mathcal B(\mathcal A\rho^4-2\rho^2+1).
\tag{20}
\]
The second difference is exactly
\[
\frac{-102340033+173031147\sqrt5}{200000000}>0,
\]
and the first inequality is immediate. The quadratic \(\overline{A}\rho^2p+p^\#\) therefore has both zeros inside the disk and none on its boundary. A boundary zero of \(p\) would also be its zero, so none exists. On that boundary, \(|p^\#|=|p|<|\overline{A}\rho^2p|\); Rouché's theorem then gives two zeros of \(p\) in the disk. This proves the claimed bound for (19).

Let those roots be \(a_1,a_2\), and set \(u_j=\omega a_j\). The denominator in (18) and its factor \(1-a\) are nonzero at them. Hence \(F_2\) has two simple zeros \(u_1,u_2\), both in \(|u|<9/10\).

Uniform holomorphic convergence in (8) now implies an actual regulated zero statement. For every sufficiently large \(N\) and \(n\le N\) with \(n\equiv2\pmod5\), each small fixed disk around \(u_j\) contains exactly one zero \(u_{n,N,j}\) of the full exterior period, and
\[
\boxed{
|u_{n,N,j}-u_j|
\le C_\kappa\frac n{N^2},
\qquad
\mathscr P_n^{\rm out}[1](x_N,u_{n,N,j})=0.
}
\tag{21}
\]
The estimate follows by applying Rouché on a circle whose radius is a fixed multiple of the error in (8), using the nonzero derivative of \(F_2\) at the chosen root. The factor \(y_N^{E_n}\) never vanishes. In particular this applies to extensive cores of the one-string family with \(5\mid\ell\) and \(N\equiv2\pmod5\).

## Paired-current requirement

Equations (5) and (8) control the complete physical heat evolution of the face denominator. They do not replace the inserted full defect by its scalar-only or regular-only part. On this face the exact cross interaction can be written, with \(X=x^\ell\), as
\[
\mathcal R_\ell(t)
=X^{-1}
\frac{(1-t)(1-Xyt)(1-Xyat)(1-a/t)}
{(1-Xt)(1-yt)(1-yat)(1-a/(Xt))}.
\tag{22}
\]
This is the full scalar factor times the full face source. The corresponding numerator is \(\mathscr P_n^{\rm out}[\operatorname{CT}_z\prod_i\mathcal R_\ell(z/w_i)]\), evaluated with the same complete residual source as (5).

The exponential conditioning in (17) prevents using a generic total-variation comparison for that numerator. The actual zeros (21) also require any uniform relative statement to address common zeros explicitly. The [paired-current note](scalar-full-face-paired-current-57.md) resolves that question for a rank-two core. For \(N\equiv2\pmod5\), \(n=2\), and \(\ell=N-2\), it evaluates both physical center-pole families and then the complete core residues. If \(a_{N,j}\) is the corresponding root of \(Q_{y_N}\) and \(u_{N,j}=y_Na_{N,j}\), the exact result is
\[
\mathscr P_2^{\rm out}[1](x_N,u_{N,j})=0,
\qquad
\mathscr P_2^{\rm out}[\mathcal V_{x_N^{N-2}}](x_N,u_{N,j})
=\frac{\gamma_j\kappa^2}{N^2}+O_\kappa(N^{-3}),
\qquad \gamma_j\ne0.
\tag{23}
\]
An explicit polynomial resultant in that note proves nonvanishing at both roots. The rational residue denominator stays nonzero in a fixed neighborhood of the limiting parameters, making the expansion uniform at the prescribed regulator. The exact partition prefactor \(C_{N,\ell}\) is also nonzero there.

Thus no finite factor can give a pointwise relative upper comparison of the full paired current with its zero-defect core throughout this strict physical face. This is an obstruction for the family allowing macroscopic strings and a fixed rank-two core. It does not resolve the extensive-core regime \(\ell=o(N)\), and it does not disprove a coefficient-norm comparison or a bound on the completed signed composition sum. The nonshared zeros in (23) come from the explicit full-current calculation, rather than from the denominator theorem (21) alone.

All statements here preserve the original scalar and transverse variables through \(y=x^{-1}\) and \(a=xu\). The isolated exterior period has Laurent scalar support, as described in the reciprocal-current analysis; boundedness at a fifth-root phase is not an original scalar-prefix estimate. Extending the comparison beyond this physical face and assembling the original four-phase coefficient norm remain separate requirements for capture.
