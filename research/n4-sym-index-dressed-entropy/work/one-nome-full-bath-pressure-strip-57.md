# Full-bath pressure bound on an enlarged first-mode strip

Date: 2026-10-27. This note gives a new uniform higher-mode gap and an actual finite-rank bound for the complete physical index. On the original phase torus at \(1\le\theta\le13/10\),

\[
\boxed{\operatorname{Re}(1-f_m)>\frac1{15}\quad(m\ge2).}
\tag{1}
\]

At \(\theta=1\), the exceptional strip \(1<\operatorname{Re}f_1\le41/30\) has upper quadratic growth at most

\[
\boxed{p_*:=\frac{874621}{2916000}
=\frac3{10}-\frac{179}{2916000}<\frac3{10}.}
\tag{2}
\]

Thus the new [fixed interior gravitational witness](gravitational-canonical-pressure-57.md), whose rate is greater than \(3/10\), would force its necessary index growth into the smaller region \(\operatorname{Re}f_1>41/30\). This is a bound on the complete index and retains every higher mode. It does not determine the signed growth in that remaining region. A new explicit physical point below shows that a bound on total variation cannot give the required global conclusion.

For the universal fixed-window proposition, the independently certified optimized gravitational rate \(P_{\mathrm{grav}}(1)>0.30682646\) permits the further localization \(\operatorname{Re}f_1>11/8\), as derived below. This stronger cutoff uses the universal charge hypothesis; it does not follow from the single fixed witness alone.

The [finite rational calculation](one-nome-full-bath-pressure-strip-57.py) checks only the new elementary inequalities in this derivation. There is no phase scan or rerun of an earlier certificate. The exploration entry was read in full; this new argument awaits any separately commissioned review.

## Physical source and normalization

Use the full four-phase family

\[
\begin{gathered}
P=e^{-\theta/17},\quad Q=P^{50},\quad X=e^{-\theta},\quad PQ=X^3,\\
p=Pe^{i\alpha},\quad x_j=Xe^{i\beta_j},\quad
q=Qe^{i(\beta_1+\beta_2+\beta_3-\alpha)},\\
f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)},
\qquad 1\le\theta\le\frac{13}{10}.
\end{gathered}
\tag{3}
\]

The actual index is

\[
\mathcal I_N=\mathcal C^{-1}\mathbb E_{U(N)}
\exp\!\left(\sum_{m\ge1}\frac{f_m}{m}|P_m(U)|^2\right),
\quad P_m(U)=\operatorname{Tr}U^m,
\quad \mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m}.
\tag{4}
\]

The common-rotation invariance gives the same normalized SU integral. The [complete torus bath theorem](one-nome-phase-torus-stable-bath-56.md) proves the normalization and the uniform estimates

\[
|f_m|\le15(19/20)^m\quad(m\ge2),\qquad
|\mathcal C|^{-1}\le(1-e^{-1/17})^{-150}=:K_C.
\tag{5}
\]

No scalar singlet factor is omitted.

## Reciprocal-circle improvement of the bath gap

Fix any \(m\ge2\) and abbreviate

\[
u=p^m,\quad v=q^m,\quad A=\prod_{j=1}^3(1-x_j^m),
\quad r=P^m,\quad s=Q^m,\quad a=X^m.
\]

The elementary modulus bounds in the [torus sector proof](one-nome-torus-higher-mode-sector-56.md) give

\[
r<\frac{89}{100},\qquad a<\frac{17}{125},\qquad s<\frac3{1000}.
\tag{6}
\]

For \(|u|=r\), the reciprocal \((1-u)^{-1}\) lies on the circle with center \((1-r^2)^{-1}\) and radius \(r/(1-r^2)\). Consequently

\[
\operatorname{Re}\frac{A}{1-u}
\ge\frac{\operatorname{Re}A-r|A|}{1-r^2}.
\tag{7}
\]

Every factor of \(A\) has argument of modulus at most \(\arcsin a\), so

\[
\frac{\operatorname{Re}A}{|A|}
\ge\cos(3\arcsin a)
=\sqrt{1-a^2}(1-4a^2)
>c_*:=\frac{9907}{10000}\left(1-4\left(\frac{17}{125}\right)^2\right).
\tag{8}
\]

