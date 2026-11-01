# Free positive local-region energy source

There is an explicit free-field alternative to a compact affine source of the full local stress tensor. Retain only a positive number-conserving energy operator and apply a fixed one-particle heat filter. The resulting source annihilates the vacuum, has a positive BMV response measure, and satisfies a source-curvature bound proportional to the volume of its chosen spatial region. The estimate is uniform in the exterior volume. The operator is spatially nonlocal, and this construction does not identify the local stress source or prove an interacting SYM bound.

## Finite-regulator construction

Let $h>0$ be a finite-dimensional one-particle Hamiltonian. Let $0\leq\chi\leq I$ specify a spatial region, and fix a filter length $\epsilon>0$. Define

\[
K=e^{-\epsilon h/2}\chi e^{-\epsilon h/2},\qquad
a=h^{1/2}Kh^{1/2},\qquad
H=d\Gamma(h),\qquad X=\beta d\Gamma(a).
\tag{1}
\]

Here $d\Gamma$ is bosonic second quantization, with the vacuum energy set to zero. Then

\[
0\leq K\leq I,\qquad
0\leq a\leq h,\qquad
0\leq X\leq\beta H,\qquad X|0\rangle=0.
\tag{2}
\]

The source is affine. Its normalized partition function is

\[
F(t)=\frac{\operatorname{Tr}_{\mathcal F}e^{-\beta H+tX}}
{\operatorname{Tr}_{\mathcal F}e^{-\beta H}},\qquad
h_t=h-ta=h^{1/2}(I-tK)h^{1/2}.
\tag{3}
\]

For $t<1$, $h_t>0$, and the Fock trace gives exactly

\[
W(t):=\log F(t)
=-\operatorname{Tr}_1\log(1-e^{-\beta h_t})
+\operatorname{Tr}_1\log(1-e^{-\beta h}).
\tag{4}
\]

There is no source-dependent vacuum energy or nonlinear vacuum subtraction: every $d\Gamma(h_t)$ has the same vacuum with energy zero. The spatial filter need not commute with $h$, so the derivatives of $F$ are generally Duhamel source moments, rather than ordinary moments of $X$ in the original Gibbs state.

## Uniform real curvature

Put $n_\beta(u)=(e^{\beta u}-1)^{-1}$. Differentiating the spectral trace in (4) gives

\[
W'(t)=\beta\operatorname{Tr}_1\bigl[a\,n_\beta(h_t)\bigr].
\tag{5}
\]

In an eigenbasis of $h_t$, with positive eigenvalues $\lambda_i$,

\[
W''(t)
=-\beta\sum_{i,j}|a_{ij}|^2
n_\beta^{[1]}(\lambda_i,\lambda_j).
\tag{6}
\]

The divided difference uses the derivative when its arguments coincide. The elementary scalar inequality

\[
-\beta n_\beta'(u)
=\frac{\beta^2}{4\sinh^2(\beta u/2)}
\leq\frac1{u^2}
\]

implies, by integrating between $u$ and $v$,

\[
0\leq-\beta n_\beta^{[1]}(u,v)
\leq\frac1{uv}.
\tag{7}
\]

Consequently,

\[
\begin{aligned}
0\leq W''(t)
&\leq\operatorname{Tr}_1[a h_t^{-1}a h_t^{-1}]\\
&=\operatorname{Tr}_1\bigl[K^2(I-tK)^{-2}\bigr].
\end{aligned}
\tag{8}
\]

The second equality follows by substituting $h_t^{-1}=h^{-1/2}(I-tK)^{-1}h^{-1/2}$ and cycling the finite trace. Thus, for $|t|\leq t_0<1$,

\[
\boxed{
0\leq W''(t)\leq
\frac{\operatorname{Tr}_1 K^2}{(1-t_0)^2}
\leq\frac{\operatorname{Tr}_1[\chi e^{-2\epsilon h}]}{(1-t_0)^2}.
}
\tag{9}
\]

For the last inequality, write $B=e^{-\epsilon h}$. Then
$\operatorname{Tr}K^2=\operatorname{Tr}(\chi B\chi B)$ and
$B\chi B\leq B^2$ because $0\leq\chi\leq I$.

Writing $\mu=W'(0)=\langle X\rangle_\beta$, integration of (9) yields

\[
\boxed{
0\leq W(t)-t\mu
\leq\frac{t^2}{2(1-t_0)^2}
\operatorname{Tr}_1[\chi e^{-2\epsilon h}],
\qquad |t|\leq t_0.
}
\tag{10}
\]

This is an actual bound throughout a real source interval. It controls the local source without replacing its heat trace by the total-volume heat trace. The source becomes noncommuting when $\chi$ varies in space, but the derivation does not require commutativity.

## Spatial volume and species number

For a massless free particle in three spatial dimensions, $h=|\mathbf p|$ and multiplication by a compactly supported function $0\leq\chi(\mathbf x)\leq1$ gives, in the infinite-volume limit,

\[
\operatorname{Tr}_1[\chi e^{-u h}]
=V_\chi\int\frac{d^3p}{(2\pi)^3}e^{-u|\mathbf p|}
=\frac{V_\chi}{\pi^2u^3},\qquad
V_\chi=\int d^3x\,\chi(\mathbf x).
\tag{11}
\]

For $m$ independent scalar species, (10) therefore becomes

\[
\boxed{
W_m(t)-t\mu_m
\leq
\frac{m V_\chi}{16\pi^2\epsilon^3(1-t_0)^2}\,t^2.
}
\tag{12}
\]

