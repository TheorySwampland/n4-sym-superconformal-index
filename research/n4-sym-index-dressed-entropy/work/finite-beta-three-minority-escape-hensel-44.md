# Local spectral-factor extraction at the escaping endpoint

Date: 2026-10-25. Batch 44. The existing complete \((3,5)\) norm admits a bounded exact extraction of the selected escaping determinant near \(u=\lambda^2=1\). Only polynomial division and inversion modulo the known degree-seven endpoint factor are needed. This avoids reconstructing the accessory coordinates or forming a new branch norm. The first three coupling corrections have alternating coefficient signs, but this finite observation does not establish a uniform large-cell estimate or actual-path clearance for the missing catalog.

The [program](finite-beta-three-minority-escape-hensel-44.py) and [coefficient artifact](finite-beta-three-minority-escape-hensel-44.json) preserve the new calculation. Its input is the completed [batch-42 norm](finite-beta-three-minority-whole-frequency-norm-42.json); no frequency scan or stability-certificate rerun is used.

## Coprime factor lifting

Let \(v=u-1\), and expand the complete norm as

\[
N(s,1+v)=\sum_{j\ge0}N_j(s)v^j.
\]

The [escaping branch identified in batch 43](finite-beta-three-minority-adjacent-endpoint-43.md) has the endpoint determinant

\[
E_0(s)=sU_3(s)U_5(s)
=s(s+2)^2(s+6)^2(s+12)(s+20),
\qquad
U_m(s)=\prod_{j=1}^{m-1}\bigl(s+j(j+1)\bigr).
\tag{1}
\]

Exact division gives \(Q_0=N_0/E_0\), of degree forty-two, and the exact gcd is

\[
\gcd(E_0,Q_0)=1.
\tag{2}
\]

Consequently there is a unique local monic factorization

\[
N(s,1+v)=E(s,v)Q(s,v),
\qquad
E=\sum_{j\ge0}E_j(s)v^j,
\qquad \deg_sE_j<7\quad(j>0),
\tag{3}
\]

with \(E(s,0)=E_0\). The normalized determinant of the escaping stationary branch is precisely this factor: it is holomorphic in the coupling near the endpoint, monic of degree seven in \(s\), and has endpoint value (1).

Choose \(V(s)\) with \(VQ_0\equiv1\pmod {E_0}\). Given coefficients below order \(j\), set

\[
T_j=N_j-\sum_{a=1}^{j-1}E_aQ_{j-a},
\qquad
E_j=VT_j\bmod E_0,
\qquad
Q_j=\frac{T_j-E_jQ_0}{E_0}.
\tag{4}
\]

Every displayed quotient is exact and is checked by multiplication back. The construction keeps the whole frequency variable; it is not a fit at selected frequencies. Coprimality (2) is essential and must be checked before applying this procedure to another endpoint factor.

## Exact expansion

The resulting coefficients are

\[
E_1(s)=-\frac{60}{47}(s+2)(s+6)
\left(94s^4+3279s^3+34384s^2+112084s+72192\right),
\tag{5}
\]

\[
\begin{aligned}
E_2(s)=\frac3{207646}\bigl(&277330375s^5+9872029280s^4
+121594474290s^3\\
&+638889291728s^2+1414538301544s
+1094907042816\bigr),
\end{aligned}
\tag{6}
\]

and

\[
\begin{aligned}
E_3(s)=-\frac3{1834760056}\bigl(&3994043876670s^5
+205929622311788s^4\\
&+3407136097475469s^3+23185094963693720s^2\\
&+66148302281587212s+63537069083760128\bigr).
\end{aligned}
\tag{7}
\]

Thus \(E_1\) has negative coefficients, \(E_2\) positive coefficients, and \(E_3\) negative coefficients. The normalized first derivative also has a useful exact sign:

\[
-\frac{E_1(s)}{U_3(s)U_5(s)}=32+
\frac{s(4136s^3+136580s^2+1148608s+3259824)}
{47(s+2)(s+6)(s+12)(s+20)}.
\tag{8}
\]

It is strictly larger than \(32\) for \(s>0\), and equals \(32=l^2/2\) at zero frequency. This identifies an exact favorable first correction across the whole positive frequency interval.

## Uniformity still required

The [dyadic catalog reduction](finite-beta-dyadic-stage-catalog-44.md) makes every required primitive pair coprime, with \(l=2M\). The general escaping endpoint slope is compatible with a candidate scaled determinant resembling \(s-l^2(\lambda-1)\), whose zero would lie before the actual crossing \(l^2(\lambda-1)=4C+o(1)>1/3\). A proof needs a complete-frequency remainder bound uniform in the growing pair \((n,k)\), together with continuation of the selected branch along the actual path.

The three coefficients above establish neither requirement. Alternating signs through order three do not prove complete monotonicity, a real-zero theorem, or a bound on all higher derivatives. The calculation isolates a small exact target for a structural formula; it does not enlarge the certified stage catalog.
