# A quarter-root bound on half of the phase torus

Date: 2026-10-28. Eighth analytic batch. Status: an evaluated full-source upper-pressure theorem on a transverse phase set of measure one half, with a uniform regulated-arc bound. The derivation awaits independent review. No complete nonreal coherent-metric comparison or full transverse-torus estimate is asserted.

The complete signed index has zero added-one quadratic pressure on every shrinking quarter-root arc when the original electric product obeys the branch-free condition

\[
\boxed{\operatorname{Re}(e^{i\pi/4}uv)\ge0.}
\tag{1}
\]

Here \(x\) approaches \(i\), all three independent transverse moduli are any fixed \(t\le1/4\), and the physical relation \(q=xuv/p\) remains exact. Every individual phase of \(u,v,p\) allowed by (1) is retained. The scalar radius may approach one arbitrarily slowly. The conjugate theorem holds near \(-i\), with \(e^{-i\pi/4}\) in (1).

This domain contains open sets outside both previously controlled flavor and Schur tubes. It also contains an explicit open set where
\((|g_1|+\operatorname{Re}g_1)/2>1\), so it is not contained in the newer first-mode Gaussian integrability domain. The proof retains the complete odd source and all higher modes; it estimates the original signed index after no Gaussian-field restriction. It gives an upper rate, not a relative asymptotic or a nonvanishing theorem.

The root guide, full unit entry, current report, and the relevant physical phase and Gaussian notes were read. The [existing exact boundary sign formula](../work/scalar-phase-uniformity.md), equations (15)--(16), supplies the algebraic starting point. The new result is its explicit half-torus consequence, the regulator-uniform all-mode bound, and the separating physical example. The Markdown style skill was applied. A few fixed algebraic-point evaluations helped select the example; all final constants below have elementary exact certificates. No parameter scan or independent review was performed.

## Complete regulated statement

Let

\[
x=i e^{-\delta+i\eta},\qquad r=e^{-\delta},\qquad
|u|=|v|=|p|=t,\qquad 0<t\le\frac14,\qquad q=xuv/p,
\]
\[
\varepsilon=\delta+|\eta|\le\frac1{500},\qquad \delta>0,
\tag{2}
\]

and impose (1). Write the actual complete letter as

\[
f_m=x^m+g_m,
\qquad g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{3}
\]

Then the original normalized \(SU(N)\) index obeys

\[
\boxed{
|I_N(x,u,v,p)|
\le
\frac{2e^{16/3}}{N!\,r^{N(N-1)/2}(1-r)^N}
\exp\!\left(\frac{\varepsilon N^2}{30}\right).
}
\tag{4}
\]

In particular, if

\[
\delta_N\longrightarrow0,
\qquad \log(1/\delta_N)=o(N),
\qquad a_N\longrightarrow0,
\tag{5}
\]

then, through every integer rank,

\[
\boxed{
\sup_{\substack{|\eta|\le a_N\\
|u|=|v|=|p|=t\\
\operatorname{Re}(e^{i\pi/4}uv)\ge0}}
\frac1{N^2}\log(1+|I_N|)
\longrightarrow0.
}
\tag{6}
\]

The mild second condition in (5) only keeps the elementary scalar normalization cost subquadratic. Every slowly decreasing regulator, including \(\delta_N=1/\log(N+e)\), satisfies it. No relation between \(a_N\) and \(\delta_N\) is required. The bounds therefore apply to the eighth-batch arcs \(|\eta|\le\delta_N/4\), and also to wider shrinking arcs.

There is a fixed-width consequence. For any \(0<a\le1/1000\), the same domain on \(|\eta|\le a\) satisfies

\[
\boxed{
\limsup_N\sup
\frac1{N^2}\log(1+|I_N|)\le\frac a{30}
\le\frac1{30000}.
}
\tag{7}
\]

The supremum in (7) retains the same whole half-torus and the complete source. Its small positive cap is an actual full-index cap on this domain; it is not a conclusion about the transverse complement.

## Uniform first-mode margin

First set \(x=i\). Every balanced transverse tuple has a parametrization

\[
u=t e^{i(a+b)},\quad v=t e^{i(a-b)},\quad
p=t e^{i(a+\pi/4+c)},\quad
q=t e^{i(a+\pi/4-c)}.
\tag{8}
\]

Only the proof uses these angles. The stated domain (1) is independent of every choice of their branches. Put

\[
L=1+t^2,\quad M=1-t^2,\quad
\mathcal D=L\cos(a+\pi/4)-2t\cos c
-iM\sin(a+\pi/4).
\]

The physical sign identity gives

