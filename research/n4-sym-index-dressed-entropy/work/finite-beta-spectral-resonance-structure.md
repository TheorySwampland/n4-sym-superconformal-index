# Exact scalar spectral resonance structure

Date: 2026-10-20. At a nonzero scalar source, every maximal consecutive \(q\)-string of Fredholm zeros is finite. Its fixed-fugacity source orders form an explicit quadratic sequence. If every spectral zero in the string is simple, a nontrivial string contains exactly two zeros, and their scaled contact is quadratic. A string of three or more zeros requires spectral multiplicity.

These are restrictions on the actual scalar operator, not a geometric-spectrum ansatz. They do not exclude doublet resonances or eigenvalue collisions on the benchmark source ray. In fact, a construction near \(q=0\) produces exact resonances at other nonzero complex sources, ruling out a source-independent cyclicity argument.

## Definition and exact identity

Fix \(0<|q|<1\), put \(d=1-q\), and use

$$
A_q(t)=D_qT(e^{t(z+z^{-1})}),\qquad
\tau(s,t)=\det(1+sA_q(t)).
\tag{1}
$$

The equivalent circle operator and its source are

$$
K_t(\theta,\phi)
=\frac{f_t(\theta)f_t(\phi)}
{1-qe^{i(\theta-\phi)}},
\qquad
f_t(\theta)=e^{t\cos\theta}.
$$

The determinant is entire in \(s,t\), with \(\tau(0,t)=1\). The bilinear scalar Toda identity, with the normalization derived in [finite-beta-spectral-zero-flow.md](finite-beta-spectral-zero-flow.md), is

$$
\boxed{
\frac{d^2}{4}
\left[
\tau\tau_{tt}-\tau_t^2+\frac1t\tau\tau_t
\right]
+q\tau^2
=q\,\tau(qs,t)\tau(s/q,t).
}
\tag{2}
$$

The apparent singularity at \(t=0\) is removable because \(\tau\) is even in \(t\). The arguments below concern \(t_0\ne0\), where its coefficients are ordinary holomorphic functions.

No fixed \(s\) makes \(\tau(s,t)\) identically zero as a function of \(t\). Indeed,

$$
\tau(s,0)=(-s;q)_\infty.
$$

If this is nonzero, the assertion is immediate. Otherwise \(s=-q^{-j}\) for a unique \(j\ge0\). The corresponding simple eigenvalue germ obeys

$$
\lambda_j(t)
=q^j+
\frac{q^j(1-q^{j+1})}
{((j+1)!)^2(1-q)^{2j+2}}t^{2j+2}
+O(t^{2j+4}),
\tag{3}
$$

as proved by the boundary expansion in the preceding note. Its displayed coefficient is nonzero. Since the other Fredholm factors are nonzero at \(s=-q^{-j},t=0\), the fixed-\(s\) determinant also has a nonzero source coefficient. Thus every source zero used below has finite order.

## Finite string and source order

At a fixed \(t_0\ne0\), take a maximal consecutive string

$$
s_a=q^as_*,\qquad 1\le a\le L,
$$

such that

$$
\tau(s_a,t_0)=0,\qquad
\tau(s_0,t_0)\tau(s_{L+1},t_0)\ne0.
\tag{4}
$$

Multiplicity as a zero of \(s\mapsto\tau(s,t_0)\) is unrestricted in this section. Define its source orders by

$$
m_a=\operatorname{ord}_{t=t_0}\tau(s_a,t),
\qquad m_0=m_{L+1}=0.
$$

Then

$$
\boxed{
m_a=a(L+1-a),\qquad 1\le a\le L.
}
\tag{5}
$$

To prove this, write \(\delta=t-t_0\) and

$$
\tau(s_a,t)=c_a\delta^{m_a}+O(\delta^{m_a+1}),
\qquad c_a\ne0.
$$

The first two terms in the differential bracket in (2) have leading term

$$
\tau\tau_{tt}-\tau_t^2
=-m_ac_a^2\delta^{2m_a-2}
+O(\delta^{2m_a-1}).
$$

The \(t^{-1}\tau\tau_t\) term has higher order because \(t_0\ne0\), and \(q\tau^2\) has higher order as well. Comparing the nonzero leading orders on the two sides of (2) gives

$$
2m_a-2=m_{a-1}+m_{a+1}.
\tag{6}
$$

