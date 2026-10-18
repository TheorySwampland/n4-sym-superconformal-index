# Complex thermal pressure of the hook trace

Allowing the degree fugacity to have a phase strengthens the rank-one obstruction to a hook-vacuum majorant. The real-degree threshold three from [ward-hook-rank-one-pressure.md](ward-hook-rank-one-pressure.md) does not extend to the full degree coefficient norm. A fixed strict tangential witness gives excess pressure for every

$$
1<C<C_*:=1+\left(\frac12-\frac{6\log^2 2}{\pi^2}\right)^{-1}
=5.809551576934095\ldots.
\tag{1}
$$

This is a lower bound on a possible universal slope for that particular vacuum majorant. No matching upper bound at $C_*$ is proved. It does not exclude a character estimate with a finite tail base or decide convergence of the complete grand series. The new deduction awaits independent review.

## Complex degree scale

Keep the notation of the rank-one note:

$$
\mathcal G=\operatorname{Tr}(\Psi_c\mathsf R_\xi),\qquad
F=\mathcal G/R_\infty,\qquad K_1=[\xi]F,\qquad
c_m=h^m(1-(-z)^m),
$$

$$
L(q,u)=\operatorname{Li}_2(q)+\operatorname{Li}_2(u)-\operatorname{Li}_2(qu),
\qquad M=(1-q)(1-u),\qquad A_0=\pi^2/6.
$$

Fix $s=C+iv$ with $C>1$, and put

$$
h=e^{-sT},\qquad z=Tw,\qquad |w|\le1,\qquad T\downarrow0.
$$

In particular the degree radius is $H=|h|=e^{-CT}$. At every fixed strict tangential bidisk, the exact rank-one formula gives

$$
\boxed{
\log K_1(e^{-sT},Tw;q,u)
=\frac1T\left(\frac{L(q,u)}s-\frac{Mw}{s(s-w)}\right)+O(1).
}
\tag{2}
$$

The bounded remainder is uniform on that bidisk and on $|w|\le1$, with $s$ fixed. To justify the complex continuation directly, at $z=0$ write

$$
\log K_1(h,0;q,u)
=\sum_{m\ge1}\frac{q^m+u^m-(qu)^m}{m(1-e^{-smT})}.
$$

On the fixed right-half-plane ray $x=st$, $t>0$, the quantity
$[ (1-e^{-x})^{-1}-x^{-1}-1/2]/x$ is bounded. It has a finite limit at zero, has no pole on the ray, and tends to zero at infinity. The exponentially decaying tangential numerator therefore proves the usual leading term $L/(sT)$ and a bounded remainder.

For the hook perturbation use the exact identity (5) of the rank-one note with
$d_m=1-e^{-smT}$ and $x_m=(-Tw)^m/(e^{smT}-1)$. Since
$|e^{smT}-1|\ge e^{CmT}-1$, the terms $m\ge2$ contribute only $O(1)$. The first term gives

$$
\frac1{1-h(1+Tw)}-\frac1{1-h}
=\frac{w}{s(s-w)T}+O(1),
$$

which proves (2). Here $|s|>1$ prevents a source pole.

The positive two-letter vacuum is

$$
Z_2(H,T)=\prod_{m\ge1}\bigl(1-H^m(1+T^m)\bigr)^{-1}.
$$

Its pressure remains $T\log Z_2(e^{-CT},T)\to A_0/C$. Hence the excess supplied by (2) is

$$
P_{C,v}(q,u;w)
=\operatorname{Re}\left(\frac{L}s-\frac{Mw}{s(s-w)}\right)-\frac{A_0}C.
\tag{3}
$$

For reference, the exact optimization over the hook phase is

$$
\max_{|w|\le1}P_{C,v}
=\operatorname{Re}\frac Ls-\frac{A_0}C
+\frac{|M|-\operatorname{Re}(M/s)}{|s|^2-1}.
\tag{4}
$$

Indeed, the disk image $w/(s-w)$ has center $1/(|s|^2-1)$ and radius $|s|/(|s|^2-1)$. Formula (4) is not needed for the witness below, which uses $w=1$.

## A strict-radius witness

First take boundary tangential parameters $q=u=e^{i\varepsilon}$ with small positive $\varepsilon$. The identity $L(q,q)=-2\operatorname{Li}_2(-q)$ and its analytic expansion near $q=1$ give

$$
L(e^{i\varepsilon},e^{i\varepsilon})
=A_0+2i(\log2)\varepsilon-\frac{\varepsilon^2}{2}+O(\varepsilon^3),
\qquad
M=-\varepsilon^2+O(\varepsilon^3).
\tag{5}
$$

Set $v=k\varepsilon$ and $w=1$, with $k$ real and fixed. Substitution into (3) yields

$$
P_{C,k\varepsilon}(e^{i\varepsilon},e^{i\varepsilon};1)
=\frac{\varepsilon^2}{C}
\left[-\frac12+\frac1{C-1}
+2(\log2)\frac kC-A_0\left(\frac kC\right)^2\right]
+O_C(\varepsilon^3).
\tag{6}
$$

Choose $k=C\log2/A_0$. The bracket then becomes

$$
\frac1{C-1}-a,\qquad
a=\frac12-\frac{\log^2 2}{A_0}>0.
\tag{7}
$$

The positivity of $a$ follows, for example, from $\log2<0.7$ and $A_0>1.6$. For any fixed $1<C<C_*$ the bracket is positive. Choose one sufficiently small fixed $\varepsilon>0$ so that the excess in (6) is positive. Continuity then supplies one fixed $r<1$, sufficiently close to one, such that

$$
q=u=re^{i\varepsilon},\qquad
v=\frac{C\log2}{A_0}\varepsilon,
\qquad P_{C,v}(q,u;1)=g>0.
\tag{8}
$$

All these parameters are fixed before $T\downarrow0$. The boundary pair was used only to select the strict witness; (2) is applied only at (8).

## Full norm consequence

For any fixed grand radius $0<\rho<1$, let $\|\cdot\|_{\rho,r,r,H,T}$ denote the joint absolute coefficient norm in $\xi,q,u,h,z$. Evaluation of the first grand coefficient on its degree circle gives

$$
\|F\|_{\rho,r,r,e^{-CT},T}
\ge\rho\left|K_1\left(e^{-(C+iv)T},T;
re^{i\varepsilon},re^{i\varepsilon}\right)\right|.
$$

Consequently

$$
\boxed{
\liminf_{T\downarrow0}T\log
\frac{\|F\|_{\rho,r,r,e^{-CT},T}}{Z_2(e^{-CT},T)}
\ge g>0.
}
\tag{9}
$$

This remains true if the full norm is infinite. It also holds for the raw generator $\mathcal G$: its first coefficient is
$K_1-g_1(q,u)Z_c(h,z)$, and
$|Z_c(h,z)|\le Z_2(H,T)$. The subtracted term has no greater than vacuum pressure and cannot cancel the excess in (9).

For every nonnegative proposed slope $B<C_*$, choose
$\max\{1,B\}<C<C_*$. Then $H(1+BT)\le1$ for all sufficiently small $T$, but (9) rules out a bound by a $T$-independent multiple of $Z_2(H,T)$ for the full joint norm throughout that domain. In particular the real-$h$ rank-one bound at slope three cannot be promoted to an $h$ coefficient norm with the same vacuum and domain. The distinction is the phase of $h$ of size $O(T)$; it changes the leading pressure even though its modulus is unchanged.

No upper estimate at or above $C_*$, optimality of this witness, all-rank convergence, or failure of a finite-base character estimate follows from this calculation.
