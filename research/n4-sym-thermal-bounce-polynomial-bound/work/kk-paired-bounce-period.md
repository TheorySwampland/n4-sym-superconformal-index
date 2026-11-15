# Paired bounce period at the frequency wall

## Result and transport qualification

The two continuations of the future-bounce turning contour have classical actions

\[
\boxed{
\mathcal A_+(s)=\mathcal A_0+D(s),\qquad
\mathcal A_-(s)=\mathcal A_0+iD(s),\qquad
\mathcal A_0=\frac\pi2(1+i),
}
\tag{1}
\]

at the canonical wall $\arg\Omega=\pi/4$, $k/\Omega=-is$, $s>0$, in horizon units. The second equality requires a definite clockwise complex-horizon loop. Omitting that loop gives the other bounce baseline, not the continuation whose two turning contours coalesce to $\mathcal A_0$.

The positive real gap is

\[
D(s)=2\ell\int_0^s\frac{t^{1/2}}{(1+t^2)^{1/4}}dt,
\qquad
\ell=\int_1^\infty\frac{du}{\sqrt{u^4-1}}.
\tag{2}
\]

Its exact hypergeometric form, large-$s$ behavior, lower bound and coupled near-wall continuation are given in [kk-canonical-action-gap.md](kk-canonical-action-gap.md). The purpose here is to fix the second period and its horizon-loop homology.

Consequently both classical exponential ratios have the same strict suppression at the wall:

\[
\left|e^{i\Omega(\mathcal A_\pm-\mathcal A_0)}\right|
=e^{-|\Omega|D(s)/\sqrt2}.
\tag{3}
\]

These statements identify actual continued relative-contour classes and their periods. They do not yet identify a uniform asymptotic formula for the extracted one-bounce connection coefficient. The exact ordered-transport issue is isolated in [kk-wall-stokes-transport.md](kk-wall-stokes-transport.md): the known source-chamber retarded ratio depends on one continued Voros symbol, rather than a literal sum of both boundary-turning symbols. Its mutation and boundary normalization must produce the pair before (3) becomes a bound for that coefficient.

## Spectral differential and sheet

Write

\[
f(r)=1-r^{-4},\qquad F(r)=r^2-r^{-2},\qquad
a=\left(\frac{s^2}{1+s^2}\right)^{1/4}\in(0,1).
\]

The principal WKB differential is

\[
\lambda_s
=\frac{\sqrt{1+s^2f(r)}}{F(r)}dr
=\frac{Y_s(r)}{r^4-1}dr,
\qquad
Y_s(r)^2=(1+s^2)r^4-s^2.
\tag{4}
\]

Choose $Y_s(r)>0$ for real $r>a$ and continue from infinity through the fourth quadrant. The four turning points are $a,ia,-a,-ia$. On this transported sheet,

\[
Y_s(-ir)=-Y_s(r),\qquad
(-i)^*\lambda_s=i\lambda_s.
\tag{5}
\]

The minus sign in the first identity is fixed by the asymptotic normalization $Y_s(r)\sim\sqrt{1+s^2}\,r^2$. Replacing it by the principal square root separately at the rotated point would reverse the horizon residue.

At every horizon $h^4=1$, the inherited factor $\sqrt{1+s^2f(h)}$ equals $+1$, so

\[
\operatorname{Res}_{r=h}\lambda_s=\frac1{4h}.
\tag{6}
\]

In particular the residue at $h=-i$ is $i/4$, independent of $s$. Equivalently, in $q=r^2$ the transported polynomial numerator at $q=-1$ is $-1$, while the transported $\sqrt q$ is $-i$.

## Two doubled turning contours

Let $P_+(s)$ run from $r=a$ to positive real infinity, passing below the physical horizon $r=1$. Define the doubled turning action

\[
\mathcal A_+(s)=2\int_{P_+(s)}\lambda_s.
\tag{7}
\]

The factor two is the usual boundary-to-turning-point lift and return on the other WKB sheet. The below-horizon indentation fixes the future-bounce branch. At $s=0$ its value is $\mathcal A_0=\pi(1+i)/2$, as in [bounce-contour.md](bounce-contour.md).

Rotate $P_+$ by $r\mapsto-ir$. It runs from $-ia$ to negative imaginary infinity and passes **left** of $r=-i$. The same large-radius fourth-quadrant arc connects its endpoint to positive infinity with vanishing integral as the radius grows. Equation (5) gives its doubled action $i\mathcal A_+(s)$.