The unique solution with the two zero boundary values is (5).

Every maximal consecutive string is finite. In the direction \(s\mapsto qs\), an infinite string would accumulate at \(s=0\), contradicting \(\tau(0,t_0)=1\). If a string extended infinitely in the other direction, start at its finite endpoint and apply (6) to its sequence of positive finite source orders. With \(m_0=0\) and \(m_1=M\), the recurrence gives

$$
m_a=aM-a(a-1).
$$

This becomes nonpositive for sufficiently large \(a\), again a contradiction. Neither this finiteness statement nor (5) assumes a simple spectrum.

## Simple resonance is a doublet

Suppose every spectral zero in (4) is simple. Let \(\rho_a(t)\) be its analytic continuation, with \(\rho_a(t_0)=s_a\). Local factorization at a simple zero gives

$$
\boxed{
\operatorname{ord}_{t=t_0}(\rho_a(t)-s_a)=m_a.
}
\tag{7}
$$

Then

$$
\boxed{
L=1\quad\text{or}\quad L=2.
}
\tag{8}
$$

Here \(L=1\) means that the zero has no exact \(q\)-neighbor. Thus every nontrivial consecutive resonance packet consisting entirely of simple eigenvalues is a doublet.

### Endpoint proof

Assume \(L>2\). Equations (5) and (7) imply

$$
\operatorname{ord}(\rho_1-s_1)=L,\qquad
\operatorname{ord}(\rho_2-s_2)=2L-2>L.
$$

Since \(s_2=qs_1\), the moving gap

$$
g(t)=q\rho_1(t)-\rho_2(t)
$$

therefore has order \(L\).

On the other hand, evaluate (2) at the moving zero \(s=\rho_1(t)\). Differentiating \(\tau(\rho_1(t),t)=0\) gives

$$
\tau_t(\rho_1(t),t)
=-\rho_1'(t)\tau_s(\rho_1(t),t).
$$

Consequently,

$$
-\frac{d^2}{4}
\rho_1'(t)^2\tau_s(\rho_1(t),t)^2
=q\,\tau(q\rho_1(t),t)
\tau(\rho_1(t)/q,t).
\tag{9}
$$

The factor \(\tau_s(\rho_1(t),t)\) is nonzero near \(t_0\). The second shifted factor on the right is nonzero at \(t_0\) by maximality. Simplicity at \(s_2\) makes the remaining factor a nonvanishing analytic factor times \(g(t)\). Hence

$$
\operatorname{ord}g
=2\operatorname{ord}\rho_1'
=2L-2,
$$

contradicting \(\operatorname{ord}g=L\). This proves (8).

The endpoint argument needs only simplicity at the first two sites. Applying it at both ends gives a more local statement: if \(L\ge3\), at least one of \(s_1,s_2\) is a multiple spectral zero, and at least one of \(s_{L-1},s_L\) is a multiple spectral zero.

### Quadratic contact

For a simple doublet, (5) gives \(m_1=m_2=2\). Thus both spectral zero branches have nonzero quadratic drift at \(t_0\). Equation (9) then yields

$$
\boxed{
\operatorname{ord}_{t=t_0}
\bigl(q\rho_1(t)-\rho_2(t)\bigr)=2.
}
\tag{10}
$$

The corresponding eigenvalue branches also have quadratic drift and quadratic \(q\)-scaled contact. The resonance is isolated in the source variable.

There is a direct explanation for the even order of a simple resonance. Use the bilinear pairing

$$
\langle u,v\rangle_{\mathrm b}
=\int_{\mathbb T}u(\theta)v(\theta)\,
\frac{d\theta}{2\pi},
$$

let \(J\psi(\theta)=\psi(-\theta)\), and choose an analytic right eigenvector \(\psi\) at a simple eigenvalue \(\lambda\). The source overlap in the rank-one determinant residue is

$$
\alpha=
\frac{\langle f,\psi\rangle_{\mathrm b}^2}
{\langle J\psi,\psi\rangle_{\mathrm b}},
\tag{11}
$$

with nonzero denominator. If \(\rho=-1/\lambda\), the exact residue identity is

$$
\boxed{
\tau(q\rho,t)
=
\frac{\tau_s(\rho,t)}
{\lambda^2\langle J\psi,\psi\rangle_{\mathrm b}}
\langle f,\psi\rangle_{\mathrm b}^{\,2}.
}
\tag{12}
$$