Here \((9907/10000)^2<1-(17/125)^2\). The arguments in (8) lie within \((-\pi/2,\pi/2)\), and both factors in its final expression decrease with \(a\) in the range used. Splitting \((1-v)^{-1}=1+v/(1-v)\) now yields

\[
\operatorname{Re}\frac{A}{(1-u)(1-v)}
\ge |A|\left[\frac{c_*-r}{1-r^2}
-\frac{s}{(1-r)(1-s)}\right].
\tag{9}
\]

For \(0<c_*<1\), the first term in brackets decreases with \(r\), because its derivative has numerator

\[
-1-r^2+2c_*r=-(r-c_*)^2-(1-c_*^2)<0.
\]

The subtracted term increases with both \(r\) and \(s\). Since \(|A|\ge(1-a)^3\), (6)–(9) and the positivity of the resulting bracket prove

\[
\begin{aligned}
\operatorname{Re}(1-f_m)
&>\left(\frac{108}{125}\right)^3
\left[\frac{c_*-89/100}{1-(89/100)^2}
-\frac{3/1000}{(11/100)(997/1000)}\right]\\
&=\frac{157841906648256}{2342803955078125}
>\frac1{15}.
\end{aligned}
\tag{10}
\]

The margin in the final inequality is the positive rational number \(4964928929143/7028411865234375\). This argument allows all original phases independently subject to (3); it imposes no equality on the three chiral phases.

## Finite-rank nonlinear pressure bound

Write

\[
g=\operatorname{Re}f_1>1,\qquad t=g-1,
\qquad a_m=\max(\operatorname{Re}f_m,0),\qquad
D_\omega=\sum_{m\ge2}a_m.
\tag{11}
\]

More generally suppose that \(a_m\le1-\delta\) for \(m\ge2\), with \(0<\delta\le1\). Here we may take \(\delta=1/15\). Absolute summability gives

\[
D_\omega\le15\sum_{m\ge2}(19/20)^m=\frac{1083}{4}.
\tag{12}
\]

The nonlinear energy argument of [batch 42](one-nome-first-trace-nonlinear-tail-42.md), used on the actual eigenvalue density, gives an explicit bound at every \(N\ge2\). Its short specialization here also appears in the [uniform ray and pressure reduction](one-nome-uniform-first-mode-ray-and-pressure-57.md). Set \(r_N=1-1/N\), let \(\rho_m=P_m/N\), and Poisson-smooth the empirical measure to \(\nu_m=r_N^{m/2}\rho_m\). The logarithm of the probability Haar eigenvalue density is at most

\[
-N^2E(\nu)+\frac{3N}{2},\qquad
E(\nu)=\sum_{m\ge1}\frac{|\nu_m|^2}{m}.
\tag{13}
\]

For every positive source coefficient, replacing \(\rho_m\) by \(\nu_m\) loses at most \(N\) times that coefficient: indeed \(|\rho_m|\le1\) and \(1-r_N^m\le m/N\). Thus the complete real source is bounded by

\[
N^2\left(g|\nu_1|^2+\sum_{m\ge2}\frac{a_m}{m}|\nu_m|^2\right)
+N(g+D_\omega).
\tag{14}
\]

The exact minimum circle energy at first moment \(x=|\nu_1|\) is

\[
E(\nu)\ge J(x),\qquad
J(x)=\begin{cases}
x^2,&0\le x\le1/2,\\
\displaystyle\frac14-\frac12\log\bigl(2(1-x)\bigr),&1/2\le x<1.
\end{cases}
\tag{15}
\]

The explicit equilibrium measure and its Euler inequality are proved in the cited batch-42 note. Equations (13)–(15) imply

\[
\boxed{
|\mathcal I_N|
\le |\mathcal C|^{-1}
\exp\!\left\{N^2F_\delta(t)
+N\left(\frac32+g+D_\omega\right)\right\},
\qquad N\ge2,
}
\tag{16}
\]

where the elementary maximum has the closed form

