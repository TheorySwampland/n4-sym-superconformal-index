# The Hermitian cubic vacuum four-point function is bounded above by its free value

## Result

For the polarization of [#117](../input/problem.md), under [the vacuum input](vacuum.md) and with [the shifted threshold convention](dispersion.md), the following is a paper result at finite $N$ and arbitrary coupling:
$$
 \boxed{\displaystyle
  \mathcal G_O(z,\bar z)\le \mathcal G_O^0(z,\bar z)
 \quad\text{on the entire separated Euclidean section}.}
 \tag{1}
$$
The four-point functions are stripped of the positive $12,34$ spacetime factors, and the free comparison is at the **same** rank. Moreover the difference is $O(1/c_N)$ on every compact part of the separated Euclidean section, including fixed derivatives. A spin-sensitive moment identity below determines a sum of positive phase defects in the two nonsinglet rows in terms of the threshold scalar. The sign does not extend by this argument to a thermal expectation.

The construction uses the single-variable cut of [Ferragatta–van Rees][FvR] and the probabilistic iteration, entrance measure and complex comparison for the **quadratic** multiplet in [the #116 calculation][positive] and [its continuation][principal]. The key changes for the cubic are the choice of just one of the three R-polynomial coefficients, the sign of the odd-spin row on negative roots and a stopping argument at large cross ratios. Dropping the entire odd-spin row would give neither the crossing equation nor the claimed sign.

## Selecting the nonsingular combination

Here $z,w$ are independent cross ratios, $u=zw$, $v=(1-z)(1-w)$. Use $\delta S,\delta A,\delta T$ for the three interacting-minus-free functions in [dispersion (2)](dispersion.md), with the same normalization $u^{-5}$ multiplying an ordinary shifted block at independent roots. Put
$$
 f_0=\delta S-\delta T/6,\qquad f_1=(\delta T-\delta A)/2,\qquad
 f_2=(\delta T+\delta A)/2.
$$
The full difference for null polarizations is $u^3 s(f_0+\sigma f_1+\tau f_2)$ in the notation of [the vacuum input](vacuum.md). The exchange $u\leftrightarrow v$ fixes $f_1$ and interchanges $f_0,f_2$. Sending both roots to $z/(z-1),w/(w-1)$ on the Euclidean section interchanges $f_1,f_2$ with the factor fixed by $u^{-5}$. Specifically
$$
 f_1(z,w)=v^{-5} f_2(z/(z-1),w/(w-1)).
 \tag{2}
$$
Indeed the radial variables $y(z),y(w)$ change sign with opposite arguments. The plane exponents of the radial expansions
$$
 F_i(z,w)=u^{-5}\sum_{\alpha,\beta} b_{i,\alpha\beta}
                 y(z)^\alpha y(w)^\beta,\qquad
 i=S,A,T
$$
have $\alpha-\beta$ even in $S,T$, odd in $A$. The nonnegative coefficients are symmetric in $\alpha,\beta$, and $\alpha,\beta\ge4$ in $A,T$, $\alpha,\beta\ge3$ in $S$. The same facts hold in the free theory. They follow by resolving the positive ordinary block levels into plane weights, with the external pair centered in the symmetric frame. The two rows in $f_1$ are the only ones needed in its cut. In particular $u f_1$ stays bounded at $u=0$ at fixed interior value of the other root. A row including the singlet would in general have a higher pole.

With $X=(\sqrt v+\sqrt u)^2,\ Y=(\sqrt v-\sqrt u)^2$, set
$$
 h(X,Y)=-(X-Y)^2 f_1=-16uv f_1 .
$$
Use $X\ge1$, $Y<X$ real initially, choosing $\sqrt u=(\sqrt X-\sqrt Y)/2$, $\sqrt v=(\sqrt X+\sqrt Y)/2$ when $0\le Y<X$. For $Y>1$ the two negative roots use opposite arguments. For $Y<0$ use continuation through $Y=0$. The function is single-valued in $Y$ off $[X,\infty)$. To see this, the roots are
$$
  \frac{1-\sqrt X\sqrt Y\ \pm\sqrt{X-1}\sqrt{Y-1}}2 .
$$
For $\Re\sqrt Y\ge0$ their real parts are at most $1/2$, since $|\Re\sqrt{Y-1}|\le\Re\sqrt Y$. In the radial series factor each symmetric monomial pair into a power of $y(z)y(w)$ and a symmetric integer power sum of the roots in radial coordinates. The first product is nonzero except at $Y=X$ and has the logarithm from the Euclidean section. The root exchange at $Y=1$ is removable. The two choices of $\sqrt Y$ interchange $u,v$, so the symmetry of $f_1$ continues through the remaining seam from the Euclidean section. The coincident-root case follows by the same series or by a limit. This is the cut used in [the quadratic proof][positive].

At fixed $X$ the minimum exponents imply $h=O_X(1)$ at $Y=X$. For large complex $Y$ both roots are of order $|Y|^{1/2}$, with $1-|y|\gtrsim_X |Y|^{-1/4}$. The diagonal bound on $F_i$ near one in [dispersion](dispersion.md#bounds-for-the-contours) gives a majorant $O_N((1-|y|)^{-12})$ for the radial numerator. Hence $f_1=O_{N,X}(|Y|^{-2})$ and $h=O_{N,X}(1)$ at infinity. No uniform Regge intercept is being imposed.

## The sign of the jump

For $U>X\ge1$ set
$$
 \ell(T)=\operatorname{arcosh}\sqrt T,\qquad
 a_*=\tanh^2\frac{\ell(U)-\ell(X)}2,\qquad
 b_*=\tanh^2\frac{\ell(U)+\ell(X)}2,\qquad
 V=\frac4{(\sqrt U+\sqrt X)^2}.
$$
Use $a_*,b_*$ to avoid confusion with the color coefficients $a,b$. They are the negative real roots transformed by $z\mapsto z/(z-1)$, so $V=(1-a_*)(1-b_*)$. With $J_T=1,\ J_A=-1$, define
$$
 d(U,X)=\frac{8 V^3}{(a_* b_*)^4}
 \sum_{i=T,A}\sum_{\alpha,\beta}
   b_{i,\alpha\beta}
     [1-J_i\cos\pi(\alpha+\beta)]
      y(a_*)^\alpha y(b_*)^\beta\ \ge0 .
 \tag{3}
$$
The boundary equations are
$$
 h(U,X)=-16a_* b_* V^3 f_2(a_*,b_*),\qquad
 \Re h(X,U+i0)=h(U,X)+d(U,X).
 \tag{4}
$$
In the first equation opposite arguments on the negative roots give $J_i$, removing the minus sign on $A$ in $f_1$. On a bank of the cut they have equal arguments. For $X>1$ passage around $Y=X$ rotates the root vanishing quadratically there through a full turn and leaves the other root regular. This converts opposite signs to equal ones. For $X=1$ the two coincident roots turn together. Taking a real part now gives $\cos\pi(\alpha+\beta)$ in *both* rows. The difference from the physical determination has the sign in (3) after the overall minus in $h$. The free terms have exactly zero defect. The $V^3$ is the product of the $V^5$ transformation of $u^{-5}$ and the $V^{-2}$ from $uv$.

Cauchy integration of $h(X,Y)/\sqrt{X-Y}$, with the two circle contributions zero by the preceding estimates, gives
$$
 h(X,Y)=\int_0^\infty P_{X-Y}(s)
       [h(X+s,X)+d(X+s,X)]\,ds,\qquad
 P_l(s)=\frac{\sqrt l}{\pi\sqrt s(s+l)}.
 \tag{5}
$$
Indeed $1/\sqrt{X-U-i0}=i/\sqrt{U-X}$, so the jump of the quotient uses the real part in (4).

## The terminal term

We need two bounds at a single rank. Write $a_*=a', b_*=b'$ for the next estimates, where $0<a'\le b'<1$. By crossing $f_2(a',b')=f_0(1-a',1-b')$. For all three positive rows $u^2 F_i(z,w)$ is nondecreasing in each positive root, by the minimum exponents and monotonicity of $y(z)/z$. Comparing with the larger root and then with the diagonal bound gives
$$
 |h(U,X)|\le C_N V (a')^{-6}\qquad(U>X\ge1).
 \tag{6}
$$
Indeed $V^2 F_i(1-a',1-b')\le (1-a')^4 F_i(1-a',1-a')\le C_N (a')^{-6}$, also for the free terms.

In addition $h,d$ are bounded uniformly over these real $U,X$ at fixed rank. For $b'$ bounded away from one this follows by extracting the powers four. For $b'$ near one and $a'\le\delta$ with $\delta=1/4$, use
$$
 a' (F_T+F_A)(a',b')\le \delta(F_T+F_A)(\delta,b')
$$
and the free version. At fixed $\delta$, $F_T^0+F_A^0=O_N((1-b')^{-3})$. The free rational part has at most this pole by [Dolan–Osborn §3][DO]. For the fixed blocks subtracted in defining the rows, the exact $b_{j,\ell}$ there are $O(2^{-\ell}(1+\ell)^{9/2})$ by the central binomial estimate. This also applies with the finite spin shifts. In the four-dimensional divided-difference block formula the two roots stay apart, so no derivative is needed. The quadratic transformation in [the vacuum input](vacuum.md) bounds each shifted fixed-twist block by
$$
 C_\delta 2^\ell y(b')^\ell (1-y(b')^2)^{-1/2}
$$
using the fixed $\delta$ factor and the larger radial variable for the spin. Summing gives $O((1-y(b'))^{-6})=O((1-b')^{-3})$. The interacting-minus-free sum equals $2 f_2$, controlled at $\delta$ by (6). For $a'\ge\delta$ the same difference bound applies. The free sum there can also be bounded by $C_N V^{-3}$. Here is one way to check the latter uniformity at coalescing roots. With $r_i=y(a'),y(b')$ ordered as $r_1\le r_2$, set $d_i=1-r_i$. If $d_1\le 2d_2$, the diagonal bound at $b'$ suffices by positivity of the numerators, since $V\asymp d_1^2 d_2^2$. Otherwise $b'-a'\gtrsim d_1^2$, since $1-z=(1-y(z))^2/(1+y(z))^2$. The divided difference costs $O(d_1^{-2})$ and the fixed-parameter hypergeometric factor costs at most $O(d_1^{-1/2})$. The two products in the numerator are thus bounded after summing by $C_N d_1^{-5/2}d_2^{-6}$, less than $C_N' V^{-3}$. This proves boundedness in (4) and of the nonnegative source (3).

We do not need to infer uniform vanishing of $h$ from these estimates in the corner $a'\to0,b'\to1$. Instead start $X_0=X,\ s_0=X-Y$, and generate $s_i=s_{i-1}t_i$, $X_i=X_{i-1}+s_i$ for independent variables of density $P_1$. Almost surely $\log s_i$ has positive excursions larger than any fixed multiple of $\log i$ infinitely often, by the law of the iterated logarithm for the nondegenerate centered increments $\log t_i$ with exponential tails. In particular $X_i\to\infty$. Fix $0<\epsilon<1/12$. Infinitely often
$$
 s_i\ge X_i^{1-\epsilon}.
$$
Otherwise $X_{i-1}\ge X_i/2$ eventually, and $X_i^\epsilon-X_{i-1}^\epsilon$ is bounded by the mean value theorem, contradicting the excursions. On these steps $\ell(X_i)-\ell(X_{i-1})\ge s_i/(2X_i)$ by the derivative of $\ell$. Hence $a'\gtrsim X_i^{-2\epsilon}$ and $V\le4/X_i$. By (6) the terminal $h$ tends to zero along these steps.

Stop (5) at the first such step with $X_i\ge L$, initially also truncating the stopping time by a fixed integer. Pass through that integer limit and then $L\to\infty$ by bounded convergence for $h$ and monotone convergence for $d$. The resulting positive representation is
$$
 \boxed{\displaystyle h(X,Y)=\mathbb E\sum_{i\ge1} d(X_i,X_{i-1})\ \ge0 .}
 \tag{7}
$$
The same stopping proof is available for other rows with this sign, boundedness, and a power bound of the form (6).

## Projection to the Hermitian scalar

All Euclidean configurations have $X\ge1$. Equation (7) gives $f_1\le0$ there, and (2) followed by $u\leftrightarrow v$ gives $f_2,f_0\le0$ there as well. In addition $f_2,f_0\le0$ at independent real $0<z,w<1$ by (4) and crossing. Indeed any ordered $a',b'$ of that kind comes from some $U>X\ge1$.

To evaluate the actual polarization, in the polynomial for the stripped difference restore the three contractions
$$
 P=t_1\cdot t_2\,t_3\cdot t_4,\qquad
 Q=t_1\cdot t_3\,t_2\cdot t_4,\qquad
 W=t_1\cdot t_4\,t_2\cdot t_3 .
$$
Instead of dividing by $P$, the Ward polynomial becomes
$$
 \prod_{\xi=z,w}\left[P(1-\xi)+Q(\xi^2-\xi)+W\xi\right]
              (P f_0+Q f_1+W f_2).
$$
The only nonzero charge assignments have two chiral fields and two conjugates. Each choice of which contraction vanishes occurs twice with the other two equal to one, each with coefficient $1/4$. Thus exactly
$$
 \mathcal G_O-\mathcal G_O^0
 =\frac{u^3}{2}\left[
     u^2(f_1+f_2)+(f_0+f_2)+v^2(f_0+f_1)
                    \right] .
 \tag{8}
$$
This proves (1), with strict inequality if either positive row in (3) has any weight of nonzero phase defect. The assertion for complex charged four-point components with two charges of each sign follows separately for each of the three terms. Reinstating the same external normalization in both theories is essential.

[positive]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/2332fa7fc73b9b00d709e742b31339e074333890/research/n4-bounce-116-astra-20261211/work/positive.md
[principal]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/2332fa7fc73b9b00d709e742b31339e074333890/research/n4-bounce-116-astra-20261211/work/principal.md
[FvR]: https://arxiv.org/abs/2609.20924
[DO]: https://arxiv.org/abs/hep-th/0412335v4

## Rank dependence and a complex domain

Use $\mathcal S=\mathbb C\setminus(-\infty,0]$. Then $h(X,Y)$ has a holomorphic representative at
$$
 X\in\mathcal S,\qquad l=1-Y/X\in\mathcal S ,
$$
bounded by $C/c_N$ on each compact subset. In fact the constant has at most power growth in
$$
 1+|X|+|X|^{-1}+\sec(\arg X/2)+|l|+|l|^{-1}+\sec(\arg l/2).
 \tag{9}
$$
We spell out the use of [the #116 continuation][principal] to keep the angular parity and normalization clear.

First $h(1,0)=O(1/c_N)$ by [the diagonal evaluation](window.md#evaluating-the-correlation). For $B>1$ compare paths for $h(B,1)$ with paths for $h(B',1)$, $B'\ge B$, by sending each path coordinate $T$ to $1+\lambda(T-1)$ with $\lambda=(B'-1)/(B-1)$. Both $y(a'),y(b')$ increase, since both the sum and the difference of successive $\ell$ increase. The factor $V$ decreases by at most $\lambda$, and $y(z)/z$ increases, so (3) costs at most $\lambda^3$. Thus $h(B,1)\le\lambda^3 h(B',1)$. Integrate over $1\le\lambda\le2$ against the first transition density from $(1,0)$ to get
$$
 h(B,1)\le C\frac B{\sqrt{B-1}}\,c_N^{-1}.
$$

Use the dimensionless paths starting at one with first density $P_l$, followed by the usual real transitions. Evaluate a source at $(X u',X v')$ for entries $u'>v'\ge1$. By the algebraic comparison (4)–(5) in [the #116 continuation][principal], if
$$
 H_*=\sqrt{|X|/(1+|X|)}\cos(\arg X/2),\qquad
 B=64(1+|X|)H_*^{-2},
$$
then the modulus of the larger radial variable and the modulus of their product are bounded by the corresponding positive quantities at $(Bu',Bv')$. The product has a holomorphic logarithm. For clarity the square roots of the radial variables are $\tanh[(\ell(Xu')\pm\ell(Xv'))/4]$. Their product equals
$$
 \frac{X(u'-v')}{(\sqrt{Xu'}+\sqrt{Xv'})
 (\sqrt{1+\sqrt{Xu'}}+\sqrt{1+\sqrt{Xv'}})^2}.
$$
Extract $[y(a')y(b')]^4$ in (3). The remaining symmetric pair of powers uses an integer difference, even or odd. Both are single-valued on this comparison domain. Bounding the smaller exponent by the product comparison and the difference by the maximum comparison gives the same domination in either parity. The factor $(y(a')y(b')/(a'b'))^4$ has a uniform upper bound and the corresponding real factor a positive lower bound. The modulus ratio of the $V^3$ factors is $(B/|X|)^3$. Hence
$$
 |d(Xu',Xv')|\le C(B/|X|)^3 d(Bu',Bv').
$$
With $l'=1-1/B$ the first density is dominated by $\sec(\arg l/2)\max(\sqrt{|l|/l'},\sqrt{l'/|l|}) P_{l'}$. By (7) the sum of the integrals of the dominating sources is $h(B,1)$. Taking a common sufficiently large $B$ on any compact gives normal convergence and proves (9). No analytic continuation of the positive probability measure itself is necessary after the first increment.

As in [the principal-ratio argument][principal], this controls $f_1$ on the full product of two planes slit along $(-\infty,0]$ and $[1,\infty)$. Take $A=\sqrt z\sqrt w$, $B'=\sqrt{1-z}\sqrt{1-w}$ with principal roots. Then $A+B'$ has positive real part, seen by writing $z=\sin^2\phi,\ w=\sin^2\psi$ with real parts of the angles in $(0,\pi/2)$. The ratio $A/B'$ avoids the negative real ray and $l=4AB'/(A+B')^2$ belongs to $\mathcal S$. For $f_2$ one instead uses
$$
 \sqrt X=\frac{1+A}{B'},\qquad l=\frac{4 A}{(1+A)^2}
 \tag{10}
$$
where continued from the Euclidean section and $\Re\sqrt X>0$. Use the exchanged formula for $f_0$. All three formulas are regular in a complex neighborhood of every separated Euclidean pair and every pair $0<z,w<1$. This follows directly from positive $A,B'$ there, using local determinations when the original roots are on cuts. Equation (8) and Cauchy inequalities prove the compact $O(1/c_N)$ estimate with derivatives. The extra domain condition in (10) matters away from these configurations.

## A spin-sensitive identity

Define the projected threshold weight $p_{T,8}=4^{-8} b_{T,8}$ using the total diagonal weight in [dispersion (2)](dispersion.md). Only the $T$ scalar at shifted energy eight contributes. Put
$$
 I_k(t)=4^{1-k}
    \big[\mathrm B(t-k+1,2k-2)+\mathrm B(t-k+2,2k-2)\big],
\qquad
 K(x,y)=I_5(x)I_5(y)+I_4(x)I_5(y)+I_5(x)I_4(y).
$$
With $a,b$ the color coefficients of [vacuum (2)](vacuum.md#vacuum-input), the exact unexpanded sum rule is
$$
 \boxed{\displaystyle
 \sum_{i=T,A}\sum_{\alpha,\beta}
 b_{i,\alpha\beta}\frac{1-J_i\cos\pi(\alpha+\beta)}{2}\ K(\alpha,\beta)
   =\pi^2\left(\frac{12a+b}{10}-p_{T,8}\right).}
 \tag{11}
$$
Sum only over nonzero phase defects. In particular an exponent equal to four gives no open-integral term, since the other exponent then has the corresponding integer parity. Exact resonances are not interpreted by multiplying zero by a divergent beta integral. The threshold on the right is kept even if the interacting theory has no such state.

To prove it take $X=1$ in [the invariant entrance calculation][positive]. The corner value of $h$ is $8[(12a+b)/10-p_{T,8}]$ by (4) and [the free data](dispersion.md#normalization-of-the-positive-sum-rule). At fixed rank the corner has a limit from positive path coordinates since each radial series with powers four extracted is dominated by its value on a slightly larger compact set. In the same limit $d\to0$. Together with the boundedness above these are the hypotheses of the crossing-section argument, which gives
$$
 8[(12a+b)/10-p_{T,8}]=\frac2{\pi^2}
 \int_{x,s>0}\frac{d(1+x+s,1+x)}{s\sqrt{x(x+s)}}\,dx\,ds .
 \tag{12}
$$
Indeed the measure on the right without the source is invariant for the transition $(x,s)\mapsto(x+s,t)$ of density $P_s(t)$. Its restriction to $x<\epsilon\le x+s$ has mass one. Reversing paths started on this section counts every edge with $x\ge\epsilon$ with intensity equal to the same measure. The reverse path reaches the section almost surely by the centered random walk in inverse coordinates, as proved in [the #116 calculation][positive]. Conditioning (7) on the crossing edge and letting $\epsilon\downarrow0$ gives (12).

Use negative roots $-r,-s'$ with $r,s'>0$, $u'=rs'$, $v'=(1+r)(1+s')$. Then $x=(\sqrt{v'}-\sqrt{u'})^2-1$, $s=4\sqrt{u'v'}$, $\sqrt{x(x+s)}=|r-s'|$. The absolute Jacobian from $u',v'$ is $2(v'-u')/\sqrt{u'v'}$ and the map from $r,s'$ covers twice with Jacobian $|r-s'|$. As $d=s^2\operatorname{dDisc}_s f_1$, (12) reduces to the integral of $(1+r+s')\operatorname{dDisc}_s f_1(-r,-s')$ being the right side of (11). In the latter double discontinuity the ordinary radial factor is $(rs')^{-5}$ times the sum of the phase-weighted monomials on the left of (11), before integration. Substituting $r=4y/(1-y)^2$ gives $I_k(t)=\int_0^\infty r^{-k} y^t dr$. Nonnegativity justifies Tonelli. This proves (11).

The high-energy kernel is at least a constant times
$$
  (1+\max(\alpha,\beta))^{-6}(1+\min(\alpha,\beta))^{-8}.
$$
This quantifies suppression at large plane weight in the two indicated rows. It also bounds $p_{T,8}$ by its free value. The singlet estimate of [dispersion](dispersion.md) is still needed for the Hermitian vacuum pair. Neither identity controls the actual thermal one-point vector.