All displayed factors outside the square are analytic and nonzero near the simple eigenvalue. This square forces an even order whenever the neighboring zero is simple. The endpoint argument above strengthens the resulting parity condition to the doublet restriction.

## Collision without a shifted neighbor

Suppose \(s_0\) is a spectral zero of multiplicity \(r\ge2\) at \(t_0\ne0\), and

$$
\tau(qs_0,t_0)\tau(s_0/q,t_0)\ne0.
\tag{13}
$$

Equation (2) at this point gives

$$
\boxed{
\tau_t(s_0,t_0)^2
=-\frac{4q}{(1-q)^2}
\tau(qs_0,t_0)\tau(s_0/q,t_0)\ne0.
}
\tag{14}
$$

Thus the determinant is transverse in the source direction, even though it has a multiple zero in fugacity. Holomorphic implicit inversion, or Weierstrass preparation, gives

$$
(s-s_0)^r
=
-\frac{r!\,\tau_t(s_0,t_0)}
{\partial_s^r\tau(s_0,t_0)}
(t-t_0)
\left[1+O\!\left((t-t_0)^{1/r}\right)\right]
\tag{15}
$$

along the local zero branches. In particular, continuation around \(t_0\) cyclically permutes the \(r\) branches.

This is an exact local consequence if such a collision occurs. It neither proves that a collision occurs on the benchmark ray nor excludes one. The spectral flow is compatible with this branching, so it cannot by itself furnish a global labeling barrier.

## Actual resonance at another complex source

A blanket assertion that every nonzero scalar source has no \(q\)-neighbor resonance is false. The following construction uses the actual circle operator.

Allow \(q\) to vary near zero. Its kernel is analytic in \(q,t\) in trace norm for \(|q|<1\). At \(q=0\),

$$
K_{0,t}=f_t\otimes f_t,\qquad
\lambda_0(t)=I_0(2t),\qquad
\psi_0(t)=f_t.
$$

Choose a positive zero \(a\) of \(J_1\), and put \(t_*=ia/2\). Then

$$
I_1(2t_*)=iJ_1(a)=0,\qquad
I_0(2t_*)=J_0(a)\ne0.
\tag{16}
$$