\[
\operatorname{Re}(f_1-1)
=-\frac{\sqrt2 M}{|\mathcal D|^2}
\left[
\frac L{\sqrt2}
-2t\cos b\sin(a+\pi/4)
+2t\cos c\sin a
\right].
\tag{9}
\]

Condition (1) says \(\cos(2a+\pi/4)\ge0\), or
\(|\sin(a+\pi/8)|\le1/\sqrt2\). The elementary identity

\[
|\sin(a+\pi/4)|+|\sin a|
=2\max\left\{
|\sin(a+\pi/8)|\cos(\pi/8),
|\cos(a+\pi/8)|\sin(\pi/8)
\right\}
\]

therefore implies

\[
|\sin(a+\pi/4)|+|\sin a|
\le\sqrt2\cos(\pi/8).
\tag{10}
\]

Here \(\tan(\pi/8)=\sqrt2-1<1/\sqrt2\) handles the second term in the maximum. The bracket in (9) is consequently at least

\[
\frac{1+t^2-4t\cos(\pi/8)}{\sqrt2}
\ge\frac{1+t^2-4t}{\sqrt2}
\ge\frac1{16\sqrt2}.
\tag{11}
\]

The last quadratic decreases on \(0\le t\le1/4\). Also
\(M\ge15/16\), and \(|\mathcal D|=|(1-p)(1-q)|\le(5/4)^2\). Thus

\[
\boxed{\operatorname{Re}(f_1(i)-1)\le-\frac3{125}.}
\tag{12}
\]

The bound is uniform on the closed half-torus, including its boundary.

Now fix \(u,v,p\), put \(w=uv/p\), and let \(x\) move in the closed unit disk. Direct differentiation of the complete physical letter gives

\[
\left|\frac{\partial f_1}{\partial x}\right|
=\left|\frac{(1-u)(1-v)(1-w)}{(1-p)(1-xw)^2}\right|
\le\left(\frac{1+t}{1-t}\right)^3
\le\frac{125}{27}<5.
\tag{13}
\]

Since \(|x-i|\le\varepsilon\), define the coefficient relative to the positive scalar radius by

\[
A_m=\operatorname{Re}g_m-r^m[1-\cos(m\arg x)]
=\operatorname{Re}f_m-r^m.
\tag{14}
\]

Equations (12)--(13) prove

\[
A_1\le-\frac3{125}+5\varepsilon+(1-r)
\le-\frac3{125}+6\varepsilon
\le-\frac3{250}<0.
\tag{15}
\]

This is the first-mode estimate used in (4). In particular, it is not an estimate of the mode's absolute activity.

## Every higher mode retained

The elementary complete-source bound is

\[
|h_m|\le H_m(t):=
\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\le8t^m,
\qquad |g_m|\le2H_m(t).
\tag{16}
\]

All four factors of
\(K_m=1-h_m\) have their arguments within \(\arcsin(t^m)\) of the positive real axis. Since \(4\arcsin(1/4)<\pi/2\),

\[
\operatorname{Re}K_m>0,
\qquad \operatorname{Re}h_m<1.
\tag{17}
\]

This remains true at the actual regulated \(q\), whose modulus is \(rt\le t\).

For every resonant mode \(4\mid m\), write \(h_m=a_m+ib_m\) and \(\omega=m\eta\). Equation (14) becomes exactly

\[
A_m=(1-r^m)a_m
+r^m(1-\cos\omega)(a_m-1)
+r^m\sin\omega\,b_m.
\tag{18}
\]

The middle term is nonpositive by (17). Hence, with \(A_m^+=\max(A_m,0)\),

\[
\sum_{4\mid m}\frac{A_m^+}{m}
\le\varepsilon\sum_{k\ge1}H_{4k}(t)
\le\frac{8t^4}{1-t^4}\varepsilon
\le\frac8{255}\varepsilon.
\tag{19}
\]

This sum includes all resonant modes and their full regulator dependence.

For the nonresonant modes put

\[
J=\left\lfloor\frac1{2\varepsilon}\right\rfloor.
\tag{20}
\]

If \(2\le m\le J\), then \(r^m\ge e^{-1/2}>1/2\) and \(|m\eta|\le1/2\). If \(m\) is odd, then
\(\cos(m\arg x)\le1/2\), so its negative scalar term in (14) has magnitude at least \(1/4\). Since such an \(m\) is at least three,
\(|g_m|\le16t^m\le1/4\), and \(A_m\le0\). If \(m\equiv2\pmod4\), then
\(\cos(m\arg x)\le-7/8\); its negative scalar term has magnitude at least \(15/16\), while

\[
|g_m|\le2H_2(1/4)=\frac{44}{75}<\frac{15}{16}.
\]

