# Growing half-wall determinant

Date: 2026-10-28. Twelfth analytic batch. Status: a uniform full soft-product estimate and an explicit hard-endpoint reduction, awaiting independent review. The hard conclusion is stated with the polynomial phase-separation input isolated below; that input belongs to the companion arithmetic calculation. No parameter scan or generic high-degree modular norm estimate is used.

At an exact half-integer strip wall, all soft characters have a quantitative first surviving alias. Their complete radial loss is at most $C[N^2/(Qg^2)+N/g]$, and their remaining logarithmic loss is $O(N\log N)$. The estimate stays uniform when the transformed nome approaches the unit circle. It includes the vertical characters and both horizontal endpoints.

## Geometry and normalization

Write the transformed standard subgroup as $(M,g,r')$, with $Mg=N$, and use its true characters, including the shear carry. Let $p'=e^{2\pi i\tau'}$, $P'=-\log|p'|$, and

\[
Y=\frac{MP'}{2\pi g},\qquad
\mu=\frac{P'}{2g},\qquad
\rho=e^{-\mu}.
\tag{1}
\]

The admissible deep-cusp geometry supplies

\[
Y\ge576Q\log(N+e),\qquad
\frac cN\le\frac{P'}g,\qquad P'\le C,
\qquad g\le C\sqrt N,
\tag{2}
\]

where the constants are absolute on the physical supporting family. In particular

\[
1-\rho\ge\frac cN,\qquad
\rho^M=e^{-\pi Y}.
\tag{3}
\]

For the modular matrix $\gamma=\left(\begin{smallmatrix}a_\gamma&b_\gamma\\c_\gamma&d_\gamma\end{smallmatrix}\right)$, the same geometry gives

\[
r_0\le |c_\gamma\tau_Q+d_\gamma|^2\le\frac{CN}{g^2}.
\tag{3a}
\]

This bound will control the final weight-one conversion.

The regulator prime obeys $Q\asymp\log^2N$, $Q\nmid N$. Thus $Q\nmid M,g$.

At the half-integer wall choose the adjacent chamber with $\sigma=1$. Its parameters satisfy

\[
|E|=1,\quad |D|=\rho,\quad D^2E=p'^{1/g},
\qquad j=-B,\quad k=2B+1,\quad2j+k=1.
\tag{4}
\]

Let $\zeta_\nu=e^{-2\pi i\nu/g}$ and put

\[
v_0=D^M\zeta_{-r'}^j,\qquad U=E^M\zeta_{-r'}^k,
\]
\[
V=D^b\zeta_\nu^j,\qquad A=E^b\zeta_\nu^k.
\tag{5}
\]

All additive powers are retained. The wall torsion geometry gives $U\ne1$; every $A,U$ has order dividing $144Qg$, so every nonzero difference of these roots has modulus at least $c/(Qg)$. In particular

\[
|1-U|\ge\frac c{Qg}.
\tag{6}
\]

The actual raw eigenvalues are denoted $\Lambda_{b,\nu}$. Their complete grouped residue convention is

\[
\mathcal B_H=(-1)^{N-1}\frac{\mathcal Z_H}
{\prod_{\chi\ne1}\Lambda_\chi},\qquad
H_N=(-1)^{N-1}N\prod_{\chi\ne1}\Lambda_\chi.
\tag{7}
\]

## Exact alias

The crossed-strip harmonic factor gives the exact split

\[
\Phi_{\ell,\nu}=W+\mathcal R(V_\ell,W),\qquad
V_\ell=D^\ell\zeta_\nu^j,\quad W=E^\ell\zeta_\nu^k,
\]
\[
\boxed{
\mathcal R(v,w)
=\frac{v(1-w)[2-v(1+w)]}{1-wv^2}.}
\tag{8}
\]

The nondecaying $W$ terms sum geometrically by the wall-side continuation. The remaining series converge absolutely, and the complete eigenvalue is

\[
\begin{aligned}
\frac{\Lambda_{b,\nu}}M
={}&\frac{(1-A)(1-U/A)}{1-U}
+2\sum_{h\ge1}\mathcal R(v_0^h,U^h)\\
&-\sum_{h\ge0}\mathcal R(Vv_0^h,AU^h)
-\sum_{h\ge1}\mathcal R(V^{-1}v_0^h,A^{-1}U^h).
\end{aligned}
\tag{9}
\]

For $b=0,\nu\ne0$, equation (9) uses the full zero-harmonic winding value. In this case $AV^2=\zeta_\nu\ne1$, so the endpoint term is well defined. The trivial character is excluded.

## Uniform first soft alias

Suppose $A=1$. Both the nondecaying bulk factor and the $h=0$ endpoint term vanish. Set $v=v_0$ and $z=V$. Then

\[
\boxed{
\frac{\Lambda_{b,\nu}}M
=\sum_{h\ge1}
\left[2\mathcal R(v^h,U^h)
-\mathcal R(zv^h,U^h)
-\mathcal R(z^{-1}v^h,U^h)\right].}
\tag{10}
\]

The exact convergent expansion for $|w|=1$, $|x|<1$ is

\[
\mathcal R(x,w)
=(1-w)\left[
2\sum_{r\ge0}w^r x^{2r+1}
-(1+w)\sum_{r\ge0}w^r x^{2r+2}
\right].
\tag{11}
\]

Also $|1-U^h|\le h|1-U|$. Two regions suffice to retain the first nonzero alias uniformly.

### Comparable endpoint

If $|z|\ge|v|^{1/2}$, then $|v/z|\le|v|^{1/2}$. Every monomial in (11) has the exact symmetric factor

\[
2-z^\ell-z^{-\ell}
=-\frac{(z^\ell-1)^2}{z^\ell},
\]

and, since $|z|\le1$,

\[
\frac{|2-z^\ell-z^{-\ell}|}{|2-z-z^{-1}|}
\le\ell^2|z|^{1-\ell}.
\tag{12}
\]

Thus the linear term of the first harmonic dominates all its higher powers with relative error $O(|v|^{1/2})$. The $h\ge2$ alias sum has relative error $O(|v|)$. Uniformly,

\[
\boxed{
\frac{\Lambda_{b,\nu}}M
=-2(1-U)v\frac{(z-1)^2}{z}
\left[1+O(|v|^{1/2})\right].}
\tag{13}
\]

Equation (12) retains the cancellation when $z$ approaches one; an absolute Taylor error would not suffice.

For $b>0$, $|1-z|\ge1-\rho\ge c/N$. For a vertical soft character $b=0$, the equation $A=\zeta_\nu^k=1$ and the identity $2j+k=1$ imply $z=\zeta_\nu^j\ne1$. Its root spacing gives $|1-z|\ge c/g\ge c/N$. Therefore (13) supplies

\[
|\Lambda_{b,\nu}|
\ge cM|1-U|N^{-2}\rho^{M-b}
\tag{14}
\]

throughout this region.

### Opposite endpoint

If $|z|<|v|^{1/2}$, put $w=v/z$. One has $|w|\le\rho<1$. The complete first opposite-end alias is nonzero, because

\[
\begin{aligned}
|\mathcal R(w,U)|
&=\frac{|w||1-U||2-(1+U)w|}{|1-Uw^2|}\\
&\ge |1-U||w|(1-|w|)
\ge cN^{-1}|1-U||w|.
\end{aligned}
\tag{15}
\]

The other two first-harmonic terms have total modulus at most $C|1-U||v|$, hence relative size $O(N|z|)$. For $h\ge2$, equation (11) and $|1-U^h|\le h|1-U|$ bound the full tail relative to (15) by $O(N|v|)$. Consequently

\[
\boxed{
\frac{\Lambda_{b,\nu}}M
=-\mathcal R(v/z,U)
\left[1+O(N|v|^{1/2})\right].}
\tag{16}
\]

The complete rational term in (15), rather than just its first Taylor coefficient, is essential when $|w|$ is close to one. Equations (2)–(3) make the relative error in (16) smaller than every prescribed inverse power of $N$.

Combining both regions with (6) proves the uniform bound

\[
\boxed{
|\Lambda_{b,\nu}|\ge
\frac{cM}{QgN^2}\,e^{-\mu(M-b)}
\qquad(A=1).}
\tag{17}
\]

The symmetry $(b,\nu)\mapsto(M-b,-\nu-r')$ sends $(A,V)$ to $(U/A,v_0/V)$. Hence

\[
\boxed{
|\Lambda_{b,\nu}|\ge
\frac{cM}{QgN^2}\,e^{-\mu b}
\qquad(A=U).}
\tag{18}
\]

The two sets are disjoint because $U\ne1$.

## Complete soft-product cost

For clarity, the transformed horizontal flavor is

\[
A'=-\frac{17a_\gamma}{36}+\frac{J}{48Q},\qquad
J=5a_\gamma-24b_\gamma,
\quad K=24d_\gamma-5c_\gamma,
\quad a_\gamma K+c_\gamma J=24.
\]

The half-integer wall forces $Q\mid K$. Since $Q\nmid g$ and $Q>5$, primitivity of the modular matrix and the displayed identity give $Q\nmid J$. The unit factor $E=e^{-4\pi iA'}$ therefore has a nontrivial $Q$-part. Together with $Q\nmid M,g$, this proves

\[
A=1\ \Longrightarrow\ Q\mid b,
\qquad
A=U\ \Longrightarrow\ Q\mid(M-b).
\tag{19}
\]

Thus there are at most $C(N/Q+g)$ soft modes, including all vertical soft characters. Since

\[
\mu M=\frac{P'N}{2g^2}\le\frac{CN}{g^2},
\]

their total radial loss from (17)–(18) is at most

\[
\boxed{
C\left(\frac NQ+g\right)\frac N{g^2}
\le C\left(\frac{N^2}{Qg^2}+\frac Ng\right).}
\tag{20}
\]

The remaining logarithmic loss is $O(N\log N)$ because $Q\asymp\log^2N$ and $g\le C\sqrt N$. No soft eigenvalue, endpoint mode, or center normalization factor has been omitted.

## Hard interior

For $A\ne1,U$, the bulk factor in (9) has modulus at least $c/(Q^2g^2)$. The elementary bound

\[
|\mathcal R(x,w)|\le\frac{C|x|}{1-|x|},\qquad |w|=1,
\]

and (3) bound the full alias remainder by $CN(\rho^b+\rho^{M-b})$. Therefore every mode with

\[
\mu\min(b,M-b)\ge C_0\log(NQ)
\tag{21}
\]

has a polynomial lower bound, for an absolute sufficiently large $C_0$. The deep-cusp hypothesis ensures that the two endpoint windows in the complement of (21) are disjoint.

## Exact hard-endpoint factor

By symmetry take $\mu b\le C_0\log(NQ)$. Keeping the complete first endpoint remainder in (9) gives

\[
\boxed{
\frac{\Lambda_{b,\nu}}M
=\frac{(1-A)\left[(1-V)^2-(U/A)(1-AV)^2\right]}
{(1-U)(1-AV^2)}
+O\left((NQ)^{C_1}|v_0|\right).}
\tag{22}
\]

This identity is obtained directly by subtracting (8) from the bulk factor in (9). Its error is superpolynomially small under (2), while

\[
|V|\ge(NQ)^{-C_0}.
\tag{23}
\]

Let $Z=AV^2$. Since $|U/A|=1$,

\[
\begin{aligned}
\left|(1-V)^2-(U/A)(1-AV)^2\right|
&\ge\left||1-V|^2-|1-AV|^2\right|\\
&=2|1-A||V|\left|\sin\frac{\arg Z}{2}\right|.
\end{aligned}
\tag{24}
\]

The half-angle modulus in this formula is branch independent. Thus an exact cancellation of a hard endpoint can occur only when $Z$ is positive real. A negative-real $Z$ is automatically separated and causes no difficulty.

The needed companion input may be stated as follows: for every admitted nonvertical hard endpoint, with some absolute exponent $C_{\rm ph}$,

\[
\boxed{
\left|\sin\frac{\arg(AV^2)}2\right|
\ge(NQ)^{-C_{\rm ph}}.}
\tag{25}
\]

The [polynomial phase theorem](growing-cusp-phase.md) supplies (25) through the identity $|1-e^{i\arg Z}|=2|\sin(\arg Z/2)|$ whenever $K\ne0$. Every physical half-integer wall has $K\ne0$: the primitive direction $K=0$ is $(c_\gamma,d_\gamma)=(24,5)$, whose transformed vertical fraction is $34/3$, so $g\beta$ is never half-integral. Thus the phase input is available on the entire physical half-wall family considered here. Formula (22) alone would not exclude a positive-real endpoint.

For a vertical hard character, $Z=\zeta_\nu\ne1$, so (25) follows directly with lower bound $c/g$. No arithmetic phase theorem is needed for those modes.

Using root separation, (23)–(25), and the upper bound four on the denominator modulus in (22), the leading term has modulus at least $(NQ)^{-C_2}$. Its error is smaller by (2). Hence every hard endpoint has a polynomial lower bound once the companion input (25) is supplied.

## Product consequence and boundary

With (25), all hard modes cost $O(N\log N)$ in the logarithm of the complete product. Combining them with (17)–(20) gives

\[
\boxed{
\log\left|\prod_{\chi\ne1}\Lambda_\chi^{\rm transformed}\right|
\ge(N-1)\log M
-C\left(\frac{N^2}{Qg^2}+\frac Ng+N\log N\right).}
\tag{26}
\]

The fixed exponent in $C$ may depend on the absolute exponent in (25), but not on the varying cusp label. Converting to physical weight-one eigenvalues costs at most $O(N\log N)$ under the stated cusp geometry. In particular,

\[
-\log\left|\prod_{\chi\ne1}\Lambda_\chi^{\rm physical}\right|
\le C\left(\frac{N^2}{Q}+N\log N\right)=o(N^2).
\tag{27}
\]

The soft conclusion (17)–(20) is unconditional under the explicit wall geometry and torsion hypotheses above. The complete half-wall conclusion (26)–(27) uses the phase-separation input (25), supplied for this physical family by the linked arithmetic companion. The remaining compact-shape, nonstandard-current, incidence, and original four-charge coefficient estimates are separate.
