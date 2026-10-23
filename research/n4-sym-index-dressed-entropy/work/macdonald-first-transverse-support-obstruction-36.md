# First transverse support obstruction at rank four

Date: 2026-10-23. Batch 36. At \(N=4\), depth \(a=1\), the complete unfiltered \(U(4)\) highest antipodal aggregate has the exact coefficient

\[
\boxed{
[u^{15}z]\mathcal T_4^U(u,z;p)\big|_{p=1/2}
=-\frac{128}{9}\ne0,
\qquad
\mathcal T_4^U=\lim_{h\to0}h^2 I_4^U,
\quad h=1-p^2t^2.
}
\tag{1}
\]

The complete one-flavor aggregate at this rank has scalar support \([4,12]\). Therefore (1) disproves the proposed upper support endpoint \(12+2D\) at transverse degree \(D=1\). It does **not** disprove the wider paired-alphabet bound \(aN^2+2D=18\). No upper tail cutoff, maximal degree, or all-rank support law is asserted here.

The calculation uses the original physical source and the complete finite-rank Macdonald insertion sum. It is not a selected radial-colored residue or a continuation of the one-flavor eigenvalue support. The deduction awaits independent review. The [entry](../ENTRY.md) was read in full in this batch; the exact formula and rational arithmetic implementation are the existing [degree-one Pieri note](resonant-pieri-cancellation-34.md) and [resonant_pieri_34.py](resonant_pieri_34.py).

## Exact physical first coefficient

Use \(t=x_1\), \(u=x_2\), \(z=x_3\), \(p=y\), and retain \(q=tuz/p\). The physical first transverse coefficient is

\[
[z]I_4^U(t,u,z;p)
=g_z(t,u;p)L_{4,(1)}(t,u;p),
\qquad
g_z=\frac{(1-t)(1-u)(1-tu/p)}{1-p}.
\tag{2}
\]

Here \(L_{4,(1)}\) is the full Macdonald-face moment with insertion \(p_1(Z)p_{-1}(Z)\). At the wall \(t=-2\), \(p=1/2\),

\[
g_z(-2,u;1/2)=6(1-u)(1+4u)=6+18u-24u^2.
\tag{3}
\]

The exact insertion identity is

\[
\frac{L_{4,(1)}}{H_4}
=\sum_{\ell(\nu)\le4}u^{|\nu|}
\sum_{\kappa/\nu\text{ one box}\atop\ell(\kappa)\le4}
\left(\psi'_{\kappa/\nu}\right)^2
\frac{b_\nu}{b_\kappa}R_{4,\kappa}.
\tag{4}
\]

All squares in (4) are algebraic. The finite-rank norm \(R_{4,\kappa}\), the complete hook ratio, and every allowed added row remain in the sum.

## Complete rational thermal coefficient

Set \(\varepsilon=t+2\), so

\[
h=\varepsilon-\varepsilon^2/4.
\tag{5}
\]

For each of the three thermal degrees needed by (3), enumerate **every** partition \(\nu\vdash d\) of length at most four and every allowed added row. Form the complete factor product in (4) using `moment_factors`, then extract its rational Laurent jet with `jet` in the existing script. The calculation uses Python's exact `Fraction` arithmetic at \(p=1/2\), with no numerical approximation.

The complete sums are:

| Thermal degree \(d\) | Largest individual pole of \([u^d](L_{4,(1)}/H_4)\) | Complete \(\varepsilon^{-1}\) coefficient |
|---:|---:|---:|
| \(13\) | \(1\) | \(-30240\) |
| \(14\) | \(1\) | \(0\) |
| \(15\) | \(1\) | \(0\) |

In particular, no term in these three finite sums has an additional higher pole whose normal derivative could contribute to the requested highest aggregate. The jet routine was evaluated to order three, more than needed for these simple poles. The sums above are complete at their stated degrees; the zeros are not used to infer anything at larger degree.

For reproducibility, the finite calculation is specified entirely by the existing functions: for each \(d\in\{13,14,15\}\), call `partitions(d, 4)`; for each output \(\nu\), include row \(r\in\{0,1,2,3\}\) when \(r=0\) or \(\nu_{r-1}>\nu_r\); evaluate `jet(moment_factors(nu, r, 4), order=3)`; sum the entries with Laurent exponent \(-1\). Also record the minimum leading exponent returned by `jet`, which is \(-1\) at all three degrees. This is the focused coefficient computation performed here.

## Normalization and assembly

The complete axis normalization has

\[
\lim_{h\to0}hH_4(t;p)
=-\frac{p^{16}}{2(p;p)_4(-p;-p)_3}
\quad\Longrightarrow\quad
\left.\lim_{h\to0}hH_4\right|_{p=1/2}
=-\frac1{51030}.
\tag{6}
\]

Indeed \((p;p)_4=315/1024\) and \((-p;-p)_3=81/64\) at \(p=1/2\). Equation (5) has leading derivative one, so a simple \(\varepsilon^{-1}\) coefficient is also the corresponding simple \(h^{-1}\) coefficient. Combining the table with (6) gives

\[
\left([u^{13}],[u^{14}],[u^{15}]\right)
\lim_{h\to0}h^2L_{4,(1)}
=\left(\frac{16}{27},0,0\right)
\qquad(p=1/2).
\tag{7}
\]

Finally, (2)–(3) give

\[
[u^{15}z]\mathcal T_4^U
=6\cdot0+18\cdot0-24\cdot\frac{16}{27}
=-\frac{128}{9},
\]

which proves (1). The coefficient is meromorphic in \(p\), with this regular nonzero specialization. It therefore is not identically zero as a Laurent series in the inherited original nome chamber.

## Scope of the obstruction

The source relation \(q=tuz/p\) is already included in (2). Thus \(D=1\) in (1) is the original third scalar degree as well as the independent second-nome degree after its required monomial conversion. The result exhibits a contribution beyond the proposed vacuum endpoint while retaining the full physical first correction.

For \(SU(4)\), the exact first-order interface is instead

\[
[z]I_4^{SU}
=\frac{g_z}{I_1^{U,\mathrm{face}}}
\left(L_{4,(1)}-I_4^{U,\mathrm{face}}\right).
\tag{8}
\]

This keeps the full abelian subtraction. The face inverse has its own scalar series, so the finite \(U(4)\) support statement must not be copied to \(SU(4)\). Likewise, an original polynomial filter requires its insertion in every term of (4); no filtered witness is claimed by dropping it.

The exact nonzero coefficient (1) is the only new support conclusion here. Establishing a sharper all-rank bound, or proving a finite upper endpoint even at rank four, requires control of the uncomputed infinite thermal tail. No such conclusion is inferred from the finite rational data.
