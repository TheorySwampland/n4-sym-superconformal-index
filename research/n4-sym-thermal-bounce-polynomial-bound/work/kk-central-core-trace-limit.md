# Uniform core inverse trace convergence

## Result

For $\varepsilon>0$, let

\[
A_\varepsilon
=-\frac1y\partial_y\!\left[y(1+\varepsilon y^4)\partial_y\right]
+\frac{y^4}{1+\varepsilon y^4}-3\varepsilon y^2
\tag{1}
\]

act on $L^2((0,\infty),y\,dy)$, with the regular origin condition and the normalizable boundary condition at infinity. The realizations below are Friedrichs realizations of the displayed differential expressions. Define

\[
A_0=-\partial_y^2-y^{-1}\partial_y+y^4,
\qquad
\ell_c=\int_0^\infty\frac{dv}{\sqrt{1+v^4}},
\qquad c=\frac1{1+\ell_c^4}.
\tag{2}
\]

Here $\ell_c$ is the complete positive central optical length at unit scale; it equals $\sqrt2\,\ell$ in the existing exterior-action notation. It is not the exterior length $\ell$.

The eigenvalues, ordered from one and counted with multiplicity, obey the global comparison

\[
\boxed{
\lambda_n(A_\varepsilon)
\geq c^{1/3}\lambda_n(A_0)>0,
\qquad n\geq1,\quad\varepsilon>0.
}
\tag{3}
\]

In particular, the inverse trace tails are uniform:

\[
\sum_{n>m}\lambda_n(A_\varepsilon)^{-1}
\leq C(m-1)^{-1/3},\qquad m\geq2.
\tag{4}
\]

The comparison also provides compactness that excludes low-energy modes escaping to the far boundary. As $\varepsilon\downarrow0$,

\[
\boxed{
\|A_\varepsilon^{-1}-A_0^{-1}\|_1\longrightarrow0
}
\tag{5}
\]

on the fixed space $L^2(y\,dy)$. Hence

\[
\det(1+t^2A_\varepsilon^{-1})
\longrightarrow\det(1+t^2A_0^{-1})
\tag{6}
\]

locally uniformly for complex $t$. This gives the trace-norm passage needed when $\varepsilon=W^{-4/3}$ tends to zero in the positive central equation. It does not identify a physical connection numerator or a finite-rank SYM remainder.

## Positive form and optical coordinate

Write $h(y)=1+\varepsilon y^4$, $\chi=h^{-1/4}$, and $f=\chi g$. On compactly supported test functions, integration by parts gives the exact form identity

\[
\begin{aligned}
\langle f,A_\varepsilon f\rangle_{y\,dy}
&=\int_0^\infty
\left[y\sqrt h\,|g'|^2
+\frac{\varepsilon y^3+y^5}{h^{3/2}}|g|^2\right]dy,\\
\|f\|_{y\,dy}^2
&=\int_0^\infty\frac y{\sqrt h}|g|^2dy.
\end{aligned}
\tag{7}
\]

Thus the negative term in (1) has already been incorporated into a positive form. Introduce

\[
s=s_\varepsilon(y)=\int_0^y\frac{dv}{\sqrt{1+\varepsilon v^4}},
\quad
L_\varepsilon=\ell_c\varepsilon^{-1/4},
\quad
y=y_\varepsilon(s),
\quad
u(s)=\sqrt{y_\varepsilon(s)}\,g(y_\varepsilon(s)).
\tag{8}
\]

The map $f\mapsto u$ is unitary from $L^2(y\,dy)$ onto $L^2((0,L_\varepsilon),ds)$, because $ds=dy/\sqrt h$. Before multiplying by $\sqrt y$, the transformed form and norm are

\[
\int_0^{L_\varepsilon}y(s)
\left[|\partial_s g|^2+V_\varepsilon(y(s))|g|^2\right]ds,
\qquad
\int_0^{L_\varepsilon}y(s)|g|^2ds,
\tag{9}
\]

where

\[
V_\varepsilon(y)=\frac{y^4+\varepsilon y^2}{1+\varepsilon y^4}.
\tag{10}
\]

