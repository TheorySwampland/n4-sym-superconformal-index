# Trace-norm floor for the actual finite inverse

Date: 2026-10-28. Ninth analytic batch addendum. Status: analytic obstruction to a trace-norm certificate for the actual completed kernel, awaiting review. The original signed pressure remains unresolved.

The finite source-twisted inverse constructed in [baxter-finite-inverse.md](baxter-finite-inverse.md) is trace class at every strict physical point. Its trace norm nevertheless has quadratic rate at least \(1/30\) on an explicit physical family at transverse radius \(1/4\). On the proposed anisotropic torus \(|p|=4/5\), its ordinary \(L^2\) Hilbert–Schmidt norm has the stronger floor \(8405/62658\). Both exceed the \(27/1000\) gravitational allowance. On both families, its actual signed trace has zero added-one pressure.

This is a statement about the actual completed inverse kernel on ordinary \(L^2(\mathbb T^N)\). No artificial positive alphabet is substituted into the kernel being normed. A unitary rotation of its output identifies its trace norm with that of an auxiliary positive-source kernel, whose complete trace can be bounded from below.

## Actual operator and physical family

Retain all definitions and the Macdonald-section source compression from [the finite inverse construction](baxter-finite-inverse.md). Include its measure factor in the ordinary integral kernel:

\[
\begin{aligned}
(\mathsf K_{N,H}F)(Z)
={}&\frac{c_0^N}{N!}\int_{\mathbb T^N}
\Delta_{p,x}(W)
\exp\left[\sum_{m\ge1}\frac{A_mH_m}{m}
p_m(Z)p_m(W^{-1})\right]\\
&\hspace{35mm}\times F(W)\,d^\times W,
\end{aligned}
\tag{1}
\]

where

\[
A_m=\frac{1-x^m}{1-p^m},\qquad
c_0=\frac{(p;p)_\infty}{(x;p)_\infty}.
\]

Its restriction to symmetric polynomials is
\(T_H^{[N]}\mathscr B_N^{-1}\), and its trace is the complete U-index. Thus

\[
I_N=\exp\left[-\sum_{m\ge1}\frac{f_m}{m}\right]
\operatorname{Tr}\mathsf K_{N,H}.
\tag{2}
\]

Choose the actual fugacities

\[
x=-r,\qquad p=u=v=-t,\qquad q=rt,\qquad
t=\frac14,\qquad 0<r<1.
\tag{3}
\]

The balancing relation is exact. Both ordinary Macdonald parameters \(p,x\) are negative real. In particular, \(A_m>0\), \(c_0>0\), and \(\Delta_{p,x}(W)\ge0\) on the unit torus.

The complete physical activities satisfy

\[
H_m=(-1)^m h_m,\qquad h_m=|H_m|>0.
\tag{4}
\]

For odd \(m\), their numerator is
\(-2t^m-t^{2m}-r^mt^m\); for even \(m\), it is
\((2-r^m)t^m-t^{2m}>0\). The denominator is \(1-r^mt^m>0\), proving (4) for every mode.

Define the unitary operator

\[
(\mathsf U_-F)(Z)=F(-Z)
\]

on ordinary \(L^2(\mathbb T^N)\). Since
\(p_m(-Z)=(-1)^mp_m(Z)\), the actual kernels obey the exact operator identity

\[
\boxed{
\mathsf K_{N,H}=\mathsf U_-\mathsf K_{N,h},
\qquad
\|\mathsf K_{N,H}\|_1
=\|\mathsf K_{N,h}\|_1
\ge\left|\operatorname{Tr}\mathsf K_{N,h}\right|.}
\tag{5}
\]

Here \(\|\cdot\|_1\) is the ordinary trace norm. Every operator in (5) is trace class by the finite-kernel construction: the activities \(h_m\) still decay geometrically in \(m\), even though \(h_1\) can exceed one. No unrestricted stable Fock trace is used.

## Complete positive trace

Put

\[
b_m=\frac{x^m-p^m}{1-p^m},\qquad
F_m^+=b_m+A_mh_m.
\tag{6}
\]

The diagonal-kernel identity gives

