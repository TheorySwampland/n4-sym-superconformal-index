# Paired kernel for the Theta route

The single-letter translation filtration in [ward-theta-circuit.md](ward-theta-circuit.md) does not persist as a linear interaction count after the Gaussian trace is taken. This note gives the exact kernel for an arbitrary ordered current product and isolates the physical deformation of that kernel. It identifies a missing combined-kernel estimate, without disproving the desired trace bound. The derivation is new and awaits review.

## Current convention

Write $M=(1-q)(1-u)$ and use plethystic multiplication and translation

$$
P_Cf[X]=\Omega[CX]f[X],\qquad
T_Bf[X]=f[X+B].
$$

Define the current

$$
D(w)=P_{-w}T_{M/w}
=\sum_{n\in\mathbb Z}D_nw^n.
\tag{1}
$$

For a formal alphabet $A$, let $\Psi_Ap_\nu=p_\nu[A]p_\nu$. Equivalently, its eigenvalue on $p_m^k$ is $A_m^k$, where $A_m=p_m[A]$. Its vacuum-normalized trace is

$$
Z_A=\operatorname{Tr}\Psi_A
=\prod_{m\geq1}(1-A_m)^{-1}.
$$

The identities below can be interpreted formally in the activity variables and in the prescribed ordered Laurent expansions of the current variables. In the physical specialization, expand first about $s=z=0$ and $h=0$. No assertion about taking absolute values on coincident current contours is required.

## Exact normalized trace

For any alphabets $B,C$, the independent oscillator trace gives

$$
\frac{\operatorname{Tr}(\Psi_A P_C T_B)}{Z_A}
=\Omega\left[\frac{A}{1-A}BC\right].
\tag{2}
$$

Indeed, in mode $m$, the creation and annihilation factors are $\exp(C_mp_m/m)$ and $\exp(B_m\partial_{p_m})$. Summing their diagonal against $A_m^k$ gives

$$
\frac1{1-A_m}
\exp\left(\frac{A_mB_mC_m}{m(1-A_m)}\right).
$$

Multiplication over modes proves (2).

For an ordered product of $r$ currents, put

$$
W=w_1+\cdots+w_r,\qquad
W^-=w_1^{-1}+\cdots+w_r^{-1}.
$$

The Weyl relation $T_BP_C=\Omega[BC]P_CT_B$ yields

$$
D(w_1)\cdots D(w_r)
=\left(\prod_{i<j}\Omega[-M w_j/w_i]\right)
P_{-W}T_{MW^-}.
\tag{3}
$$

Consequently the complete normalized kernel is

$$
\boxed{
\mathcal K_A(w_1,\ldots,w_r)
:=\frac{\operatorname{Tr}(\Psi_A D(w_1)\cdots D(w_r))}{Z_A}
=\prod_{i<j}\Omega[-M w_j/w_i]\,
\Omega\left[-M\frac{A}{1-A}WW^-\right].
}
\tag{4}
$$

The first factor is the original ordered-current interaction. The second includes the contraction with the completed activity trace. Both belong to the same kernel and may cancel after the relevant shuffle combination and coefficient extraction.

## Physical deformation

Use the complete physical activity alphabet

$$
A=\frac{s+h-sh-z}{1-z},\qquad
A_m=\frac{s^m+h^m-(sh)^m-z^m}{1-z^m}.
$$

As an identity of alphabets, checked at each power sum,

$$
1-A=\frac{(1-s)(1-h)}{1-z}.
$$

Therefore

$$
\begin{aligned}
\frac{A}{1-A}-\frac{h}{1-h}
&=\frac{s+h-sh-z}{(1-s)(1-h)}
-\frac{h(1-s)}{(1-s)(1-h)}\\
&=\frac{s-z}{(1-s)(1-h)}.
\end{aligned}
\tag{5}
$$

In particular, (4) factors exactly as

$$
\boxed{
\mathcal K_A
=\mathcal K_h\,
\Omega\left[-M\frac{s-z}{(1-s)(1-h)}WW^-\right],
}
\tag{6}
$$

where $\mathcal K_h$ denotes the kernel with geometric activity $A_m=h^m$. Equation (6) includes arbitrary current count and all transverse orders. Its deformation factor has logarithm

$$
-\sum_{m\geq1}
\frac{(1-q^m)(1-u^m)(s^m-z^m)}
{m(1-s^m)(1-h^m)}
\sum_{i,j=1}^r(w_i/w_j)^m.
\tag{7}
$$

Thus the paired source couples every current to every current. There are $r^2$ terms in the inner sum, including the diagonal terms.

## Filtration before pairing

The [Garsia–Mellit translation identity, Proposition 2.6 and its proof](https://arxiv.org/html/1604.08655v2#S2.SS2), uses

$$
T_xD_nT_{-x}=D_n-xD_{n-1}
$$

for a single letter $x$. More generally,

$$
T_BD_nT_{-B}
=\sum_{j\geq0}(-1)^je_j[B]D_{n-j},
\qquad
T_BD(w)T_{-B}=\Omega[-wB]D(w).
\tag{8}
$$

For a word of $r$ currents, one single-letter source has degree at most $r$. An alphabet of $\ell$ positive letters instead gives total source degree at most $\ell r$, with degree at most $r$ in each individual letter. A virtual alphabet can give an infinite series. Thus the single-letter statement is not a total-degree bound independent of the size of the second alphabet.

For example, the virtual alphabet $B=(s-z)/(1-z)$ gives one factor

$$
\Omega[-wB]=\frac{(sw;z)_\infty}{(zw;z)_\infty}
$$

per current. At $|w|\leq R$, its joint coefficient norm is at most

$$
E(S,Z,R)=\prod_{j\geq0}
\frac{1+SRZ^j}{1-RZ^{j+1}}<\infty
\qquad(Z<1,\ RZ<1).
$$

Before pairing, this gives $E(S,Z,R)^r$, independent of $q,u$. In (6), the trace introduces the second alphabet $W^-$; the resulting interaction is the full product alphabet $WW^-$, rather than a single-letter translation. The degree-preserving operator $\Psi_A$ cannot itself be replaced by $T_A$.

## Count and remaining estimate

The current count $r$ in (1)–(8) is the length of a chosen product of the $D_n$. It is not automatically the number of distinct active cells in [ward-content-envelope.md](ward-content-envelope.md). In the Garsia–Mellit representation, a diagonal symmetric function of content degree $d$ is expressed using words of length $d$. An active cell can carry arbitrarily high content powers in the full grand-fugacity expansion, so one active cell need not correspond to one current. A proof using the content envelope must establish the appropriate connection rather than identify these counts.

Even under the favorable additional assumption that the two counts agree, separately majorizing the $r^2$ interactions in (7) by a bound of order $\exp(Cr^2)$ does not yield the needed envelope estimate. The available distinct-content suppression is of order $\exp(-a r^{3/2}+O(r\log r))$ at fixed strict tangential radii. Multiplying those two majorants does not give a summable upper-bound series when $C>0$.

This is a limitation of that majorization. An $\exp(Cr^2)$ upper bound is not a lower bound, does not show that the exact kernel grows quadratically exponentially, and does not disprove the physical trace estimate. The ordered-current interaction, shuffle symmetrization, and paired-source deformation must still be combined before taking the decisive norm. A bound for that combined kernel, with a universal exponential cost per unmarked insertion and only one tangential-radius-dependent prefactor, remains open.
