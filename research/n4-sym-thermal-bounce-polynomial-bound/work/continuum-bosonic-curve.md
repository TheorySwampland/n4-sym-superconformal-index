# Continuum passage for the bosonic modular curve

The finite-mode theorem in [qubit-boson-sharp-curve.md](qubit-boson-sharp-curve.md) extends to the continuum CCR algebra of the free scalar ball. The approximation must preserve the symmetric weighted norm, rather than merely vacuum moments. An expected embedding into a von Neumann ultraproduct supplies this step. Bounded Weyl operators, smoothed in modular time, meet the analytic-representative hypotheses of the general ultraproduct theorem without invoking a bounded-field theorem at the excluded bosonic endpoint of a $q$-deformation.

The proof below uses the finite mixed-frequency, arbitrary-input theorem established in the linked note. It establishes the continuum estimate (10) of [bosonic-ou-transfer.md](bosonic-ou-transfer.md). The construction and its application to this curve are new derivations in this unit and remain subject to independent mathematical review.

## Statement

Let $K\subset\mathfrak h$ be a standard real subspace, with one-particle modular data

\[
s=J\delta^{1/2}=Je^{-k/2},\qquad JkJ=-k.
\tag{1}
\]

Assume $\mathfrak h$ is separable and $\ker k=0$. Let $M=\mathcal R(K)$ be its bosonic CCR von Neumann algebra on symmetric Fock space, with faithful vacuum state $\varphi$. For $0<\gamma<1$ put $r=2/(1-\gamma)$ and

\[
d_\gamma(\beta)
=\left[
\frac{\sinh((1-\gamma)\beta/4)}
{\sinh((1+\gamma)\beta/4)}
\right]^{1/2},
\qquad
d_\gamma(0)=\sqrt{\frac{1-\gamma}{1+\gamma}}.
\tag{2}
\]

The vacuum-preserving quasifree map $T_\gamma$ with one-particle contraction $d_\gamma(|k|)$ satisfies

\[
\boxed{
\|T_\gamma(A)\|_{r,\varphi}
\leq\|A\|_{2,\varphi},
\qquad A\in M,
}
\tag{3}
\]

where $\|A\|_{u,\varphi}=\|D_\varphi^{1/(2u)}A D_\varphi^{1/(2u)}\|_u$ is the symmetric Haagerup weighted norm. Its standard Hilbert-space implementation is $\Gamma(d_\gamma(|k|))$. Thus (3) is equivalent, by density of the symmetric embedding of $M$, to the all-vector assertion

\[
\boxed{
\|\Gamma(d_\gamma(|k|))\eta\|_{r,\mathrm{sym}}
\leq\|\eta\|_{\mathcal F_s(\mathfrak h)}.
}
\tag{4}
\]

The zero-eigenvalue restriction is harmless for the free conformal scalar ball. By geometric modular covariance its one-particle modular generator is unitarily equivalent to a wedge boost generator. In massless momentum coordinates with nonzero transverse momentum, the invariant measure is proportional to $d^2p_\perp\,d\theta$ and the boost translates the rapidity $\theta$. A translation generator on $L^2(\mathbb R,d\theta)$ has no zero eigenvector; the exceptional set $p_\perp=0$ has measure zero. The statement here does not require a separate mixed quantum/classical tensorization argument for a nonzero $\ker k$.

## Step-frequency algebra

Choose bounded odd Borel functions $g_n$ taking finitely many nonzero values on $\mathbb R\setminus\{0\}$, positive on $(0,\infty)$, such that $g_n(x)\to x$ for every $x\ne0$. For example, discretize $x>0$ to mesh $1/n$ after clipping it to $[1/n,n]$, and extend oddly. Set

\[
k_n=g_n(k),\qquad s_n=Je^{-k_n/2},
\qquad K_n=\operatorname{Fix}(s_n),
\qquad M_n=\mathcal R(K_n).
\tag{5}
\]

Every $K_n$ is standard on the same complex one-particle Hilbert space, with modular conjugation $J$ and modular generator $k_n$. All $M_n$ may therefore be represented on the same symmetric Fock space, with the same vacuum vector, although they are different subalgebras. Write $\varphi_n$ for the vacuum state of $M_n$.