The inherited outer fourth-quadrant contour instead passes **right** of $r=-i$. Denote that contour from $-ia$ to the same asymptotic boundary by $P_-(s)$. The right-detour contour minus the rotated left-detour contour is a clockwise loop around $-i$. Using (6),

\[
2\int_{P_- -(-iP_+)}\lambda_s
=2(-2\pi i)\frac{i}{4}=\pi.
\tag{8}
\]

Therefore the exact period relation is

\[
\boxed{\mathcal A_-(s)=i\mathcal A_+(s)+\pi.}
\tag{9}
\]

Since $i\mathcal A_0+\pi=\mathcal A_0$, the two contours belong to the same future-bounce baseline as $s\to0$. Their gap relation in (1) follows immediately. For any finite $s>0$, no turning point collides with a horizon, so the relative classes continue without a new finite-modulus crossing. The limiting approach $s\to\infty$ is a separate coalescing-endpoint limit.

The identity also extends analytically to complex $s$ in a neighboring sector, with the turning root and both contours transported together. It follows from the algebraic rotation and the constant residue, not from a new choice of square-root branch at each parameter value.

## Positive-turn gap

Differentiating (7) introduces no turning-endpoint term because its numerator vanishes at $r=a$. The pole contribution is $s$ independent. Thus

\[
\mathcal A_+'(s)
=2s\int_a^\infty
\frac{dr}{r^2\sqrt{1+s^2f(r)}}
=\frac{2s}{\sqrt{1+s^2}}
\int_a^\infty\frac{dr}{\sqrt{r^4-a^4}}.
\]

Rescaling $r=au$ gives

\[
\mathcal A_+'(s)=2\ell\frac{s^{1/2}}{(1+s^2)^{1/4}}.
\tag{10}
\]

Integrating from zero proves (2). The classical branch difference therefore has a positive gap for every finite $s>0$; the rotated gap is exactly $iD(s)$.

## Check against the inherited core pair

Let $\Omega=We^{i\pi/4}$, $W>0$. Then

\[
\kappa=\frac{k}{\Omega^{1/3}}
=e^{-i\pi/3}sW^{2/3},\qquad
\kappa^{3/2}=-is^{3/2}W.
\]

Writing $A=\Gamma(1/4)^2/(6\sqrt\pi)$, equation (2) has

\[
D(s)=\frac{4\ell}{3}s^{3/2}+O(s^{7/2})
=\sqrt2A\,s^{3/2}+O(s^{7/2}).
\tag{11}
\]

The two exponential gaps then approach

\[
\begin{aligned}
i\Omega D(s)&=A(-1+i)Ws^{3/2}+O(Ws^{7/2}),\\
i\Omega\,iD(s)&=A(-1-i)Ws^{3/2}+O(Ws^{7/2}).
\end{aligned}
\tag{12}
\]

These are respectively the two determinant exponents $A(-1-i)\kappa^{3/2}$ and $A(1-i)\kappa^{3/2}$ of the inherited core multiplier, as established in [kk-core-decay-sector.md](kk-core-decay-sector.md). Thus the period relation carries both core contributions into finite $k/\Omega$, with their phases fixed. It is more information than a real geodesic estimate, but still does not fix the exact global coefficient multiplying those periods.

## Source label and remaining ordered transport

Under the clockwise continuation of the source momentum ratio $v\to-is$, its turning labels become

\[
\text{source }B:\ r_B=+a,
\qquad
\text{source }A:\ r_A=-ia.
\tag{13}
\]

Their root transport and the published connection matrix are derived in the linked wall-transport note. In particular, the positive-turn action in (7) belongs to source $B$ under that labeling. Relabeling it as source $A$ would change the interpretation of the final lower-triangular crossing.

The one-bounce extraction needs the continued lower-to-upper coefficient of the full boundary-normalized transport matrix, together with the boundary resonance convention. In the known real-$v$ chamber the relevant ratio contains only $\mathcal X_A^{-1}$; the $B$ contribution inside the horizon spiral cancels from that ratio. Therefore equations (1)–(3) cannot be promoted by replacing that symbol with $e^{i\Omega\mathcal A_+}+e^{i\Omega\mathcal A_-}$ without deriving the necessary Stokes mutation and its normalization.

## Elementary charge and a neutral period

The singularity-to-turning periods can be evaluated in terms of the same gap. Set

\[
J(s)=\int_0^a
\frac{\sqrt{s^2-(1+s^2)r^4}}{1-r^4}\,dr.
\]

Its endpoint integrand vanishes. Differentiating and rescaling $r=au$ gives