Consequently the exact Schrödinger expression is

\[
H_\varepsilon=-\partial_s^2+U_\varepsilon(s),
\qquad
U_\varepsilon(s)
=V_\varepsilon(y(s))
+\frac34\varepsilon y(s)^2-\frac1{4y(s)^2}.
\tag{11}
\]

Indeed, $y'=\sqrt{1+\varepsilon y^4}$ and $y''=2\varepsilon y^3$, so the Liouville correction is

\[
\frac{(\sqrt y)''}{\sqrt y}
=\frac{y''}{2y}-\frac{(y')^2}{4y^2}
=\frac34\varepsilon y^2-\frac1{4y^2}.
\tag{12}
\]

These identities are first established on $C_c^\infty(0,L_\varepsilon)$ and then extended by closing the forms. This avoids assigning separate divergent kinetic and inverse-square integrals at the critical origin.

## Endpoint realization

Near the origin, $s=y+O(\varepsilon y^5)$ and $u\sim\sqrt s$ for a regular $f$. The second branch is $\sqrt s\log s$. The Friedrichs condition for the critical inverse-square expression selects the first branch. Equivalently, its nonnegative kinetic form is

\[
q_{\rm rad}[u]
=\int_0^\infty s\left|\partial_s\left(\frac u{\sqrt s}\right)\right|^2ds,
\tag{13}
\]

initially on compact test functions and then by closure. This is the radial two-dimensional Dirichlet form, not the separately integrated expression $\int(|u'|^2-|u|^2/(4s^2))ds$ evaluated term by term at zero.

At the far endpoint,

\[
L_\varepsilon-s
=\frac1{\sqrt\varepsilon\,y}+O_\varepsilon(y^{-5}).
\tag{14}
\]

The normalizable branch $f\sim y^{-3}$ therefore gives $u\sim(L_\varepsilon-s)^{3/2}$. The source branch $f\sim y^{-1}$ gives $u\sim(L_\varepsilon-s)^{-1/2}$ and is not square-integrable. This is also visible in (11): its leading endpoint barrier is $3/[4(L_\varepsilon-s)^2]$. Thus the desired normalizable condition is exactly the unique square-integrable/Friedrichs condition there. In particular, zero extension beyond $L_\varepsilon$ is compatible with the form comparisons below.

## Global quartic comparison

Since $ds/dy\leq1$, one has $y(s)\geq s$. The function $v\mapsto v^4/(1+\varepsilon v^4)$ is increasing. Also $s\leq L_\varepsilon$, so $\varepsilon s^4\leq\ell_c^4$. Therefore

\[
V_\varepsilon(y(s))
\geq\frac{y(s)^4}{1+\varepsilon y(s)^4}
\geq\frac{s^4}{1+\varepsilon s^4}
\geq c s^4.
\tag{15}
\]

The remaining terms have the correct sign as well:

\[
\frac34\varepsilon y(s)^2\geq0,
\qquad
-\frac1{4y(s)^2}\geq-\frac1{4s^2}.
\tag{16}
\]

Hence the exact pointwise comparison is

\[
\boxed{
U_\varepsilon(s)\geq c s^4-\frac1{4s^2},
\qquad 0<s<L_\varepsilon.
}
\tag{17}
\]

Let

\[
H_c=-\partial_s^2-\frac1{4s^2}+cs^4
\tag{18}
\]

be the half-line Friedrichs operator. On compact test functions, (17) gives $q_\varepsilon[u]\geq q_c[u]$ after zero extension to the half-line. Closing the forms preserves this inequality. The minimum principle then gives

\[
\lambda_n(H_\varepsilon)\geq\lambda_n(H_c).
\tag{19}
\]

The rescaling $s=c^{-1/6}r$ makes $H_c$ unitarily equivalent to $c^{1/3}H_1$. The operator $H_1$ is the radial quartic $A_0$ under $f\mapsto\sqrt s f$. This proves (3). In particular, the fact that the optical interval is finite for every $\varepsilon>0$ produces no uncontrolled family of low eigenvalues at its far end.

## Uniform eigenvalue count

For completeness, a short radial Neumann comparison gives a quantitative inverse trace tail. The operator $H_c$ is unitarily equivalent to

\[
-\partial_s^2-s^{-1}\partial_s+cs^4
\tag{20}
\]

on $L^2(s\,ds)$. It has compact resolvent: the potential controls the exterior norm, while the radial two-dimensional form has the usual compact embedding on each bounded disk. Its lowest eigenvalue is strictly positive, since the nonnegative kinetic and quartic forms cannot both vanish on a nonzero vector.

At energy $E>0$, split at $a=(2E/c)^{1/4}$ and impose Neumann separation. The exterior potential is at least $2E$, so only the interior contributes eigenvalues below $E$. Drop the nonnegative interior potential. The radial Neumann Laplacian on $(0,a)$ has a constant zero mode. Its nonzero spectrum is bounded below by $(n\pi/a)^2$, $n\geq1$: differentiating a nonconstant radial Neumann eigenfunction and multiplying the derivative by $\sqrt s$ gives the Dirichlet equation

\[
-v''+\frac3{4s^2}v=\lambda v,
\qquad v(0)=v(a)=0.
\tag{21}
\]

Conversely, that derivative map is invertible on a nonzero eigenspace, using the radial differential equation. Dropping the positive inverse-square potential in (21) gives the stated Dirichlet lower bound. Therefore

\[
N_{H_c}(E)\leq1+\frac{2^{1/4}c^{-1/4}}\pi E^{3/4}.
\tag{22}
\]

It follows that, for $n\geq2$,

\[
\lambda_n(A_\varepsilon)
\geq\left[\frac{\pi c^{1/4}}{2^{1/4}}(n-1)\right]^{4/3}.
\tag{23}
\]

Summing $(n-1)^{-4/3}$ proves (4), uniformly for all positive $\varepsilon$. This also establishes $H_c^{-1}$ as a trace-class majorant.

## Common-space compactness and strong convergence

Embed $L^2(0,L_\varepsilon)$ in $\mathcal H=L^2(0,\infty)$ by zero extension, denoted $J_\varepsilon$, and define

\[
T_\varepsilon=J_\varepsilon H_\varepsilon^{-1}J_\varepsilon^*,
\qquad T_0=H_1^{-1}.
\tag{24}
\]

The variational formula for a positive inverse and (17) give the operator-order estimate

\[
\begin{aligned}
\langle v,T_\varepsilon v\rangle
&=\sup_{u\in D(q_\varepsilon)}
\left(2\operatorname{Re}\langle v,J_\varepsilon u\rangle-q_\varepsilon[u]\right)\\
&\leq\sup_{u\in D(q_c)}
\left(2\operatorname{Re}\langle v,u\rangle-q_c[u]\right)
=\langle v,H_c^{-1}v\rangle.
\end{aligned}
\tag{25}
\]

Thus

\[
0\leq T_\varepsilon\leq H_c^{-1},\qquad
0\leq T_0\leq H_c^{-1}.
\tag{26}
\]

There is also direct collective compactness of the inverse images. For $u_\varepsilon=T_\varepsilon v$, with $v$ fixed,

\[
q_c[u_\varepsilon]\leq q_\varepsilon[u_\varepsilon]
=\langle v,u_\varepsilon\rangle
\leq\frac{\|v\|^2}{\lambda_1(H_c)}.
\tag{27}
\]

The $q_c$ form ball is compact in $\mathcal H$. Every sequence $\varepsilon\downarrow0$ therefore has a subsequence for which $u_\varepsilon$ converges strongly in $\mathcal H$ and weakly in $D(q_c)$. This controls the far endpoint as well as the origin.

On every compact subinterval of $(0,\infty)$,

\[
y_\varepsilon(s)\longrightarrow s,
\qquad
U_\varepsilon(s)\longrightarrow s^4-\frac1{4s^2},
\tag{28}
\]

uniformly with any fixed finite number of derivatives. Testing the exact weak equation against $\varphi\in C_c^\infty(0,\infty)$ and taking the subsequential limit therefore gives

\[
q_1(u,\varphi)=\langle v,\varphi\rangle.
\tag{29}
\]

To formulate this passage without splitting the critical singularity, write each form as $q_{\rm rad}$ plus the multiplication potential $U_\varepsilon+1/(4s^2)$. The first form is fixed, and the potential converges uniformly on the test support. Moreover $D(q_c)=D(q_1)$ with equivalent norms, so the limit lies in $D(q_1)$ and the weak identity extends by form density. Its unique solution is $u=T_0v$.

Every convergent subsequence has this same limit, proving

\[
T_\varepsilon\longrightarrow T_0
\quad\text{strongly on }\mathcal H.
\tag{30}
\]

This is a compactness proof on the expanding optical intervals; it does not infer trace convergence solely from strong resolvent convergence.

## Trace norm and return to the original coordinate

The trace-class order majorant in (26) upgrades (30) to trace norm. One elementary argument is to take finite-rank spectral projections $P_m$ of $H_c^{-1}$. The finite block $P_m(T_\varepsilon-T_0)P_m$ converges in trace norm by strong convergence. The complementary positive blocks have trace at most

\[
\operatorname{Tr}[(1-P_m)H_c^{-1}],
\tag{31}
\]

uniformly in $\varepsilon$, while each off-diagonal block is bounded in trace norm by

\[
\sqrt{\operatorname{Tr}(H_c^{-1})
\operatorname{Tr}[(1-P_m)H_c^{-1}]}
\tag{32}
\]

using the Hilbert–Schmidt factorization of a positive operator. First let $\varepsilon\downarrow0$ in the finite block, then let $m\to\infty$. This proves $\|T_\varepsilon-T_0\|_1\to0$.

It remains to account for the parameter-dependent coordinate, since (5) is stated on the original fixed Hilbert space. Let $U_0f(s)=\sqrt s\,f(s)$ identify $L^2(y\,dy)$ with $\mathcal H$. Relative to this identification, the optical isometry is

\[
(R_\varepsilon v)(s)
=\begin{cases}
[1+\varepsilon y_\varepsilon(s)^4]^{1/4}
v(y_\varepsilon(s)),&0<s<L_\varepsilon,\\
0,&s\geq L_\varepsilon.
\end{cases}
\tag{33}
\]

Its adjoint is

\[
(R_\varepsilon^*v)(y)
=[1+\varepsilon y^4]^{-1/4}v(s_\varepsilon(y)).
\tag{34}
\]

Both converge strongly to the identity. This follows first on compactly supported continuous functions from the coordinate and weight limits, then on all of $\mathcal H$ by their uniformly bounded norms. Their exact relation to the original inverse is

\[
U_0A_\varepsilon^{-1}U_0^{-1}
=R_\varepsilon^*T_\varepsilon R_\varepsilon.
\tag{35}
\]

Consequently,

\[
\begin{aligned}
\|R_\varepsilon^*T_\varepsilon R_\varepsilon-T_0\|_1
&\leq\|T_\varepsilon-T_0\|_1
+\|R_\varepsilon^*T_0R_\varepsilon-T_0\|_1\\
&\longrightarrow0.
\end{aligned}
\tag{36}
\]

The second term tends to zero by strong convergence of the isometries and their adjoints, using a finite-rank approximation to the fixed trace-class $T_0$. This proves (5) in the requested common space.

## Determinant consequence

The nonzero eigenvalues of $T_\varepsilon$ and $A_\varepsilon^{-1}$ coincide. The extra zero subspace in the expanding-interval embedding contributes a factor one to the Fredholm determinant. Trace-norm continuity gives, for $z=t^2$,

\[
\left|\det(1+zT_\varepsilon)-\det(1+zT_0)\right|
\leq |z|\,\|T_\varepsilon-T_0\|_1
\exp\!\left(1+|z|(\|T_\varepsilon\|_1+\|T_0\|_1)\right).
\tag{37}
\]

The trace norms on the right are bounded by the same trace-class majorant, so convergence is uniform on every compact complex $t$ set. This establishes (6); Cauchy estimates also give convergence of each fixed derivative on smaller compact sets. No quantitative rate in $\varepsilon$ is claimed here.
