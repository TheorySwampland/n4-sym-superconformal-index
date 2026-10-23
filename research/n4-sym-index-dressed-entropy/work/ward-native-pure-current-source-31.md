# Pure current source concentration

Date: 2026-10-23. The relative current homology of the complete free fundamental source is concentrated in degree zero for every rank and source order. The proof uses separate global Weyl filtrations of the positive and negative source tensors, together with global/local Weyl orthogonality. It does not assume that arbitrary tensor products have a global Weyl filtration. Generic diagonal specialization of the source coordinates does not preserve this concentration. The cited primary statements, dual-weight and determinant conventions, and degreewise filtration argument have been independently checked.

## Source and Euler character

Let $N\ge2$, $V=\mathbb C^N$, $\mathfrak g=\mathfrak{sl}_N$, and

$$
T_r=V[z_1]\otimes\cdots\otimes V[z_r],\qquad
T_r^\dagger=V^*[w_1]\otimes\cdots\otimes V^*[w_r],\qquad
E_r=T_r\otimes T_r^\dagger.
$$

Each polynomial coordinate has degree one. The current action is

$$
(Xt^m)e
=\left(\sum_{i=1}^r z_i^mX^{(i)}
-\sum_{j=1}^r w_j^m(X^{\mathsf T})^{(j)}\right)e.
\tag{1}
$$

The symbol $\dagger$ in $T_r^\dagger$ means the positive-degree fundamental dual current module. It is not the restricted graded dual of $T_r$.

Write

$$
C_k(E_r)=\left(\Lambda^k(t\mathfrak g[t])\otimes E_r\right)_{\mathfrak g}.
$$

Its Euler character is

$$
\begin{aligned}
\chi_h C_\bullet(E_r)
&=\frac1{(1-h)^{2r}}
\int_{U(N)}|p_1(Z)|^{2r}
\operatorname{PE}\!\left[-\frac h{1-h}\operatorname{ad}_{\mathfrak{sl}_N}\right]dU\\
&=\frac{\mathcal S_{N,r}(0,h,0)}{(1-h)^{2r}}.
\end{aligned}
\tag{2}
$$

For the second equality, $\operatorname{End}V=\operatorname{ad}_{\mathfrak{sl}_N}\oplus\mathbf1$ and $\operatorname{PE}[-h/(1-h)]=(h;h)_\infty$ cancel the native external factor $(h;h)_\infty^{-1}$. All chain spaces in a fixed $h$-degree are finite-dimensional. The constant scalar group acts trivially on the balanced source, so the $U(N)$ projection agrees with the constant $\mathfrak{sl}_N$ projection.

## Global Weyl pair lemma

Let $W(\lambda)$ and $W_{\mathrm{loc}}(\lambda)$ be the global and local Weyl modules for $\mathfrak g[t]$. Let $A_\lambda$ denote the polynomial parameter algebra of $W(\lambda)$, and let $I_\lambda$ be its positive-degree ideal. We use two primary results:

