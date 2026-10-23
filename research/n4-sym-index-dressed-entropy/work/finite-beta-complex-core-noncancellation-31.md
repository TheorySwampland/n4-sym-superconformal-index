# Complex core noncancellation at fixed large source

This note isolates a local complex-contour lemma for the fifth-root scalar core. It retains the complete analytic pair kernel and a bounded analytic one-body tail. The local phase estimate below is proved directly. The equilibrium-contour construction is given through explicit endpoint and density equations, with its smallness and uniformity requirements stated. Identifying this local cycle with the complete unitary integral still requires an exterior estimate and endpoint connector control.

The general leading-complex-interaction theorem sought in the literature is not supplied by the references checked. The replacement here uses real-model correlation bounds after an exact complex equilibrium transport.

## Integral and scale

Write

\[
 S_q(u)=\frac{(1-e^{iu})(1-e^{-iu})}
 {(1-qe^{iu})(1-qe^{-iu})},\qquad
 q_N=\zeta_5e^{-\beta/N^2},\qquad \beta>0.
\tag{1}
\]

Consider a core eigenvalue integral with pair factor \(S_q(\theta_i-\theta_j)\), source \(2Ng\cos\theta_i\), and one-body insertion \(a(e^{i\theta_i})\). Here \(a\) is holomorphic and uniformly bounded on a fixed annulus about \(1\). Fix a branch of

\[
 \sigma=(2/g)^{1/2},\qquad \theta=\sigma z.
\tag{2}
\]

After extracting constant factors, the integral is of the form

\[
 Z_N(\Gamma)=\int_{\Gamma^N}
 \prod_i dz_i\;\Delta(z)^2
 \exp\left\{-N\sum_i V(z_i)
 +\sum_{i<j}W(z_i,z_j)+\sum_i A(z_i)\right\},
\tag{3}
\]

where

\[
 \begin{aligned}
 V(z)&=2g(1-\cos(\sigma z))=2z^2+O(g^{-1}),\\
 W(z,w)&=\log\frac{S_q(\sigma(z-w))}
 {\sigma^2(z-w)^2/(1-q)^2},\\
 A(z)&=a(e^{i\sigma z})-a(1).
 \end{aligned}
\tag{4}
\]

The removable value in (4) gives \(W(z,z)=0\). On every fixed complex neighborhood of a bounded real interval, all three statements

\[
 \|V-2z^2\|=O(|g|^{-1}),\qquad
 \|W\|=O(|g|^{-1}),\qquad
 \|A\|=O(\|a\|\,|g|^{-1/2})
\tag{5}
\]

hold in analytic sup norms, uniformly for \(q\) in a fixed neighborhood of \(\zeta_5\). This follows from the exact expression (4), rather than from truncating its Taylor series. Choose the neighborhood small enough to avoid the divisors \(qe^{\pm i\sigma(z-w)}=1\). Its size is independent of \(N\). The linear rotation (2) removes the large complex quadratic coefficient before any phase estimate.

## Exact phase lemma

Let \(I=[-L,L]\), where \(L>1\), and let \(t\) be holomorphic and injective on a complex neighborhood of \(I\). Set \(\Gamma=t(I)\). Pull (3) back to \(I^N\) and define

\[
 \begin{aligned}
 \widetilde V(x)&=V(t(x)),\\
 K(x,y)&=2\log\frac{t(x)-t(y)}{x-y}+W(t(x),t(y)),\\
 b(x)&=A(t(x))-\frac12W(t(x),t(x)).
 \end{aligned}
\tag{6}
\]

Branches are fixed by continuation from \(t(x)=x,W=0\). Replacing the off-diagonal pair sum by the full double sum gives the exact exponent

\[
 2\sum_{i<j}\log|x_i-x_j|
 -N\sum_i\widetilde V(x_i)
 +\frac12\sum_{i,j}K(x_i,x_j)+\sum_i b(x_i).
\tag{7}
\]

Indeed, \(K(x,x)=2\log t'(x)+W(t(x),t(x))\); the Jacobian \(\sum_i\log t'(x_i)\) cancels the first term in its diagonal subtraction. For (4), the original pair diagonal vanishes, so \(b=A\circ t\).

Suppose a probability measure \(\mu_0\), supported on \([-1,1]\), satisfies

\[
 -\operatorname{Im}\widetilde V(x)
 +\int\operatorname{Im}K(x,y)\,d\mu_0(y)=c
 \qquad(x\in I).
\tag{8}
\]

Let \(\mathbb P_N\) be the positive probability measure obtained by replacing the analytic terms in (7) by their real parts. Put

\[
 \nu_N=\sum_{i=1}^N\delta_{x_i}-N\mu_0,\qquad
 B(x,y)=\operatorname{Im}K(x,y),\qquad
 b_I(x)=\operatorname{Im}b(x).
\tag{9}
\]