The existence and simplicity of positive \(J_1\) zeros, and the absence of common nonzero zeros of \(J_0,J_1\), are recorded in [DLMF §10.21(i)](https://dlmf.nist.gov/10.21.i). The displayed relations between \(I_n(ix)\) and \(J_n(x)\) also follow directly from their power series.

The nonzero eigenvalue at \((q,t)=(0,t_*)\) is isolated and simple. Its Riesz projection therefore supplies an analytic eigenvalue \(\lambda(q,t)\) and an analytic eigenvector \(\psi(q,t)\), chosen so that \(\psi(0,t)=f_t\). Define

$$
\mu(q,t)=\langle f_t,Z\psi(q,t)\rangle_{\mathrm b}.
$$

At \(q=0\),

$$
\mu(0,t)=I_1(2t).
$$

The modified Bessel derivative identity gives

$$
\partial_t\mu(0,t_*)
=2I_1'(2t_*)
=2I_0(2t_*)\ne0.
\tag{17}
$$

Here \(I_1'(x)=I_0(x)-I_1(x)/x\), as in [DLMF §10.29](https://dlmf.nist.gov/10.29). The analytic implicit-function theorem now produces \(t(q)\), with \(t(0)=t_*\ne0\), such that \(\mu(q,t(q))=0\).

The exact displacement identity reads

$$
KZ-qZK=f\otimes(fZ).
$$

Applying it to this eigenvector yields

$$
\boxed{
K_{q,t(q)}\,Z\psi
=q\lambda(q,t(q))\,Z\psi.
}
\tag{18}
$$

For every sufficiently small nonzero \(q\), the actual operator therefore has the distinct nonzero eigenvalues \(\lambda\) and \(q\lambda\) at the nonzero source \(t(q)\).

This also obstructs universal cyclicity of the constant Hardy vector. A nonzero eigenfunction of \(K\) has the form \(\psi=fF\) with \(F\in H^2\). The descendant \(Z\psi=f(zF)\) in (18) corresponds to an eigenfunction of \(A_q(t)\) whose constant coefficient vanishes. The symmetric bilinear form on Hardy space

$$
\mathcal B(F,G)
=\int_{\mathbb T}
e^{t(z+z^{-1})}F(z^{-1})G(z)\,\frac{dz}{2\pi iz}
$$

is nondegenerate: its Toeplitz matrix is
\(T(e^{t(z+z^{-1})})=e^{tS^*}e^{tS}\), which is boundedly invertible. It makes \(A_q(t)\) symmetric. For the descendant eigenfunction \(F_1=zF\), the nonzero left eigenfunctional \(\mathcal B(F_1,\cdot)\) annihilates the constant vector, because

$$
\mathcal B(F_1,1)
=\mathcal B(1,F_1)
=(A_q(t)F_1)(0)
=q\lambda F_1(0)=0.
$$

It therefore annihilates every iterate \(A_q(t)^n1\), so \(1\) is not cyclic for these parameters.

The construction lies near \(q=0\) and an imaginary source. It makes no assertion about the balanced fifth-root sequence or its physical source ray.

## Actual collision at another complex source

There are also actual double eigenvalue collisions at nonzero complex sources. Choose a positive zero \(b\) of \(J_0\), and now set

$$
t_*=\frac{ib}{2},\qquad a=I_1(2t_*)\ne0.
$$

The Bessel zero properties used above again ensure \(a\ne0\). Introduce

$$
q=h^2,\qquad t=t_*+h\eta,\qquad s=\frac zh.
$$

Writing \(\tau(s,t)=\sum_{n\ge0}e_n(q,t)s^n\), the principal-minor expansion of \(D_qT(e^{t(z+z^{-1})})\) gives

$$
e_1=\frac{I_0(2t)}{1-q},\qquad
e_2=q\bigl(I_0(2t)^2-I_1(2t)^2\bigr)+O(q^2),
$$

$$
e_n(q,t)=q^{n(n-1)/2}\widetilde e_n(q,t),
\qquad n\ge3,
$$

with analytic \(\widetilde e_n\) near \(q=0\). The power is the minimum sum of \(n\) distinct nonnegative Fourier indices. Uniform convergence after the substitution follows, for \(r=|q|\), from

$$
|e_n(q,t)|
\le
\frac{\|T(e^{t(z+z^{-1})})\|^n r^{n(n-1)/2}}
{(r;r)_n}.
$$

Consequently the rescaled determinant extends analytically through \(h=0\) and satisfies

$$
\mathcal F(h,z,\eta)
:=\tau(z/h,t_*+h\eta)
=1+2a\eta z-a^2z^2+O(h).
\tag{19}
$$

The terms with \(n\ge3\) begin at order \(h^3\). At \(h=0\), the simultaneous equations \(\mathcal F=\mathcal F_z=0\) have the two solutions

$$
(\eta,z)=(i,i/a),\qquad(-i,-i/a).
$$

At either solution the Jacobian of \((\mathcal F,\mathcal F_z)\) with respect to \((\eta,z)\) has determinant \(-4a^3z\ne0\). The implicit-function theorem therefore gives exact double spectral zeros for every sufficiently small \(h\ne0\), with

$$
\boxed{
t_\pm(h)=t_*\pm ih+O(h^2),\qquad
s_\pm(h)=\frac{\pm i/a+O(h)}h.
}
\tag{20}
$$

They are exactly double because \(\mathcal F_{zz}\to-2a^2\ne0\), and they are transverse in the source because \(\mathcal F_\eta\to2az\ne0\). Thus they have the square-root monodromy in (15). Equation (2) also shows that their two shifted determinant values are nonzero. This rules out a source-independent no-collision theorem for the actual scalar operator. As with (18), it is a small-\(q\) construction away from the benchmark ray.

## Benchmark scope

All finite-string and collision statements apply at each actual

$$
q_N=e^{2\pi i/5}e^{-\beta/N^2},\qquad
\beta=\frac{\pi}{\sqrt{15}},
$$

with \(t=Nc\ne0\). If a consecutive exact \(q_N\)-string consists of simple eigenvalues, it is an isolated doublet. A longer exact string entails spectral multiplicity near both ends.

These restrictions concern exact \(q_N\)-relations. They give no quantitative separation from a near resonance, no control of a crossing in eigenvalue modulus, and no exclusion of the collision mechanism (15) along the physical ray. Consequently they do not select the rank-\(N\) branch or prove its proposed local geometric ratio. Those require a uniform continuation or quantization result for the actual operator.