The exterior spatial volume is absent. To retain an explicit finite-volume regulator, take a periodic box of side $L$ and $h_\delta=\sqrt{-\Delta+\delta^2}$ with $\delta>0$. Translation invariance gives

\[
\operatorname{Tr}[\chi e^{-u h_\delta}]
=\frac{V_\chi}{L^3}\sum_{\mathbf n\in\mathbb Z^3}
e^{-u\sqrt{(2\pi\mathbf n/L)^2+\delta^2}}.
\tag{13}
\]

Dropping $\delta$ and using $|\mathbf n|\geq\sum_i|n_i|/\sqrt3$ bounds the density by

\[
\frac1{L^3}\sum_{\mathbf n}e^{-2\pi u|\mathbf n|/L}
\leq
\left[\frac1L\coth\frac{\pi u}{\sqrt3 L}\right]^3
\leq
\left(\frac1L+\frac{\sqrt3}{\pi u}\right)^3.
\tag{14}
\]

For $L\geq u$, this is at most a fixed constant times $u^{-3}$, uniformly in $L$, the mass regulator, and a Fourier-mode cutoff. Taking the thermodynamic limit before removing $\delta$ avoids the isolated finite-box massless zero mode and gives (11). Thus the finite-regulator curvature constants remain bounded in the usual free thermodynamic and ultraviolet limits at fixed $\epsilon$.

The mean is also explicit. For $\epsilon=\eta\beta$ with fixed $\eta>0$,

\[
\begin{aligned}
\mu_m
&=m\beta\operatorname{Tr}_1
\left[\chi\frac{h e^{-\epsilon h}}{e^{\beta h}-1}\right]\\
&=\frac{3m V_\chi}{\pi^2\beta^3}
\sum_{k=1}^{\infty}\frac1{(k+\eta)^4}.
\end{aligned}
\tag{15}
\]

At fixed $\eta$ and fixed nonzero $V_\chi/\beta^3$, both the mean and the curvature constant have order $m$. The result is stronger than a purely extensive total-pressure estimate because the explicit one-particle trace retains the source region.

## Positive response measure and growing order

At a finite one-particle regulator, truncate bosonic Fock space by total particle number. The truncation is invariant under $d\Gamma(h)$ and $d\Gamma(a)$. The finite-matrix Bessis–Moussa–Villani theorem gives a positive probability measure representing its affine source function, supported on nonnegative values because $X\geq0$. See the theorem and continuum-limit distinction in [real-source-moment.md](real-source-moment.md).

Removing the particle-number truncation preserves this representation. Indeed, for $|t|\leq t_0<1$, $h_t\geq(1-t_0)h>0$, so the truncated Fock partition functions converge to (4) on a real interval. Their exponential moments at a slightly larger fixed source value are bounded. This supplies tightness and uniform integrability for the positive representing measures. The same argument applies to any regulator limit in which the relative source functions converge; (9)–(14) provide uniform centered exponential control at fixed filter length.

Let $\nu$ be the resulting BMV measure. It has mean $\mu_m$, and $F_m^{(n)}(0)=\int y^n\,d\nu(y)$. For $y\geq0$, the inequality $\log(y/\mu_m)\leq y/\mu_m-1$ implies

\[
1\leq\frac{F_m^{(n)}(0)}{\mu_m^n}
\leq
\exp\left[
\frac{m V_\chi}{16\pi^2\epsilon^3(1-t_0)^2}
\frac{n^2}{\mu_m^2}
\right],\qquad 1\leq n\leq t_0\mu_m.
\tag{16}
\]

The lower bound is Jensen's inequality. At fixed thermal region and fixed $\epsilon/\beta$, the exponent is $O(n^2/m)$. Hence the relative enhancement is bounded for $n=O(\sqrt m)$, tends to one for $n=o(\sqrt m)$, and is polynomial in $m$ for $n=O(\sqrt{m\log m})$.

## Fermionic variant

For free fermions replace (4) by

\[
W_F(t)=\operatorname{Tr}_1\log(1+e^{-\beta h_t})
-\operatorname{Tr}_1\log(1+e^{-\beta h}).
\]

The same proof applies with $n_{F,\beta}(u)=(e^{\beta u}+1)^{-1}$ because

\[
-\beta n_{F,\beta}'(u)
=\frac{\beta^2}{4\cosh^2(\beta u/2)}
\leq\frac1{u^2}.
\]

Thus (9)–(12) remain valid per one-particle fermionic species. Bosonic and fermionic independent factors add their curvature bounds. This statement concerns free number-conserving Fock models, not a gauge-invariant interacting lattice regulator.

## Scope of the replacement

The construction is nontrivial but changes the observable. The full local stress tensor contains pair-creation and pair-annihilation terms. Equation (1) retains the number-conserving positive-frequency part and smooths its one-particle energy. It therefore annihilates the vacuum exactly. Its locality does not follow from the support of $\chi$: $h^{1/2}$ and $e^{-\epsilon h/2}$ are spatially nonlocal. For $h=|\mathbf p|$ the latter has the Poisson kernel proportional to $u/(u^2+|\mathbf x|^2)^2$, with noncompact tails.

The limit $\epsilon\downarrow0$ is not controlled by (12), whose coefficient grows as $\epsilon^{-3}$. Nor does a decomposition into independent creation and annihilation operators survive automatically in interacting SYM. The exact determinant and the local heat trace, rather than homogeneous pressure data alone, provide the estimate.

This gives a proved positivity-preserving alternative with the desired rank analogue and growing-order window in a free species theory. Transferring it to the full local energy density, to interacting gauge theory, or to complete thermal OPE packets remains a separate problem.