\[
\begin{aligned}
F_\delta(t)
&=\sup_{0\le x<1}\bigl[(t+\delta)x^2-\delta J(x)\bigr]\\
&=\frac{t+\sqrt{t(t+\delta)}}2
+\frac\delta2\log\left(1-\sqrt{\frac{t}{t+\delta}}\right),
\qquad t>0.
\end{aligned}
\tag{17}
\]

The maximizing moment is \(x_*=(1+\sqrt{t/(t+\delta)})/2>1/2\). The variational form makes \(F_\delta\) increasing in \(t\). Although (16) discards some source signs to obtain an upper bound, it bounds the original signed integral with its entire physical bath; it is not a truncated model.

## Enlarged strip and necessary growth localization

For \(\delta=1/15\) and \(t=11/30\),

\[
F_{1/15}(11/30)
=\frac{11+\sqrt{143}}{60}
+\frac1{30}\log\left(1-\sqrt{\frac{11}{13}}\right).
\tag{18}
\]

Use \(\sqrt{143}<299/25\), \(\sqrt{11/13}>11/12\), and the positive atanh series

\[
\begin{aligned}
\log12=\log3+2\log2
&>2\left(\frac12+\frac1{24}+\frac1{160}\right)
+4\left(\frac13+\frac1{81}+\frac1{1215}\right)\\
&=\frac{48247}{19440}>\frac{62}{25}.
\end{aligned}
\tag{19}
\]

Substitution proves \(F_{1/15}(11/30)<p_*\), with \(p_*\) from (2). Combining monotonicity, (12), and (16), uniformly over the entire strip and \(1\le\theta\le13/10\), gives

\[
\boxed{
\sup_{1<\operatorname{Re}f_1\le41/30}|\mathcal I_N|
\le K_C\exp(p_*N^2+274N),\qquad N\ge2.
}
\tag{20}
\]

Now restrict to \(\theta=1\), use normalized Haar phase measure, and let

\[
E=\{\operatorname{Re}f_1>1\},\qquad
E_*=\{\operatorname{Re}f_1>41/30\}.
\tag{21}
\]

The stable complement of \(E\) already obeys the uniform \(O(N^2)\) bound of batch 56. If the original fixed-window equality holds at the strictly interior charge supplied by the [new gravitational witness](gravitational-canonical-pressure-57.md), that witness requires

\[
\liminf_{N\to\infty}N^{-2}\log\|\mathcal I_N\|_{L^2(E)}
\ge\eta_{57}>3/10.
\tag{22}
\]

The triangle inequality for the two disjoint pieces of \(E\), together with (20) and \(p_*<3/10<\eta_{57}\), forces the sharper necessary condition

\[
\boxed{
\liminf_{N\to\infty}N^{-2}\log\|\mathcal I_N\|_{L^2(E_*)}
\ge\eta_{57}.
}
\tag{23}
\]

The same localization follows for any independently proved lower rate strictly greater than \(p_*\). This argument gives a necessary region for growth, not a lower bound for the actual index in that region without the fixed-window hypothesis.

## Additional localization under the universal charge hypothesis

The [optimized gravitational calculation](gravitational-canonical-pressure-57.md) proves \(P_{\mathrm{grav}}(1)>0.30682646\). Requiring the original window equality at every fixed normalized charge gives the stronger necessary lower rate \(P_{\mathrm{grav}}(1)\): take the individual fixed-charge lower bounds first, then their supremum. No charge moving with rank is required for that implication.

The same actual full-bath bound removes a slightly wider strip. At \(t=3/8\),

\[
F_{1/15}(3/8)
=\frac{15+\sqrt{265}}{80}
+\frac1{30}\log\left(1-\sqrt{\frac{45}{53}}\right).
\tag{23a}
\]

Use \(\sqrt{265}<16279/1000\), \(\sqrt{45/53}>921/1000\), and

\[
\log\frac{1000}{79}
=\log12+\log\frac{250}{237}
>\frac{48247}{19440}+\frac{26}{487},
\]

where the final term is the first positive atanh term for \(\log(250/237)\). Consequently