Here \(B,b_I\) initially mean the real-valued functions on \(I\). Their holomorphic extensions are defined by Schwarz reflection, for example \(B(z,w)=[K(z,w)-\overline{K(\bar z,\bar w)}]/(2i)\).

Equation (8) and \(\nu_N[1]=0\) imply that, after removing a deterministic phase, the entire fluctuating phase is exactly

\[
 \Phi_N=\frac12(\nu_N\otimes\nu_N)[B]+\nu_N[b_I].
\tag{10}
\]

There is no discarded term of order \(N\nu_N\). This exact cancellation is the essential use of the equilibrium contour.

Choose a conjugation-invariant contour \(C\) enclosing \(I\), inside the common analytic domain, and assume

\[
 \sup_{N\ge N_0}\sup_{z\in C}
 \mathbb E_N\left|\nu_N[(z-x)^{-1}]\right|^2\le M.
\tag{11}
\]

Let \(\ell(C)\) be its length. Cauchy's formula and Cauchy–Schwarz give

\[
 \begin{aligned}
 \mathbb E_N|\Phi_N|
 &\le \frac{M}{2}
 \left(\frac{\ell(C)}{2\pi}\right)^2\|B\|_{C^2}
 +\sqrt M\frac{\ell(C)}{2\pi}\|b_I\|_C
 =:\eta.
 \end{aligned}
\tag{12}
\]

The bound applies directly to the complete kernel; no finite-rank approximation is used. Since \(\Phi_N\) is real,

\[
 \left|\mathbb E_Ne^{i\Phi_N}-1\right|
 \le\mathbb E_N|\Phi_N|\le\eta.
\tag{13}
\]

Consequently, if \(\eta<1\), then

\[
 |Z_N(\Gamma)|\ge (1-\eta)\,Z_N^{\rm abs}(\Gamma)>0,
\tag{14}
\]

where constant factors already extracted from (3) are restored on both sides. The phase factor lies in the disk of radius \(\eta\) centered at \(1\). Its logarithm is therefore \(O(1)\), uniformly in \(N\). Neither a quadratic central limit theorem nor exponential integrability of a quadratic fluctuation is needed.

## Real correlation input

