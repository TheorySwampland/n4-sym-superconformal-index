# Uniform higher-mode sector on the physical phase torus

Date: 2026-10-27. The exploration entry and the completed [full-cycle theorem](one-nome-full-cycle-limit-55.md) were read in full. This note proves a higher-mode sector and a geometric source bound on the entire phase torus, uniformly for \(1\le\theta\le13/10\), and retains stronger constants at the endpoint \(\theta=13/10\). It does not extend the full-cycle theorem across that torus or impose a stability claim on the first mode. The proof uses elementary inequalities and finite rational arithmetic; no phase scan or previous numerical run is used.

## Uniform interval claim

For \(1\le\theta\le13/10\), put \(P_\theta=e^{-\theta/17}\), \(Q_\theta=P_\theta^{50}\), and \(X_\theta=e^{-\theta}\). Use the balanced phase torus (2) with these moduli, allowing all four independent phases. The main uniform estimates are

\[
 \boxed{
 \begin{gathered}
 |\arg(1-f_m)|<\frac{303}{200}<\frac\pi2,\qquad
 |1-f_m|>\frac13,\qquad
 \operatorname{Re}(1-f_m)>\frac1{60}>\frac1{64},\\
 |f_m|\le15P_\theta^m\le15\left(\frac{19}{20}\right)^m,
 \qquad m\ge2.
 \end{gathered}}
\]

Thus \(\operatorname{Re}f_m<59/60\) for every higher mode, uniformly on this whole interval and torus. For all \(m\ge1\), the common bound is \(|f_m|\le150P_\theta^m\le150(19/20)^m\). The proof of the interval estimates appears below in (23)–(29). The following endpoint proof gives the stronger gap \(51/400\) and higher-mode decay constant \(10\) when \(\theta=13/10\).

## Stronger endpoint claim

Set

\[
 P=e^{-13/170},\qquad Q=P^{50},\qquad X=e^{-13/10},
 \qquad PQ=X^3.
 \tag{1}
\]

Let the four phases be arbitrary:

\[
 p=Pe^{i\alpha},\qquad x_j=Xe^{i\beta_j},\qquad
 q=Qe^{i(\beta_1+\beta_2+\beta_3-\alpha)},\qquad
 f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)}.
 \tag{2}
\]

Thus \(pq=x_1x_2x_3\), with no equality of the chiral phases assumed. Uniformly over this full four-dimensional phase torus,

\[
 \boxed{
 \left|\arg(1-f_m)\right|<\frac{63}{50},\qquad
 |1-f_m|>\frac{17}{40},\qquad
 \operatorname{Re}(1-f_m)>\frac{51}{400}>\frac18,
 \quad m\ge2.
 }
 \tag{3}
\]

Here the argument is principal. In particular,

\[
 \boxed{\operatorname{Re}f_m<\frac{349}{400}<\frac78
 \quad(m\ge2).}
 \tag{4}
\]

Every mode, including the first, satisfies the uniform geometric bound

\[
 \boxed{|f_m|\le104P^m\le104\left(\frac{93}{100}\right)^m,
 \qquad m\ge1.}
 \tag{5}
\]

For the higher modes, the stronger bound \(|f_m|\le10P^m\) holds for every \(m\ge2\).

## Elementary modulus bound

The following strict inequalities involve finite rational expressions only:

\[
 \begin{aligned}
 \sum_{j=0}^{2}\frac{(13/85)^j}{j!}&>\frac{1000}{859},\\
 \sum_{j=0}^{12}\frac{(13/5)^j}{j!}&>\frac{10000}{743},\\
 \sum_{j=0}^{16}\frac{(130/17)^j}{j!}&>2000.
 \end{aligned}
 \tag{6}
\]

They follow by clearing the positive denominators. Since each is a strict lower partial sum for the corresponding exponential,

\[
 P^2<\frac{859}{1000},\qquad
 X^2<\frac{743}{10000},\qquad
 Q^2<\frac1{2000}.
 \tag{7}
\]

For every \(m\ge2\), the triangle inequality and monotonicity of these moduli give

\[
 \begin{aligned}
 |1-f_m|
 &\ge\frac{(1-X^m)^3}{(1+P^m)(1+Q^m)}\\
 &\ge\frac{(1-X^2)^3}{(1+P^2)(1+Q^2)}\\
 &>\frac{(1-743/10000)^3}
 {(1+859/1000)(1+1/2000)}
 >\frac{17}{40}.
 \end{aligned}
 \tag{8}
\]

The last comparison is again an exact rational inequality. No independence of the five phases in the product is needed for this lower bound.

## Elementary angle bound

For \(|z|\le r<1\), the disk of radius \(r\) centered at one subtends angle \(2\arcsin r\) at the origin. Therefore