At fixed $n$, the positive spectral subspaces of $k_n$ have only finitely many distinct frequencies. Choose orthonormal bases within them and pair each basis vector with its $J$-image. Increasing finite collections of these pairs give finite-dimensional reducing subspaces for both $k_n$ and $J$. Their CCR algebras are finite products of thermal oscillator algebras. Orthogonal projection onto a reducing subspace gives a vacuum-preserving conditional expectation onto that subalgebra. These subalgebras increase to $M_n$ and are modular invariant.

Apply the finite mixed-frequency theorem on every such finite product. The expectations preserve the symmetric $L^u$ embeddings and commute with the quasifree map. Density of their union in the standard $L^2$ space, followed by completion in $L^r$, proves

\[
\|T_n(A)\|_{r,\varphi_n}
\leq\|A\|_{2,\varphi_n},
\qquad A\in M_n,
\tag{6}
\]

where $T_n$ has one-particle contraction $d_\gamma(|k_n|)$. This step allows infinite multiplicity of each step frequency; it does not assume that $k$ itself has finite-dimensional reducing subspaces.

## Weyl approximation and modular smoothing

Let $P_+=\mathbf1_{(0,\infty)}(k)$. Every $h\in K$ has a unique expression

\[
h=\xi+Je^{-k/2}\xi,\qquad \xi=P_+h\in P_+\mathfrak h.
\tag{7}
\]

Define

\[
h_n=\xi+Je^{-k_n/2}\xi\in K_n.
\tag{8}
\]

On $P_+\mathfrak h$, the exponentials in (7)–(8) are contractions. Dominated spectral convergence gives, for every real $t$,

\[
h_n\to h,\qquad
e^{-itk_n}h_n\to e^{-itk}h,
\qquad
d_\gamma(|k_n|)h_n\to d_\gamma(|k|)h.
\tag{9}
\]

The Weyl convention is $\varphi(W(h))=e^{-\|h\|^2/2}$. The map $h\mapsto W(h)$ is strongly continuous in the common Fock representation. Hence Weyl words built from (9) converge strongly, together with their adjoints, and their vacuum moments converge. In particular, their symplectic phases converge. No exact symplectic identification between $K_n$ and $K$ is being assumed.

For $a>0$ introduce the bounded modular-time smoothing

\[
x_{n,a}(h)=\sqrt{\frac a\pi}
\int_{\mathbb R}e^{-at^2}W(e^{-itk_n}h_n)\,dt,
\qquad
x_a(h)=\sqrt{\frac a\pi}
\int_{\mathbb R}e^{-at^2}W(e^{-itk}h)\,dt.
\tag{10}
\]

The integrals are weak operator integrals. They have norm at most one and $x_{n,a}(h)\to x_a(h)$ strongly with adjoints. Modular translation shifts the scalar Gaussian kernel. Thus they are entire analytic elements and

\[
\boxed{
\|\sigma_z^{\varphi_n}(x_{n,a}(h))\|
\leq e^{a(\operatorname{Im}z)^2},
\qquad z\in\mathbb C,
}
\tag{11}
\]

uniformly in $n$. The same bound holds for $T_n(x_{n,a}(h))$, since $T_n$ is unital completely positive and commutes with the modular group.

Use finite $*$-polynomials in the smoothed generators and their real modular translates. If $A$ is such a polynomial, write $A_n$ for the corresponding polynomial in (10). The explicit quasifree formula

\[
T_n(W(f))=
\exp\left[-\frac12\bigl(\|f\|^2-
\|d_\gamma(|k_n|)f\|^2\bigr)\right]
W(d_\gamma(|k_n|)f)
\tag{12}
\]

and the Weyl product formula show that $T_n(A_n)\to T_\gamma(A)$ strongly with adjoints. One expands the finite products in (10), applies (12), and uses dominated convergence; all integration kernels are integrable and all Weyl factors have norm one. This proves convergence of every mixed $*$-moment of the approximants and their images. Finite products retain uniform bounds for their analytic continuations at $z=-i$.

## Expected embedding