\[
J'(s)=a\int_0^1\frac{du}{\sqrt{1-u^4}}=\ell a,
\qquad J(0)=0,
\]

and hence $2J(s)=D(s)$. With the inherited sheets and orientations, the corresponding doubled optical periods are signed copies of $D$ and $iD$. The signs are essential: the difference of the two boundary-turning relative classes is the compact turning-pair period

\[
\mathcal A_--\mathcal A_+=(i-1)D.
\tag{14}
\]

At the wall this particular exponential has unit modulus,

\[
\left|e^{i\Omega(\mathcal A_--\mathcal A_+)}\right|=1,
\qquad \arg\Omega=\pi/4.
\tag{15}
\]

Thus a statement that every relevant cycle weight is small requires a genuine chamber restriction. The full period lattice contains this neutral weight even though the two individual future-bounce ratios are small. The turning-pair cycle is anti-Stokes at the wall: its exponent is purely imaginary. It is therefore not itself a finite-saddle Stokes alignment there, whose exponent would have to be real. This distinction may exclude it from a particular mutation list, but that list must be established rather than inferred from positivity of $D$.

For the two boundary-turning actions, let $a_0=\pi/2$. Their candidate Stokes phase alignments, obtained from $i\Omega\mathcal A_\pm\in\mathbb R$, occur at

\[
\vartheta_+=\frac\pi2-arctan\frac{a_0}{a_0+D}
\in(\pi/4,\pi/2),\qquad
\vartheta_- =\arctan\frac{a_0}{a_0+D}
\in(0,\pi/4).
\tag{16}
\]

They approach the same $\pi/4$ wall as $s\to0$, while remaining on opposite sides for every finite $s>0$. These are necessary phase-alignment conditions, not a proof that every corresponding saddle trajectory exists. They show why the coalescing core limit needs care and why a classification restricted to the two elementary boundary periods does not encounter another such alignment at the fixed wall. Winding cycles and the actual mutation sequence are still separate.

A useful next criterion is a lateral, boundary-normalized expression for the extracted coefficient as a bounded-prefactor combination of these two exponentially small weights, with all remaining terms carrying at least the same gap and all denominators bounded away from zero uniformly near the wall. Absence of finite poles alone does not give the required quantitative denominator bound. The present calculation closes the paired period geometry and the horizon-loop constant; it leaves this exact connection-coefficient step explicit.

## Exact origin-loop identity and its limit

At the classical scalar order, the origin has two equal Frobenius exponents. With the Sturm coefficient $P(r)=r^5-r$, choose

\[
f_0(0)=1,\qquad
f_{\log}=f_0\log r+\text{analytic},\qquad
P\operatorname{Wr}(f_0,f_{\log})=-1.
\tag{17}
\]

For an incoming solution $h=a_hf_0+b_hf_{\log}$,

\[
b_h=-P\operatorname{Wr}(f_0,h),\qquad
h\longmapsto h+2\pi i b_hf_0
\tag{18}
\]

under one positive complete origin loop. This is an exact rank-one continuation statement; it makes no WKB assumption.

At the boundary choose source and normalizable solutions $s_{\rm b}\sim r^{-1}$ and $n_{\rm b}\sim r^{-3}$ with their consistent resonant subtraction, so $P\operatorname{Wr}(s_{\rm b},n_{\rm b})=-2$. Write

\[
h=A s_{\rm b}+B n_{\rm b},\qquad
f_0=a s_{\rm b}+b n_{\rm b},\qquad m=B/A.
\]

The same weighted Wronskian gives $b_h=2(aB-bA)$. Substituting (18) into the boundary ratio proves

\[
\boxed{
m_{\rm after}-m_{\rm before}
=-\frac{\pi i b_h^2}{A(A+2\pi i b_h a)}.
}
\tag{19}
\]

This organization has no division by an individual unit-modulus turning-pair symbol. It displays the actual source factors whose quantitative lower bounds would be required for that complete-loop comparison. Apparent singular denominators in a particular Voros parametrization can cancel before reaching (19).

Equation (19) does not identify the present open contour. The inherited scalar route is a quarter-turn in $r$, or a half-turn in $q=r^2$, rather than a full origin loop. Its relation to the complete-loop identity still requires the origin-to-horizon/boundary Wronskian coefficients or a justified factorization into actual ordered paths. Choosing a matrix root of the local unipotent monodromy would not supply those data. The identity is stated for the classical equation; the singular finite-$\Gamma$ truncated effective equation is not assumed to retain this Frobenius structure.