\[
\boxed{
Z_N^+:=\operatorname{Tr}\mathsf K_{N,h}
=\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{F_m^+}{m}
|\operatorname{Tr}U^m|^2\right]\,dU>0.}
\tag{7}
\]

The \(F_m^+\) are real. They need not all be nonnegative: positivity of the integrand in (7) follows from reality of the complete exponent. This distinction permits every mode to remain present in the following lower estimate.

The first mode is exactly

\[
F_1^+(r,t)
=\frac{t-r}{1+t}
+\frac{1+r}{1+t}\,
\frac{2t+t^2+rt}{1-rt}.
\tag{8}
\]

At \(t=1/4\),

\[
\boxed{
\lim_{r\uparrow1}F_1^+(r,1/4)
=-\frac35+\frac85\frac{13}{12}
=\frac{17}{15}.}
\tag{9}
\]

The full diagonal series costs only a subquadratic error. For fixed \(t<1\),
\[
h_m\le\frac{3+t}{1-t}t^m,\qquad
|A_m|\le\frac2{1-t},
\]

and \(b_m=x^m-A_mp^m\), so

\[
\sum_{m\ge1}\frac{|F_m^+|}{m}
\le-\log(1-r)+C_t
\tag{10}
\]

for a finite constant \(C_t\) independent of \(r,N\).

## Jensen lower bound with every mode retained

Use Weyl integration in (7), and change the product angular measure to independent variables with density

\[
w(\theta)=1+\cos\theta
\]

relative to \(d\theta/(2\pi)\). Its only positive Fourier moment is
\(\mu_1=1/2\). Hence

\[
\mathbb E|\operatorname{Tr}U^m|^2
=N+N(N-1)|\mu_m|^2,
\tag{11}
\]

while the complete logarithmic Vandermonde has mean

\[
\mathbb E\log\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2
=-\frac{N(N-1)}4.
\tag{12}
\]

The Fourier identity in (12) can be read in its Abel-regularized form and then integrated; the logarithmic singularity is integrable. Since \(w\le2\), the relative entropy of one angle is at most \(\log2\). Jensen's inequality therefore proves

\[
\boxed{
\log Z_N^+
\ge\frac{N(N-1)}4(F_1^+-1)
+N\sum_{m\ge1}\frac{F_m^+}{m}
-N\log2-\log N!.}
\tag{13}
\]

The second term retains all source modes, including negative ones. In particular, no one-mode replacement of the full index is made.

Take the legal scalar radius

\[
r_N=\exp[-1/\log(N+e)].
\tag{14}
\]

Equation (10) makes the diagonal term in (13) \(O(N\log\log(N+e))\), and \(\log N!=O(N\log N)\). Equations (5), (9), and (13) give

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\|\mathsf K_{N,H}\|_1
\ge\frac{17/15-1}{4}
=\frac1{30}
>\frac{27}{1000}.}
\tag{15}
\]

The SU multiplier in (2) has subquadratic logarithmic cost, so (15) also holds for the trace norm of the actual SU-normalized operator. The strict separation is
\(1/30-27/1000=19/3000\).

## The signed trace stays at zero pressure

The original index on (3) has a different bound because its degree signs remain present. Swap the two angular nomes, which is an exact symmetry of the letter, and take the positive real reference parameter

\[
s=q=rt.
\]

Since \(u=p=-t\) in the original variables, the source for this swapped reference simplifies exactly to

\[
\widetilde H_m
=\frac{u^m+v^m-(uv)^m-p^m}{1-p^m}
=v^m=(-t)^m.
\tag{16}
\]

The stable Macdonald metric with parameters \((s,-r)\) is positive. The already proved [negative-scalar rank bound](cohomological-assembly.md) gives

\[
0\le C_N(s,-r)\le\mathcal K_t\,\mathbf1,
\qquad
\mathcal K_t=2\frac{(-t;t)_\infty}{(t;t)_\infty},
\tag{17}
\]

uniformly in every rank and degree, because \(s=rt\le t\) and \(s\le r\). The complete source operator in (16) is diagonal by degree with trace norm

\[
\prod_{m\ge1}(1-t^m)^{-1}<\infty.
\]