\[
 |\arg(1-z)|\le\arcsin r.
 \tag{9}
\]

Define the decreasing positive sequence

\[
 A_m=\arcsin(P^m)+\arcsin(Q^m)+3\arcsin(X^m).
 \tag{10}
\]

The alternating sine bounds, together with exact rational comparisons, give

\[
 \begin{aligned}
 \sin\frac{207}{200}
 &\ge\frac{207}{200}
 -\frac{(207/200)^3}{6}
 +\frac{(207/200)^5}{120}
 -\frac{(207/200)^7}{5040}
 >\frac{859}{1000},\\
 \sin\frac{149}{2000}
 &\ge\frac{149}{2000}
 -\frac{(149/2000)^3}{6}
 >\frac{743}{10000}.
 \end{aligned}
 \tag{11}
\]

Both displayed angles lie in \((0,\pi/2)\). Also, integrating the increasing derivative of \(\arcsin\) yields

\[
 \arcsin\frac1{2000}
 \le\frac1{\sqrt{2000^2-1}}
 <\frac1{1999}.
 \tag{12}
\]

Consequently, for every \(m\ge2\),

\[
 A_m\le A_2
 <\frac{207}{200}+3\frac{149}{2000}+\frac1{1999}
 <\frac{63}{50}<\frac\pi2.
 \tag{13}
\]

Apply (9) separately to the five factors in (2), adding the three numerator arguments and subtracting the two denominator arguments. Their resulting argument lies in \((-A_m,A_m)\subset(-\pi/2,\pi/2)\), so there is no ambiguity from reduction modulo \(2\pi\). This proves the first assertion in (3).

Finally, the alternating cosine bound gives the exact rational estimate

\[
 \cos\frac{63}{50}
 \ge1-\frac{(63/50)^2}{2}
 +\frac{(63/50)^4}{24}
 -\frac{(63/50)^6}{720}
 >\frac3{10}.
 \tag{14}
\]

Combining (8), (13), and (14),

\[
 \operatorname{Re}(1-f_m)
 =|1-f_m|\cos\arg(1-f_m)
 >\frac{17}{40}\frac3{10}
 =\frac{51}{400}.
 \tag{15}
\]

This proves (3)–(4). The phase relation defining \(q\) never weakens the argument bound; the proof holds for every phase allowed by balancing.

## Uniform geometric decay

Balancing gives the exact source decomposition

\[
 f_m=-\frac{p^m}{1-p^m}-\frac{q^m}{1-q^m}
 +\frac{\sum_jx_j^m-\sum_{j<k}(x_jx_k)^m}
 {(1-p^m)(1-q^m)}.
 \tag{16}
\]

The exponential inequality \(e^{13/170}>1+13/170>100/93\), and (7), imply

\[
 P<\frac{93}{100},\qquad Q<\frac1{40},\qquad X<P.
 \tag{17}
\]

In particular \(Q\le P\) and \(X^2<X<P\). Taking moduli in (16), for all \(m\ge1\), gives

\[
 \begin{aligned}
 |f_m|
 &\le\frac{P^m}{1-P^m}+\frac{Q^m}{1-Q^m}
 +\frac{3X^m+3X^{2m}}{(1-P^m)(1-Q^m)}\\
 &\le P^m\left[\frac1{1-P}+\frac1{1-Q}
 +\frac6{(1-P)(1-Q)}\right]\\
 &<P^m\left[\frac{100}{7}+\frac{40}{39}
 +\frac{24000}{273}\right]
 =\frac{28180}{273}P^m<104P^m.
 \end{aligned}
 \tag{18}
\]

This proves (5) uniformly on the entire phase torus.

For a smaller higher-mode constant, the elementary lower bound

\[
 P^2=e^{-13/85}>1-\frac{13}{85}=\frac{72}{85}>\frac45
 \tag{19}
\]

and (7) imply

\[
 \left(\frac XP\right)^2<\frac1{10},\qquad
 \left(\frac{X^2}P\right)^2<\frac1{100},\qquad
 \left(\frac QP\right)^2<\frac1{1000}.
 \tag{20}
\]

For \(m\ge2\), divide the first line of (18) by \(P^m\) and use the monotonicity of these ratios. This gives

\[
 \begin{aligned}
 \frac{|f_m|}{P^m}
 &\le\frac1{1-P^2}
 +\frac{(Q/P)^2}{1-Q^2}
 +\frac{3[(X/P)^2+(X^2/P)^2]}{(1-P^2)(1-Q^2)}\\
 &<\frac{1000}{141}+\frac2{1999}
 +\frac{660000}{281859}
 =\frac{2659282}{281859}<10.
 \end{aligned}
 \tag{21}
\]

