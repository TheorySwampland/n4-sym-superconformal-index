# Certified pressure of an inherited residue family

At the exact canonical wall, a specified nonzero family of full-source ordered residues has pressure

\[
P_{\mathrm{res}}=12.0914681192542308959\ldots,
\tag{1}
\]

along ranks \(N=4,11,29,76,199,\ldots\). Its excess over the actual gravitational Legendre maximum is

\[
\delta_{\mathrm{res}}
=2.9368935784094714286\ldots>0.
\tag{2}
\]

These are certified rates of terms in an exact inherited residue expansion, not rates of the sum. The [saturated fusion proof](exact-wall-saturated-residue-fusion-59.md) establishes the branch, its original-cycle incidence, and its nonvanishing at every rank in this subsequence. This companion supplies complete scalar-product bounds, an explicit common kernel anchor, and the resulting quantitative cancellation requirement. It does not assert a lower bound for the signed physical index.

## Full scalar and explicit anchor

Use

\[
p=\exp\!\left(-\frac{4\pi\sqrt{17}}{1361}
-\frac{33\pi i}{1361}\right),\qquad
q=-p^{50},\qquad a=-p^{17},\qquad R=p^{100},
\]
\[
A=(p;p)_\infty(q;q)_\infty,
\qquad C=A\Gamma(a;p,q)^3.
\tag{3}
\]

The full pair has local logarithmic-coordinate coefficients

\[
W(e^\eta)=\kappa\eta^2(1+O(\eta)),\qquad
W(ae^\eta)=\lambda\eta^{-3}(1+O(\eta)),
\]
\[
\kappa=-C^2,\qquad
\lambda=-\frac{a^{-1}\theta(a;p)\theta(a;q)}{A^2C},\qquad
C=\frac{(p;p)_\infty^4}
{(q;q)_\infty^2\prod_{k=1}^{33}\theta(p^k;q)^3}.
\tag{4}
\]

Every factor here belongs to the complete physical pair. Gamma reflection and the shift equations prove (4), as shown in the fusion note; no first-mode replacement occurs.

The original full-period boundary formula uses annuli
\(P^{100+\epsilon_i}<|z_i|<P^{\epsilon_i}\), where \(P=|p|\) and \(0<\epsilon_i<1\). The fixed choice

\[
b=-p^2,\qquad
\chi_+=\Phi_R(R/b),\quad
\chi_-=\Phi_R(a/b),\qquad
\Phi_R(z)=z\partial_z\log\theta(z;R)
\tag{5}
\]

lies strictly inside every annulus, independently of rank and the ordering of the distinct \(\epsilon_i\). The computation below proves that both kernel values are nonzero. In particular, the generic-anchor requirement in the fusion formula can be replaced by this explicit choice.

The certified values are

| Quantity | Enclosed value |
| --- | --- |
| \(\log|C|\) | \(16.1688501195953234574\ldots\) |
| \(\log|\kappa|\) | \(32.3377002391906469148\ldots\) |
| \(\log|\lambda|\) | \(11.9507902374851841073\ldots\) |
| \(\chi_+\) | \(-0.4735251618406922372\ldots+0.0365968442344219473\ldots i\) |
| \(\chi_-\) | \(0.1496710270745577677\ldots+0.6030598558441360256\ldots i\) |

The first three interval radii are below \(10^{-37}\); the last two are below \(10^{-72}\) in each coordinate. Thus the kernel powers in the selected term are finite, nonzero, and contribute only \(O(N)\) to its logarithm.

## Complete product tail

The [certificate script](exact-wall-fusion-scalar-certificate-59.py) uses Arb balls at 256-bit precision. If \(|v|<1\) and \(|z||v|^K<1\), the omitted logarithmic tail of \((z;v)_\infty\) obeys

\[
\left|\sum_{j=K}^{\infty}\log(1-zv^j)\right|
\le
\frac{|z||v|^K}{(1-|v|)(1-|z||v|^K)}.
\tag{6}
\]

This follows by expanding each logarithm inside the unit disk and summing its absolute series. Hence the real logarithmic tail obeys the same bound. The finite product is evaluated as a complex ball, its nonvanishing is checked, and the symmetric real interval from (6) is added to its log modulus. A theta function uses this procedure twice, at \(z\) and \(v/z\).