Fix a free ultrafilter $\mathcal U$ and form the Groh–Raynaud ultraproduct $\mathcal A$ of the standard representations of $M_n$. Let $\psi=(\varphi_n)_{\mathcal U}$ be its normal ultraproduct state and let $p$ be its support. Let $\mathcal B\subset\mathcal A$ be the von Neumann algebra generated by the classes of all $A_n$ above and all $T_n(A_n)$, including their real modular translates.

The analytic bound (11), and its product version, imply that $p$ commutes with $\mathcal B$. The exact general result is [Nou, arXiv:math/0605790, Lemma 4.1, implication 1 to 5](https://arxiv.org/html/math/0605790v1#S4). It applies to arbitrary von Neumann algebras with faithful normal states; its statement has no restriction on a Gaussian deformation parameter. Compression $x\mapsto pxp$ is consequently multiplicative on $\mathcal B$.

The limiting mixed moments now define a faithful state-preserving isomorphism

\[
\iota:M\longrightarrow p\mathcal Bp,
\qquad
\iota(A)=p(A_n)_{\mathcal U}p,
\qquad
\iota(T_\gamma A)=p(T_n A_n)_{\mathcal U}p.
\tag{13}
\]

For clarity, algebraic relations need only be imposed after this compression: if a polynomial vanishes in $M$, its limiting squared norm under the state is zero, so its compression vanishes by faithfulness of $\psi|_{p\mathcal Ap}$. The resulting algebraic isomorphism extends normally by [Nou, Lemma 4.2](https://arxiv.org/html/math/0605790v1#S4). The smoothed Weyl operators generate $M$, because $x_a(h)\to W(h)$ strongly as $a\to\infty$.

The modular automorphism group of $\psi$ on $p\mathcal Ap$ is the compression of the ultraproduct modular action. The construction intertwines this action with $\sigma^\varphi$: real modular translates were included explicitly in the generator set and satisfy the moment convergence above. Hence $\iota(M)$ is modular invariant. Takesaki's theorem gives a $\psi$-preserving normal conditional expectation from $p\mathcal Ap$ onto $\iota(M)$, as in [Nou, Theorem 4.3](https://arxiv.org/html/math/0605790v1#S4).

## Preservation of the weighted norm

The expected, state-preserving inclusion in (13) induces isometries on symmetric Haagerup $L^u$ spaces. Under the canonical $L^u$ ultraproduct identification, density powers and bimodule multiplication are preserved. Consequently, for every polynomial $A$ in the core and every $1\leq u<\infty$,

\[
\begin{aligned}
D_\psi^{1/(2u)}\iota(A)D_\psi^{1/(2u)}
&\longleftrightarrow
\left(D_{\varphi_n}^{1/(2u)}A_n
D_{\varphi_n}^{1/(2u)}\right)_{\mathcal U},\\
\|A\|_{u,\varphi}
&=\lim_{n\to\mathcal U}\|A_n\|_{u,\varphi_n}.
\end{aligned}
\tag{14}
\]

The same statement applies to the images in (13). The primary norm identification is [Caspers, arXiv:1605.07435, Theorem 5.2 and Corollary 5.3](https://arxiv.org/html/1605.07435v2#S5), recovering Raynaud's $L^u$ ultraproduct theorem. Its prescription identifies roots of density functionals, and its canonical module structure gives the sandwiches in (14). The support corner is essential: $\psi$ need not be faithful on the full Groh–Raynaud ultraproduct.

Combining (6) and (14) yields

\[
\|T_\gamma A\|_{r,\varphi}
=\lim_{n\to\mathcal U}\|T_nA_n\|_{r,\varphi_n}
\leq\lim_{n\to\mathcal U}\|A_n\|_{2,\varphi_n}
=\|A\|_{2,\varphi}.
\tag{15}
\]

Finally, the smoothed Weyl algebra is ultraweakly dense in $M$, and its symmetric embedding is dense in the standard $L^2$ space. Equation (15) extends by completion to a contraction from this $L^2$ space to the symmetric $L^r$ target. Its action agrees with the quasifree map on the core, hence with $\Gamma(d_\gamma(|k|))$ on the standard representation. This proves (3)–(4).

The argument uses neither a formal limit of density matrices nor an identification of the varying local algebras by a finite-rank projection that commutes with the original continuous modular generator. The finite oscillator theorem, modular smoothing, expected embedding, and norm identification each supply a distinct necessary step.