Consequently the common higher-mode constants can be taken as

\[
 \boxed{\operatorname{Re}f_m\le\frac{349}{400},\qquad
 |f_m|\le10P^m\le10\left(\frac{93}{100}\right)^m,
 \qquad m\ge2.}
 \tag{22}
\]

Any use of these uniform estimates in a bath representation or a full-index estimate must still retain the first mode separately.

## Uniform interval proof

Now let \(1\le\theta\le13/10\), and write \(P=P_\theta\), \(Q=Q_\theta\), and \(X=X_\theta\) in this section. Each modulus decreases with \(\theta\). At the largest-modulus endpoint \(\theta=1\), the finite rational inequalities

\[
 \begin{gathered}
 \sum_{j=0}^{2}\frac{(2/17)^j}{j!}>\frac{100}{89},\qquad
 \sum_{j=0}^{7}\frac{2^j}{j!}>\frac{125}{17},\qquad
 \sum_{j=0}^{16}\frac{(100/17)^j}{j!}>\frac{1000}{3}
 \\
 \Longrightarrow\qquad
 P^2<\frac{89}{100},\qquad X^2<\frac{17}{125},\qquad
 Q^2<\frac3{1000}
 \quad(1\le\theta\le13/10)
 \end{gathered}
 \tag{23}
\]

follow by the same positive exponential partial-sum argument as (6). The alternating sine estimates give

\[
 \begin{aligned}
 \sin\frac{11}{10}
 &\ge\frac{11}{10}-\frac{(11/10)^3}{6}
 +\frac{(11/10)^5}{120}-\frac{(11/10)^7}{5040}
 >\frac{89}{100},\\
 \sin\frac{31}{10000}
 &\ge\frac{31}{10000}-\frac{(31/10000)^3}{6}
 >\frac3{1000},\\
 \sin\frac{273}{2000}
 &\ge\frac{273}{2000}-\frac{(273/2000)^3}{6}
 >\frac{17}{125}.
 \end{aligned}
 \tag{24}
\]

All three angles lie in \((0,\pi/2)\). Applying the same decreasing-angle and modulus argument as (8)–(13), for every \(m\ge2\),

\[
 \begin{aligned}
 |\arg(1-f_m)|
 &\le A_m\le A_2
 <\frac{11}{10}+\frac{31}{10000}+3\frac{273}{2000}
 =\frac{7563}{5000}<\frac{303}{200}<\frac\pi2,\\
 |1-f_m|
 &>\frac{(1-17/125)^3}{(1+89/100)(1+3/1000)}
 >\frac13.
 \end{aligned}
 \tag{25}
\]

There is again no argument-branch ambiguity. The exact rational cosine bound is

\[
 \begin{aligned}
 \cos\frac{303}{200}
 &\ge1-\frac{(303/200)^2}{2}
 +\frac{(303/200)^4}{24}
 -\frac{(303/200)^6}{720}
 >\frac1{20},\\
 \operatorname{Re}(1-f_m)&>\frac13\frac1{20}
 =\frac1{60}>\frac1{64}.
 \end{aligned}
 \tag{26}
\]

For the geometric decay, the smallest \(P^2\) on the interval is its value at \(\theta=13/10\), which exceeds \(4/5\) by (19). Therefore (23) gives

\[
 P^2>\frac45,\qquad
 \left(\frac XP\right)^2<\frac{17}{100},\qquad
 \left(\frac{X^2}P\right)^2<\frac3{125},\qquad
 \left(\frac QP\right)^2<\frac1{250}.
 \tag{27}
\]

For example, the three ratio bounds follow respectively from
\((17/125)/(4/5)=17/100\),
\((17/125)^2/(4/5)<3/125\), and
\((3/1000)/(4/5)<1/250\).
Substitution in the first line of (21) yields

\[
 \frac{|f_m|}{P^m}
 <\frac{100}{11}+\frac4{997}
 +\frac{58200}{10967}
 =\frac{157944}{10967}<15,
 \qquad m\ge2.
 \tag{28}
\]

Finally, \(e^{\theta/17}\ge e^{1/17}>1+1/17>20/19\), while (23) implies \(Q<1/16\). Hence \(P<19/20\), \(Q<1/16\), and the argument of (18) proves

\[
 \begin{aligned}
 |f_m|
 &<P^m\left[20+\frac{16}{15}+128\right]
 =\frac{2236}{15}P^m<150P^m
 \le150\left(\frac{19}{20}\right)^m,
 \qquad m\ge1.
 \end{aligned}
 \tag{29}
\]

All constants in (25)–(29) are uniform in \(\theta\) and every phase on the balanced torus. The stronger endpoint estimates (3), (5), and (22) remain available at \(\theta=13/10\).