Thus every nonresonant mode through \(J\) is nonpositive, including mode one by (15).

For the complete remaining nonresonant tail, (14) and (16) give

\[
\sum_{\substack{m>J\\4\nmid m}}\frac{A_m^+}{m}
\le2\sum_{m>J}\frac{H_m(t)}m
\le\frac{16t^{J+1}}{(J+1)(1-t)}
\le\frac{128}{3}\varepsilon\,4^{-1/(2\varepsilon)}.
\tag{21}
\]

Combining (19)--(21),

\[
\boxed{
\sum_{m\ge1}\frac{A_m^+}{m}
\le\varepsilon\left[
\frac8{255}+\frac{128}{3}4^{-1/(2\varepsilon)}
\right]
<\frac{\varepsilon}{30}.
}
\tag{22}
\]

For the last elementary comparison, \(1/(2\varepsilon)\ge250>8\), and
\(8/255+128/(3\cdot4^8)=8/255+1/1536<1/30\). The finite split in (20) is solely an estimate; no physical mode is deleted.

## Strict gap at a fixed regulator

The same domain has a strict modewise real-part gap on a scalar arc proportional to the radial clearance. This is useful if a separate fixed-regulator trace limit is subsequently applied. For

\[
0<\delta\le\frac1{1000},\qquad |\eta|\le\frac\delta4,
\]

one has, uniformly on (1),

\[
\boxed{
\operatorname{Re}f_m\le1-c_\delta\quad(m\ge1),
\qquad
c_\delta=\min\left\{\frac3{250},
\frac{153}{1600}(1-e^{-4\delta})\right\}>0.
}
\tag{22a}
\]

The first mode follows from (15). For every mode the elementary modulus and argument estimates strengthen (17) to

\[
\operatorname{Re}K_m\ge
\left(\frac35\right)^2
\cos(4\arcsin(1/4))
=\frac{153}{800}.
\]

At a resonant mode \(4\mid m\), the imaginary part of \(K_m\) is at most \(H_m\le1/32\) in modulus. Since
\(r^m m\delta\le1-r^m\),

\[
\begin{aligned}
\operatorname{Re}[(1-x^m)K_m]
&\ge\frac{153}{800}(1-r^m)
-r^m m|\eta|H_m\\
&\ge\left(\frac{153}{800}-\frac1{128}\right)(1-r^m)
\ge\frac{153}{1600}(1-r^m).
\end{aligned}
\]

This proves (22a) on every resonant mode. If a nonresonant \(m\ge2\) obeys \(m\delta\le1/2\), then \(|m\eta|\le1/8\). For odd \(m\ge3\), (16) gives \(\operatorname{Re}f_m\le1/8+1/4=3/8\). For \(m\equiv2\pmod4\), its scalar real part is negative, and \(\operatorname{Re}f_m\le44/75\). Finally, if \(m\delta>1/2\), then \(m>500\), and

\[
|f_m|\le r^m+16t^m
<\frac23+\frac1{16}=\frac{35}{48}<\frac34.
\]

All these gaps exceed the stated \(c_\delta\). At each fixed \(\delta>0\), the complete sequence also has the uniform summable envelope
\(|f_m|\le e^{-m\delta}+16t^m\). Thus neither a hidden high-mode critical point nor a failure of complete-source summability obstructs a fixed-regulator trace-limit argument on this domain. Equation (22a) alone does not give a convergence rate as \(\delta\downarrow0\).

## Original Haar and singlet transfer

The integrand depends only on eigenvalue ratios, so normalized \(SU(N)\) and \(U(N)\) integration agree. The exact original expression is

\[
I_N=e^{-\sum_m f_m/m}
\int_{U(N)}\exp\left(\sum_{m\ge1}\frac{f_m}{m}|P_m(U)|^2\right)dU.
\tag{23}
\]

The complete singlet factor has modulus at most

\[
\left|e^{-\sum_m f_m/m}\right|
=|1-x|\,e^{-\operatorname{Re}\sum_mg_m/m}
\le2e^{16/3}.
\tag{24}
\]

Indeed (16) implies
\(\sum_m|g_m|/m\le16\log(1/(1-t))\le16/3\).

In the Weyl integral split \(\operatorname{Re}f_m=r^m+A_m\). For every relative eigenvalue \(|z|=1\),

\[
S_r(z)=\frac{|1-z|^2}{|1-rz|^2}\le\frac1r,
\qquad |1-rz|^2=(1-r)^2+r|1-z|^2.
\tag{25}
\]

The diagonal scalar factor is \((1-r)^{-N}\). The full Weyl density multiplied by the scalar exponential is therefore at most
\((1-r)^{-N}r^{-N(N-1)/2}/N!\). Since \(|P_m|\le N\), (22)--(25) prove (4).