* [Kato–Loktev, Theorem 2.2(1)](https://arxiv.org/pdf/1712.03508#page=9) gives global/local Ext orthogonality. Equivalently, by dualizing the relative chain complex,

    $$
    H_i\!\left(\mathfrak g[t],\mathfrak g;
    W(\lambda)\otimes W_{\mathrm{loc}}(\mu)\right)
    =\begin{cases}
    \mathbb C,&i=0,\ \lambda=-w_0\mu,\\
    0,&\text{otherwise}.
    \end{cases}
    \tag{3}
    $$

* The global Weyl module is free over $A_\mu$, and $W(\mu)/I_\mu W(\mu)=W_{\mathrm{loc}}(\mu)$; see [Kato–Loktev, Theorems 1.5 and 1.8](https://arxiv.org/pdf/1712.03508#page=6).

Filter $W(\mu)$ by $I_\mu^jW(\mu)$. Freeness gives an isomorphism of $\mathfrak g[t]$-modules

$$
I_\mu^jW(\mu)/I_\mu^{j+1}W(\mu)
\cong
W_{\mathrm{loc}}(\mu)\otimes
I_\mu^j/I_\mu^{j+1},
\tag{4}
$$

where the second tensor factor has trivial current action. This follows from multiplication $W(\mu)\otimes_{A_\mu}(I_\mu^j/I_\mu^{j+1})$ and the fact that $I_\mu$ annihilates that factor; a splitting of the global Weyl module as a current module is not being asserted.

Apply the induced filtration to the relative chain complex of $W(\lambda)\otimes W(\mu)$. Since every generator of $I_\mu$ has positive degree, this filtration has finite length in every fixed total $h$-degree. Equation (3) makes the homology of the associated graded complex vanish in every positive homological degree. The resulting degreewise finite spectral sequence therefore proves

$$
\boxed{
H_i\!\left(\mathfrak g[t],\mathfrak g;
W(\lambda)\otimes W(\mu)\right)=0
\quad(i>0).
}
\tag{5}
$$

The degree-zero group is zero unless $\lambda=-w_0\mu$. In the matching case its graded dimension is $\operatorname{Hilb}A_\mu$. This pair lemma does not claim that $W(\lambda)\otimes W(\mu)$ itself has a global Weyl filtration.

## Tensor source theorem

[Feigin–Khoroshkin–Makedonskyi, Theorem 4.11](https://arxiv.org/pdf/1906.03290#page=22) gives a current Schur–Weyl filtration of $V[t]^{\otimes r}$ whose sections are

$$
W^{\mathfrak{gl}_N}(\lambda)\otimes_{A_\lambda}K_\lambda,
\qquad \lambda\vdash r,\quad \ell(\lambda)\le N.
\tag{6}
$$

Here $K_\lambda$ is the global Kato module, free over $A_\lambda$ by their Corollary 4.9(ii). As a current module, each section is consequently a graded direct sum of global Weyl modules. The rank condition in their Theorem 4.3 concerns the equivalence of categories; the filtration in Theorem 4.11 follows from Theorem 3.2 with an auxiliary space and applies to arbitrary $N,r$.

There is a harmless determinant factor when restricting (6) to $\mathfrak{sl}_N[t]$. Their definition (1.5) explicitly gives

$$
\left.W^{\mathfrak{gl}_N}(\lambda)\right|_{\mathfrak{sl}_N[t]}
\cong W^{\mathfrak{sl}_N}(\bar\lambda)\otimes B_{\lambda_N},
\qquad
\operatorname{Hilb}B_b=\frac1{(h;h)_b},
\tag{7}
$$

with trivial special-linear action on $B_b$. Thus $T_r$ has a degreewise locally finite filtration by shifted special-linear global Weyl modules. Applying the diagram automorphism $X\mapsto-X^{\mathsf T}$ gives the same assertion for $T_r^\dagger$.

Filter the two tensor factors separately. The associated sections of $E_r$ are graded direct sums of pairs $W(\lambda)\otimes W(\mu)$. Their positive relative homology vanishes by (5). Another degreewise finite filtration argument yields

$$
\boxed{
H_i(\mathfrak{sl}_N[t],\mathfrak{sl}_N;E_r)=0
\quad\text{for every }i>0,\ N\ge2,\ r\ge0.
}
\tag{8}
$$

Consequently the pure-axis normalized source is the Hilbert series of an actual coinvariant space:

$$
\boxed{
\frac{\mathcal S_{N,r}(0,h,0)}{(1-h)^{2r}}
=\operatorname{Hilb}H_0(\mathfrak{sl}_N[t],\mathfrak{sl}_N;E_r).
}
\tag{9}
$$

This supplies a categorical interpretation of the pure-axis positivity already contained in the [Whittaker source theorem](ward-native-whittaker-thermal-axis-30.md). For $N=1$ the special-linear algebra is zero and the statement follows directly from $E_r=\mathbb C[z,w]$.

## Failure under generic diagonal specialization

Let $a\in\mathbb C^*$ be an arbitrary numeric scalar, and impose $w_i=a z_i$ for all $i$. The resulting module is

$$
E_r/(w_i-a z_i:1\le i\le r)
\cong X_a^{\otimes r},
\qquad X_a=\operatorname{End}V\otimes\mathbb C[z],
$$

with action

$$
Tt^m\cdot(Xz^k)=(TX-a^mXT)z^{k+m}.
\tag{10}
$$

Each equation is homogeneous of degree one and is a regular element on every chain term before specialization. Therefore the Euler character after imposing all $r$ equations is

$$
\chi_h C_\bullet(X_a^{\otimes r})
=\frac{\mathcal S_{N,r}(0,h,0)}{(1-h)^r},
\tag{11}
$$

independently of $a$. The [exact finite-rank calculation](ward-native-coxeter-heat-source-30.md) at $N=3,r=3$ gives

$$
\mathcal S_{3,3}(0,h,0)=(1-h)^3(6+h-h^2).
$$

Hence

$$
\boxed{
\chi_h C_\bullet(X_a^{\otimes3})=6+h-h^2
\quad(N=3),
}
\tag{12}
$$

whose coefficient of $h^2$ is negative. Some odd relative homology is therefore nonzero for every $a$, including generic $a$ not a root of unity. Equivalently, the coordinate equations in this specialization cannot be a regular sequence on the source coinvariant module from (9). Pure current concentration does not survive arbitrary endpoint identifications.

Equation (12) concerns a tensor power of $X_a$. It does not identify the homology of its symmetric-power summand, and it does not exclude cancellations after including both odd-letter sectors and the mixed quantum-plane relation. The generic three-parameter normalized positivity problem therefore remains open. The usable conclusion is (8), together with an exact restriction on attempts to extend it by diagonal base change.
