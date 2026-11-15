# Uniform central boundary coefficient

## Result

Let $\epsilon\in\{+1,-1\}$, $K,W\geq0$, $Q=\sqrt{K^2+W^2}\geq1$, and $R=1+Q$. Consider the actual central radial equation

\[
-\bigl[x(1+x^4)f'(x)\bigr]'
+\left[\epsilon\left(K^2x+\frac{W^2x^5}{1+x^4}\right)-3x^3\right]f(x)=0.
\tag{1}
\]

Fix the real logarithm on $x>0$. Its canonical boundary pair is specified by

\[
\begin{aligned}
S_\epsilon(x)&=x^{-1}-\frac{\epsilon Q^2}{2}x^{-3}\log x
+0\cdot x^{-3}+O_{K,W}(x^{-5}\log x),\\
N_\epsilon(x)&=x^{-3}+O_{K,W}(x^{-5}).
\end{aligned}
\tag{2}
\]

The zero coefficient in (2) fixes the resonant source normalization. The symbols $S_\epsilon,N_\epsilon$ denote exact Frobenius solutions, not their truncated asymptotic series. Write $f=aS_\epsilon+bN_\epsilon$ and

\[
f=(1+x^4)^{-1/4}g,
\qquad j=x\sqrt{1+x^4}\,g'.
\tag{3}
\]

There is a numerical constant $C_0$, independent of $K,W,R,\epsilon$ and of the possibly complex solution, such that

\[
\boxed{
|a|+
\left|\frac b{R^2}-\frac{\epsilon aQ^2}{2R^2}\log R\right|
\leq C_0\left(|g(R)|+R^{-2}|j(R)|\right).
}
\tag{4}
\]

In particular, $|g(R)|\leq C$ and $|j(R)|\leq CR^2$ imply

\[
|a|\leq C',\qquad
|b|\leq C'R^2(1+\log R).
\tag{5}
\]

If $a\ne0$ and the same hypotheses hold for $g/a,j/a$, then

\[
\left|\frac ba\right|\leq C'R^2(1+\log R).
\tag{6}
\]

Thus the positive normalized central solution and the negative-sign solution can use the same boundary extraction lemma. Positivity is not needed inside this lemma; it enters only when obtaining their input data or establishing $a\ne0$. The result concerns the classical radial equation and supplies no finite-rank SYM remainder estimate.

## Exact scaled equation

Put

\[
y=R/x,\quad F(y)=R f(R/y),\quad t=y^2,\quad F(y)=yV(t),
\quad \kappa=K/R,\quad \omega=W/R,\quad \delta=R^{-4}.
\tag{7}
\]

The real parameters lie in the following larger compact complex-parameter set, on which the proof will apply without change:

\[
\kappa,\omega\in\mathbb C,\qquad
|\kappa|^2+|\omega|^2\leq1,\qquad 0\leq\delta\leq1/16.
\tag{8}
\]

Including complex parameters and the limiting parameter values in (8) strengthens the conclusion beyond allowing complex solution data at real parameters. Every occurrence of $\kappa^2+\omega^2$ in the differential equation, logarithmic coefficient and basis change remains algebraic, with no complex conjugation. Direct substitution into (1), with $h(t)=1+\delta t^2$, gives

\[
\boxed{
(hV')'
=\left[\frac{\epsilon}{4t}
\left(\kappa^2+\frac{\omega^2}{h}\right)-\frac\delta4\right]V.
}
\tag{9}
\]

Primes in (9) denote $t$ derivatives. The exponents are zero and one. Let

\[
c=\frac\epsilon4(\kappa^2+\omega^2).
\tag{10}
\]

The canonical pair at $t=0$ must have

\[
V_N(t)=t+\frac c2t^2+O(t^3),\qquad
V_S(t)=1+ct\log t+0\cdot t+O(t^2\log t).
\tag{11}
\]

The following construction bounds their actual values and first derivatives at $t=1$ uniformly over (8), rather than merely bounding a finite series truncation.

## Uniform normal solution

Set $V_N(t)=tn(t)$. Integrating (9) with $V_N(0)=0$, $V_N'(0)=1$ gives the exact Volterra equation

\[
n(t)=L(t)+(\mathcal K n)(t),
\tag{12}
\]

where

\[
\begin{aligned}
L(t)&=\frac1t\int_0^t\frac{ds}{h(s)},\\
(\mathcal K n)(t)&=\frac1t\int_0^t\frac{ds}{h(s)}
\int_0^s B(v)n(v)\,dv,\\
B(v)&=\frac\epsilon4
\left(\kappa^2+\frac{\omega^2}{h(v)}\right)-\frac{\delta v}{4}.
\end{aligned}
\tag{13}
\]

Use straight integration segments on the complex disk $|t|\leq1$. Throughout that disk,

\[
|h^{-1}|\leq\frac{16}{15},\qquad
|B|\leq\frac4{15}+\frac1{64}=\frac{271}{960}.
\tag{14}
\]

Consequently, on bounded analytic functions continuous on the closed disk,

\[
\|\mathcal K\|\leq\frac{271}{1800}<\frac16,
\qquad
\|L-1\|\leq\frac1{45}.
\tag{15}
\]

For the second estimate, use $|h(tu)^{-1}-1|\leq |t|^2u^2/15$ and integrate $0\leq u\leq1$. The first estimate follows from the double integral in (13), whose radial length factor is $|t|/2$ after division by $t$.

The Neumann series therefore constructs the unique analytic $n$, continuously and uniformly in all parameters, with

\[
\|n-1\|
\leq\frac{1/45+1/6}{1-1/6}
=\frac{17}{75}<\frac14.
\tag{16}
\]

In particular, $n$ has no zero in this disk and $|n|\geq3/4$. Its first Taylor coefficient, obtained from (13), is $n'(0)=c/2$. This proves the first expansion in (11), with a uniform analytic remainder on every smaller disk. Also,

\[
V_N'(t)=\frac1{h(t)}
\left[1+\int_0^t B(v)n(v)\,dv\right]
\tag{17}
\]

is uniformly bounded on $0\leq t\leq1$. Thus the normal solution and its derivative at the matching point are genuinely controlled.

## Resonant source solution

Reduction of order now gives a source solution with the required finite coefficient. Define, for $0<t\leq1$,

\[
\begin{aligned}
J(t)&=-\frac1{h(t)V_N(t)^2}+\frac1{t^2}-\frac c t,\\
I(t)&=\frac1t+c\log t-\frac c2+\int_0^tJ(s)\,ds,\\
V_S(t)&=V_N(t)I(t).
\end{aligned}
\tag{18}
\]

The apparent singularity in $J$ is removable. Indeed,

\[
\frac1{h(t)n(t)^2}=1-ct+O(t^2),
\tag{19}
\]

with uniform analytic remainder by (16). For example, Cauchy bounds on a fixed disk of radius $1/2$ control the remainder near zero; on $1/2\leq t\leq1$, (14), (16) and the explicit denominators in (18) give a uniform bound directly. Therefore $J$ is uniformly bounded on the full real interval, and $I(1)$ is uniformly bounded.

Differentiation shows

\[
I'(t)=-\frac1{h(t)V_N(t)^2}.
\tag{20}
\]

Hence $V_S$ solves (9), and its Wronskian obeys

\[
V_SV_N'-V_S'V_N=\frac1h.
\tag{21}
\]

The constant $-c/2$ in (18) cancels the finite $t$ coefficient contributed by $V_N=t+(c/2)t^2+\cdots$. Thus its expansion is exactly the second expression in (11). This constant is essential: omitting it changes the renormalized response by a multiple of $Q^2$.

Equations (16)–(20) also bound $V_S(1)$ and $V_S'(1)$ uniformly. This explicitly constructs and bounds the resonant connection over the whole compact parameter set. No numerical conditioning assumption or asymptotic matching beyond its domain is involved.

## Connection determinant

Define the scaled boundary solutions

\[
\overline S(y)=yV_S(y^2),\qquad
\overline N(y)=yV_N(y^2).
\tag{22}
\]

Their asymptotics and Wronskian are

\[
\begin{aligned}
\overline S(y)&=y+\frac\epsilon2(\kappa^2+\omega^2)y^3\log y
+0\cdot y^3+O(y^5\log y),\\
\overline N(y)&=y^3+O(y^5),\\
\overline S\,\overline N'-\overline S'\,\overline N
&=\frac{2y^3}{1+\delta y^4}.
\end{aligned}
\tag{23}
\]

The matrix with columns $(\overline S(1),\overline S'(1))^T$ and $(\overline N(1),\overline N'(1))^T$ has uniformly bounded entries, and its determinant is exactly

\[
\frac2{1+\delta}\geq\frac{32}{17}.
\tag{24}
\]

Its inverse is therefore uniformly bounded. This is the actual boundary connection matrix, including the resonant source normalization.

## Return to the physical scale

Uniqueness of the normalized Frobenius pair gives the exact change of basis

\[
R S_\epsilon(R/y)
=\overline S(y)-\frac{\epsilon Q^2}{2R^2}\log R\,\overline N(y),
\qquad
R N_\epsilon(R/y)=R^{-2}\overline N(y).
\tag{25}
\]

The sign follows directly from $\log(R/y)=\log R-\log y$. Thus

\[
F(y)=a\overline S(y)+
\left[\frac b{R^2}-\frac{\epsilon aQ^2}{2R^2}\log R\right]\overline N(y).
\tag{26}
\]

Meanwhile, (3) yields at $y=1$, with $h_1=1+R^{-4}$,

\[
F(1)=h_1^{-1/4}g(R),\qquad
F'(1)=h_1^{-5/4}g(R)-h_1^{-3/4}R^{-2}j(R).
\tag{27}
\]

Apply the bounded inverse from (24) to (27). This proves (4). Since $Q/R\leq1$, (5) follows immediately. Applying the same argument to $f/a$ proves (6), including the positive normalized solution for which $|g(R)/a|\leq1$ and $|j(R)/a|\leq CR^2$ have been supplied by a separate radial comparison.

The logarithmic loss in (5) is entirely the explicitly tracked resonance shift in (25); the scaled response coefficient in (4) has no logarithmic loss. The argument is an analytic derivation from (1), so no numerical verification script is needed.

## Complex parameter extension

Fix any real $R\geq2$ and complex $z_K,z_W$ with $|z_K|^2+|z_W|^2\leq R^2$. In (1) replace $K,W$ by $z_K,z_W$, put $\kappa=z_K/R$, $\omega=z_W/R$, and retain the real $\delta=R^{-4}$. The proof applies throughout the complex set (8): in particular,

\[
\left|\kappa^2+\frac{\omega^2}{h}\right|
\leq|\kappa|^2+\frac{16}{15}|\omega|^2
\leq\frac{16}{15},
\tag{28}
\]

which is the only parameter estimate needed in the Volterra bounds. The determinant (24) is unchanged. The normalized Frobenius pair, its matching matrix and its inverse are holomorphic in $z_K,z_W$ in the interior of this domain, by the uniformly convergent Neumann construction and the explicit reduction of order. The same uniform estimate therefore holds with the algebraic replacement $Q^2\mapsto z_K^2+z_W^2$ in (2), (4), (10) and (25)–(26).

In particular, at a real center $(K,W)$ with $Q=\sqrt{K^2+W^2}\geq1$ and the fixed center scale $R=1+Q$, every physical polydisc

\[
|z_K-K|\leq\varrho,\qquad |z_W-W|\leq\varrho,
\qquad \varrho<1/\sqrt2,
\tag{29}
\]

lies inside the allowed domain, since

\[
\sqrt{|z_K|^2+|z_W|^2}
\leq Q+\sqrt2\varrho<Q+1=R.
\tag{30}
\]

Thus the same compact connection bound is available on a fixed physical complex neighborhood for Cauchy derivative estimates. The scale $R$ and $\delta$ stay fixed at the real center during those differentiations.