\[
F_{1/15}(3/8)
<p_{**}:=\frac{8704591517}{28401840000}
<0.306480<0.30682646<P_{\mathrm{grav}}(1).
\tag{23b}
\]

Uniformly on \(1<\operatorname{Re}f_1\le11/8\), (16) is therefore at most \(K_C\exp(p_{**}N^2+274N)\). Repeating the disjoint-region argument proves the following necessary condition for the universal window proposition:

\[
\boxed{
\liminf_{N\to\infty}N^{-2}
\log\|\mathcal I_N\|_{L^2(\{\operatorname{Re}f_1>11/8\})}
\ge P_{\mathrm{grav}}(1)>0.30682646.
}
\tag{23c}
\]

This is a distinct implication from (23), which uses only the one fixed interior witness and has the smaller rate \(\eta_{57}\).

## Explicit obstruction to an absolute-value completion

A physical point at the new scale \(\theta=1\) is

\[
\alpha=-\pi/6,\qquad\beta_1=\beta_2=\beta_3=\pi/2,
\qquad q=Qe^{5\pi i/3}.
\tag{24}
\]

It satisfies the original balancing condition. Write

\[
\begin{gathered}
A=(1-iX)^3=a-ib,\quad a=1-3X^2,\quad b=3X-X^3,\\
D=(1-p)(1-q)=d_R+id_I,\\
d_R=1-\frac{\sqrt3 P}{2}-\frac Q2,
\qquad d_I=\frac P2+\frac{\sqrt3 Q}{2}-X^3.
\end{gathered}
\tag{25}
\]

Elementary exponential bounds give

\[
\frac{47}{50}<P<\frac{19}{20},\quad
\frac9{25}<X<\frac{37}{100},\quad
\frac1{20}<Q<\frac3{50},\quad
\frac{173}{100}<\sqrt3<\frac{87}{50}.
\tag{26}
\]

For completeness, \(e<11/4\) follows by bounding the tail after degree three by \(5/96\), and the positive degree-five exponential sum gives \(e>100/37\). Also \(1+1/17<e^{1/17}<17/16\). For \(Q\), a degree-eight positive sum proves \(e^{50/17}>50/3\), whereas \(e^{50/17}=e^3/e^{1/17}<(11/4)^3(17/18)<20\). These are the rational comparisons recorded in the script.

Define the rational bounds

\[
\begin{gathered}
a_+=1-3(9/25)^2,\qquad b_-=3(9/25)-(37/100)^3,\\
d_{R,+}=1-\frac{(173/100)(47/50)}2-\frac1{40},\\
d_{I,-}=\frac{47}{100}+\frac{(173/100)(1/20)}2-(37/100)^3,\\
d_{I,+}=\frac{19}{40}+\frac{(87/50)(3/50)}2-(9/25)^3.
\end{gathered}
\]

All relevant components are positive, and direct rational arithmetic gives

\[
a_+d_{R,+}-b_-d_{I,-}
+\frac75\left(d_{R,+}^2+d_{I,+}^2\right)<0.
\tag{27}
\]

Therefore \(\operatorname{Re}(A/D)<-7/5\), so at this genuine physical point

\[
\boxed{\operatorname{Re}f_1>\frac{12}{5}.}
\tag{28}
\]

For any source with absolutely summable \(f_m/m\), the positive density \((1+2u\cos\vartheta)/(2\pi)\), \(0<u<1/2\), has first moment \(u\) and every higher moment zero. Its complete real action minus Haar energy is \((g-1)u^2\). The quantile-neighborhood lower bound proved in batch 42 consequently applies to this new point and yields

\[
\liminf_{N\to\infty}N^{-2}
\log\left[|\mathcal C|^{-1}
\mathbb E\exp\left(\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}|P_m|^2\right)\right]
\ge\frac{g-1}{4}>\frac7{20}.
\tag{29}
\]

The strict inequality persists in a phase neighborhood by continuity. This is total-variation growth, not signed-index growth. It explains why a global bound below the new gravitational rate near \(0.3005\) must use cancellation. The uniform contour reduction in the companion note retains that signed information in its explicit macroscopic auxiliary tail; that tail remains uncontrolled at the required quadratic rate.