Dropping the favorable \(N!\) in that bound gives the transparent finite-rank pressure estimate

\[
\frac1{N^2}\log(1+|I_N|)
\le\frac{\varepsilon}{30}+\frac\delta2
+\frac1N\log\frac1{1-e^{-\delta}}
+\frac{16/3+\log4}{N^2}.
\tag{26}
\]

This proves (6)--(7). It uses the complete signed index, with every physical source coefficient and the full adjoint subtraction still present. No comparison of a selected Gaussian saddle with the signed total is used.

## An open point beyond both earlier tube types

At \(t=1/4\), take

\[
x=i,\qquad
u=v=t e^{2\pi i/3},\qquad
p=q=t e^{-\pi i/12}.
\tag{27}
\]

The balance relation is exact. Moreover,

\[
\arg(uv)=-\frac{2\pi}{3}\pmod{2\pi},
\qquad
\arg(u/p)=\arg(v/p)=\arg(u/q)=\arg(v/q)
=\frac{3\pi}{4}\pmod{2\pi}.
\tag{28}
\]

Thus this point is outside the old flavor tube \(|\arg u+\arg v|_{\mathbb T}\le1/25\), the new Schur tube \(|\arg(u/p)|_{\mathbb T}\le1/25\), and every version obtained by \(u\leftrightarrow v\) or \(p\leftrightarrow q\). It is strictly inside (1), since

\[
\operatorname{Re}(e^{i\pi/4}uv)
=t^2\cos(5\pi/12)>0.
\tag{29}
\]

These strict separations persist on a nonempty open physical phase neighborhood and on the regulated family \(q=xuv/p\).

The point also lies beyond the scalar first-mode Gaussian budget. Here is an exact certificate. Set

\[
A=32-4\sqrt6-4\sqrt2+\sqrt3,
\quad B=4\sqrt6-4\sqrt2-1,
\quad C=A^2+B^2.
\]

Direct substitution into the complete physical source gives

\[
K_1=1-h_1=\frac{39-9i\sqrt3}{A+iB},
\]
\[
\operatorname{Re}g_1
=1+\frac{A(9\sqrt3-39)+B(39+9\sqrt3)}C,
\]
\[
\operatorname{Im}g_1
=-1+\frac{A(39+9\sqrt3)+B(39-9\sqrt3)}C.
\tag{30}
\]

The rational square-root enclosures

\[
1.414<\sqrt2<1.415,\qquad
1.732<\sqrt3<1.733,\qquad
2.449<\sqrt6<2.450
\]

follow by squaring their positive endpoints and imply
\(18.27<A<18.29\), \(3.13<B<3.15\), and
\(343.5898<C<344.4466\). Every decimal in this certificate denotes an exact terminating rational number. Thus

\[
A(39-9\sqrt3)-B(39+9\sqrt3)
<257.34504<\frac45(343.5898),
\]
\[
A(39+9\sqrt3)+B(39-9\sqrt3)
>1070.57415>3(344.4466).
\]

Equation (30) consequently yields

\[
\boxed{\operatorname{Re}g_1>\frac15,
\qquad \operatorname{Im}g_1>2,
\qquad
\frac{|g_1|+\operatorname{Re}g_1}{2}>\frac{11}{10}>1.}
\tag{31}
\]

The last inequality uses \(|g_1|\ge\operatorname{Im}g_1>2\). The odd source is therefore present at full physical size, and its failure of this Gaussian budget is strict on an open set. Nonetheless (4)--(7) bound the complete signed index there. This is why the half-torus estimate adds a phase domain beyond the Gaussian-integrable Schur neighborhood.

## Scope for the remaining Gaussian current

The phase set (1) has exactly one half of the Haar measure of the original three-dimensional transverse phase torus. It does not constrain a Gaussian field or replace the physical odd source by its even part. On any shrinking quarter-root arc it has zero full-index upper pressure; on the fixed arcs in (7) it has the stated small cap.

When the parent Gaussian decomposition has separately bounded its inner and outer field pieces, this full-index result may be transferred to the remaining field annulus by the exact difference of those three signed contributions. A direct pointwise coherent-field envelope is neither supplied nor needed for that subtraction. Its overlap with the earlier flavor, Schur, unit-root, or antipodal deletions must still be handled by the parent's common signed assembly.

The complementary half-torus remains open. This note does not evaluate the generic two-species \(x^2\) canonical coupling, assert eventual nonvanishing, or supply a full scalar-circle coefficient bound. Its new completed result is the broad physical phase deletion (6), including an open set outside both the prior tubes and the first-mode Gaussian integrability region.