For the kernel, the exact convergent expansion is

\[
\Phi_R(z)=
-\sum_{j\ge0}\frac{zR^j}{1-zR^j}
+\sum_{j\ge0}\frac{R^{j+1}/z}{1-R^{j+1}/z}.
\tag{7}
\]

After \(K\) terms in each sum, let \(u_1=|z||R|^K\) and \(u_2=|R|^{K+1}/|z|\). The remaining complex modulus is at most

\[
\frac1{1-|R|}
\left(\frac{u_1}{1-u_1}+\frac{u_2}{1-u_2}\right),
\qquad u_1,u_2<1.
\tag{8}
\]

The script adds a containing rectangle of this radius and verifies that neither result contains zero. It uses 2500 factors for nome \(p\), 100 for nome \(q\), and 100 terms per kernel sum. All omitted tails are included. The [saved output](exact-wall-fusion-scalar-certificate-59.json) contains every tail bound and the resulting balls; the calculation takes less than a second and involves no rank scan or index integration.

## Rank limit and signed consequence

The fusion populations satisfy \(n^2+m^2-3nm=1\) and \(N=n+m\). The specified physical residue term has the exact form

\[
T_N=
\frac{C^{N-1}}{N!}\,s_N
\left(\prod_\ell d_\ell!\right)
\kappa^{\binom n2+\binom m2}\lambda^{nm}
\chi_+^{n-1}\chi_-^m,
\qquad s_N\in\{1,-1\},
\tag{9}
\]

with saturated batch sizes \(3,7,18,47,\ldots\). The fusion note proves its signs and inherited incidence. Since
\(nm=(N^2-1)/5\), \(\sum d_\ell=N-1\), and \(\prod d_\ell!\le(N-1)!\), its limit is

\[
\lim_{j\to\infty}N_j^{-2}\log|T_{N_j}|
=\frac3{10}\log|\kappa|+\frac15\log|\lambda|
=P_{\mathrm{res}}.
\tag{10}
\]

The [canonical gravitational wall theorem](gravitational-canonical-chiral-wall-58.md) identifies the actual Legendre maximum at these moduli as

\[
P_{\mathrm{grav}}=\Re\Phi
=\frac{16352\pi\sqrt{17}}{23137}
=9.1545745408447594673\ldots.
\tag{11}
\]

The interval certificate proves

\[
12.09146811925423<P_{\mathrm{res}}<12.09146811925424,
\qquad
P_{\mathrm{res}}-P_{\mathrm{grav}}>2.93689357840947.
\tag{12}
\]

To state exactly what remains, denote by \(\mathcal R_N\) the sum of all other terms in this same ordered expansion, so \(\mathcal I_{SU(N)}=T_N+\mathcal R_N\). If the full index obeys \(\limsup N^{-2}\log|\mathcal I_{SU(N)}|\le P_{\mathrm{grav}}\), then, for every \(0<\varepsilon<\delta_{\mathrm{res}}\), along sufficiently large ranks in the subsequence,

\[
\boxed{
\left|1+\frac{\mathcal R_{N_j}}{T_{N_j}}\right|
\le e^{-(\delta_{\mathrm{res}}-\varepsilon)N_j^2}.
}
\tag{13}
\]

This is an immediate consequence of (10), not an assumption that such cancellation is impossible. In particular, the original universal coefficient-window claim would require (13): [strict-modulus canonical equivalence](strict-modulus-canonical-equivalence-57.md) gives its full phase-norm upper bound \(P_{\mathrm{grav}}\), which also bounds this one phase. The residue construction therefore supplies an explicit cancellation target at arbitrarily large rank. It does not yet supply the net-index lower bound needed for a contradiction.

The [two-site packet analysis](exact-wall-two-site-packet-period-defect-59.md) proves a local signed cancellation after grouping negative-site poles, but also identifies the nonperiodic inner-face correction required to return to the inherited annular expansion. That correction is unestimated. Thus the local cancellation neither removes the term (9) from its stated expansion nor settles the full cancellation requirement (13).