For the real analytic, regular one-cut model, Proposition 6.1 of Borot–Guionnet–Kozlowski gives \(W_1-NW_{\rm eq}=O(1)\) and \(W_2=O(1)\) on exterior contours. Taking the second argument of \(W_2\) to be \(\bar z\) yields (11), including the mean-square bias. A bounded one-body insertion contributes an analytic \(1/N\) correction to the potential; such corrections are covered by the same expansion framework. [Primary paper, Section 6](https://arxiv.org/html/1312.6664#S6).

For use with (1), the constants must be uniform over the chosen parameter set. This is obtained by keeping fixed analytic contours, a fixed positive distance from criticality and the boundary, and a fixed coercivity bound for the real equilibrium energy. These are the constants entering the correlation argument. The sequence \(q_N\) stays in that parameter set and has an analytic expansion in \(1/N^2\). Merely knowing a pointwise central limit theorem would not be enough for (11).

Small analytic perturbations of the Gaussian model preserve the required coercivity. For example, expand a zero-mass signed measure in Chebyshev moments on \(I\): the logarithmic energy is a positive weighted sum with weights \(1/n\). The coefficient matrix of an analytic perturbation decays geometrically, so its quadratic form is bounded by a constant times its analytic norm times that logarithmic energy. Choosing the perturbation norm small preserves a uniform positive lower bound.

## Equilibrium contour construction

The following equations provide a concrete construction near \(V(z)=2z^2,W=0\). They also identify the estimates that must be maintained in a quantitative implementation.

For a candidate mass-one analytic functional \(\mu\), define the effective potential

\[
 U_\mu(z)=V(z)-\int W(z,w)\,d\mu(w).
\tag{15}
\]

Write the putative endpoints as \(c-d,c+d\). They solve

\[
 \begin{aligned}
 \frac1\pi\int_{-1}^1
 \frac{U_\mu'(c+ds)}{\sqrt{1-s^2}}\,ds&=0,\\
 \frac d\pi\int_{-1}^1
 \frac{s\,U_\mu'(c+ds)}{\sqrt{1-s^2}}\,ds&=2.
 \end{aligned}
\tag{16}
\]

At the Gaussian point \(c=0,d=1\), the Jacobian of the two left sides with respect to \((c,d)\) is \(\operatorname{diag}(4,4)\). The analytic implicit function theorem therefore determines \(c,d\) for small analytic perturbations.

Define

\[
 H_\mu(z)=\frac1\pi\int_{-1}^1
 \frac{U_\mu'(z)-U_\mu'(c+ds)}{z-c-ds}
 \frac{ds}{\sqrt{1-s^2}},
\tag{17}
\]

with the removable values understood. The resulting one-cut functional is

\[
 \mathcal T(\mu)[f]
 =\frac{d^2}{2\pi}\int_{-1}^1
 f(c+ds)H_\mu(c+ds)\sqrt{1-s^2}\,ds.
\tag{18}
\]

Equations (16) normalize its mass to one. At the Gaussian point \(H=4\), and (18) is the normalized semicircle law. Choose nested analytic neighborhoods with positive separation. The endpoint implicit function and the divided-difference formula (17) give bounded derivatives of the map \(U\mapsto\mathcal T_U\) as a map into the dual space of analytic test functions on the smaller neighborhood. Since \(U_\mu-U_\nu=-W[\mu-\nu]\), the Lipschitz constant of \(\mathcal T\) is \(C\|W\|\). Thus \(C\|W\|<1\), together with a smallness condition keeping the endpoints and the density in their neighborhoods, gives a unique fixed point \(\mu=\mathcal T(\mu)\). The fixed point and endpoints depend holomorphically on the parameters.

This supplies the complex equilibrium measure as an analytic functional on the straight segment between its endpoints. To make its mass positive in a real coordinate, write its parameter-space density as

\[
 d\mu=\frac2\pi\sqrt{1-s^2}\,m(s)\,ds,
 \qquad m(s)=\frac{d^2}{4}H(c+ds)=1+O(\varepsilon).
\tag{19}
\]

Let \(F_m\) be the primitive of the density in (19), starting at \(-1\), and let \(F_1\) be its semicircle counterpart. Define \(\psi\) near the identity by

\[
 F_m(\psi(x))=F_1(x),\qquad t(x)=c+d\psi(x).
\tag{20}
\]

At an endpoint, both primitives have a nonzero analytic factor times the \(3/2\) power of the distance. Taking the compatible \(2/3\) power reduces (20) to an ordinary analytic inverse problem. Hence \(\psi\) extends analytically through both endpoints, satisfies \(\psi(\pm1)=\pm1\), and obeys \(\psi'=1+O(\varepsilon)\) on a smaller fixed neighborhood. A small enough fixed \(L>1\) lies in this neighborhood. The curve \(t([-1,1])\) carries exactly the pushforward of

\[
 d\mu_0(x)=\frac2\pi\sqrt{1-x^2}\,dx.
\tag{21}
\]

The complex Euler–Lagrange equation on this curve implies (8) on \([-1,1]\). Its left side is real analytic on the larger interval \(I\), because only the regular kernel appears there. The identity theorem therefore extends (8) to all of \(I\).

The real part of the transported model has equilibrium (21). Its exterior effective potential agrees, up to an additive constant, with the Gaussian exterior effective potential on the small continuation beyond \([-1,1]\). Indeed, (20) gives the identity

\[
 H(t(x))\sqrt{(t(x)-c)^2-d^2}\,t'(x)
 =4\sqrt{x^2-1},
\tag{22}
\]

with compatible branches. Thus it has a positive exterior gap at the integration endpoints \(\pm L\), and the two soft edges remain regular.

For (4), the total perturbation size is \(\varepsilon=O(1/|g|)\), so (6) gives \(\|B\|=O(1/|g|)\). Also \(\|b_I\|=O(\|a\|/\sqrt{|g|})\). With the uniform real correlation bound, (12) is therefore less than one for sufficiently large fixed \(|g|\). This is a route to uniform-in-\(N\) local noncancellation at fixed source, rather than a source-growing-with-\(N\) argument.

## Scope of the conclusion

Conditions (8) and (11), together with \(\eta<1\), imply (14). This is a proved finite-\(N\) lemma. Equations (15)–(22) give a small-analytic-perturbation construction of the required local contour. A complete application must select fixed nested neighborhoods and verify their contraction, injectivity, pole-clearance, and uniform real-correlation constants. No numerical threshold for \(|g|\) is claimed here.

The integration segment \(\Gamma=t([-L,L])\) has moving endpoints. Replacing an original open core arc by this segment requires endpoint connector integrals. Those pieces belong in the exterior estimate; they are not identically zero. Likewise, this note does not bound configurations containing particles outside the local core, does not choose the global unitary-cycle coefficient, and does not by itself establish a pressure for the full physical index.

The result sought from constructive matrix theory cannot simply be substituted for these steps. Theorem II.1 of Krajewski–Rivasseau–Sazonov proves a uniform-\(N\) complex analyticity domain for a stable single-trace even monomial interaction. It does not state a theorem for arbitrary analytic double-trace kernels. [Primary paper](https://arxiv.org/html/1910.13261#S2). The phase lemma above uses a different input and does not assume that extension.