Thus the completed signed trace in that reference is uniformly bounded. Its scalar and reference factors have logarithm \(O(\delta_N^{-1})=O(\log(N+e))\), using the complete scalar-product bound from the finite inverse note. The SU factor is also subquadratic. It follows that

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left(1+|\operatorname{Tr}\mathsf K_{N,H}|\right)
=
\lim_{N\to\infty}\frac1{N^2}
\log(1+|I_N|)
=0.}
\tag{18}
\]

The zero lower bound in these added-one expressions is automatic; no nonvanishing claim is needed.

## Anisotropic ordinary-\(L^2\) floor

The same ordinary realization has a norm floor on the anisotropic torus itself. Take

\[
x=-r,\qquad p=-P,\qquad u=v=-a,\qquad
q=\frac{ra^2}{P},\qquad
a=\frac14,\quad P=\frac45,
\tag{19}
\]

with the slow radius (14). Write \(h_r=|H_1|\). Then

\[
h_r\longrightarrow h=\frac{41}{59}<P,
\qquad
A_1\longrightarrow A=\frac{10}{9}.
\tag{20}
\]

The Hilbert–Schmidt norm squared is the integral of the squared modulus of the actual full kernel in (1), including its input density. Apply Jensen with two independent sets of angles. Give the \(Z\)-angles the uniform probability density on an arc of width \(2\epsilon\) about \(\pi\), so their first moment is \(-s_\epsilon\), with \(s_\epsilon=\sin\epsilon/\epsilon\). Give the \(W\)-angles density
\(1+2c\cos\theta\), where \(c=h/2<1/2\). Its only positive Fourier moment is \(c\) at mode one.

All higher source terms therefore have zero mean in the cross part of the squared kernel. Moreover \(b_m-1=-A_m\), so the complete input weight satisfies

\[
\mathbb E\log\Delta_{p,x}(W)
=-N(N-1)A_1c^2.
\]

The two density entropies are \(O_\epsilon(N)\). At these negative real parameters \(c_0\) and its reciprocal remain bounded as \(r\uparrow1\), and \(\log N!=O(N\log N)\). Jensen consequently gives

\[
\begin{aligned}
\liminf_N\frac1{N^2}\log\|\mathsf K_{N,H}\|_2
&\ge A(hc\,s_\epsilon-c^2).
\end{aligned}
\tag{21}
\]

Letting \(\epsilon\downarrow0\) proves the exact bound

\[
\boxed{
\liminf_N\frac1{N^2}\log\|\mathsf K_{N,H}\|_1
\ge
\liminf_N\frac1{N^2}\log\|\mathsf K_{N,H}\|_2
\ge\frac{Ah^2}{4}
=\frac{8405}{62658}
>\frac{27}{1000}.}
\tag{22}
\]

Every physical mode remains in this calculation; the auxiliary \(W\)-density, rather than a truncation of the source, makes their means vanish.

The signed trace at (19) still has zero pressure. Indeed \(p,x\) are real negative, so the stable Macdonald metric is positive and \(C_N\) is positive. The full-degree spectral bound in [the finite inverse note](baxter-finite-inverse.md) is therefore an operator-norm bound in that particular metric. It is polynomial on (14). Since \(|H_m|\le(41/59)^m\), the source has a rank-independent stable trace norm; the original reference and SU factors are subquadratic. This proves the same signed conclusion as (18).

Equation (22) concerns the specified ordinary \(L^2(\mathbb T^N)\) kernel realization. It is not a metric-independent lower bound: the positive Macdonald metric just used gives a different operator norm. Nor does the full-\(L^2\) Hilbert–Schmidt estimate automatically give the same bound after an additional projection of the input to the Hardy subspace. These distinctions are essential on this anisotropic family.

## Consequence

Equations (15) and (22) block a full-phase certificate obtained by bounding the ordinary trace norm of this actual completed finite inverse kernel by a rate below \(27/1000\), on the balanced or anisotropic torus respectively. The signed traces on both displayed physical families have zero pressure.

This result does not imply positive pressure for the original signed index, does not exclude a more informative bound retaining the unitary degree signs, and does not evaluate the complete corner-residue sum. The finite inverse construction remains valid; its trace must be estimated with more information than its trace norm.

No numerical experiment, additional row cutoff, independent review, or commit was used.
