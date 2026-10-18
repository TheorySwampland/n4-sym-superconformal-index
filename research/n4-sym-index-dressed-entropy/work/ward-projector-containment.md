# Bernstein containment for a contracted projector

The final nondegenerate super-Macdonald dual functional recovers the ordinary Macdonald coefficient after multiplication, even when an intermediate polynomial has zero super norm. Consequently the Bernstein–Cauchy expansion localizes every intermediate diagram to a subdiagram of the final spectral shape with at most the character-tail number of deleted cells. All lower-Durfee intermediate diagrams must be retained. This note gives the exact identity, its ordinary skew-Macdonald form, and a normalization at one common ambient rank. It does not bound the remaining low-degree skew contraction. These are new derivations awaiting review.

## Final coefficient functional

Use the notation of [ward-super-projector.md](ward-super-projector.md). In particular $t=u^{-1}$, $c=t/q$, $b_\theta=\langle P_\theta,P_\theta\rangle_{q,t}^{-1}$, and

$$
S_\theta=\phi_rP_\theta,
\qquad
\phi_r(p_m)=p_m(X)-c^{m/2}\frac{1-q^m}{1-t^m}p_m(Y).
$$

Fix a final shape $\lambda\vdash d$ of Durfee side $r\geq1$. Its algebraically continued super norm $\widehat n_\lambda=\widehat B_r(S_\lambda,S_\lambda)$ is nonzero at generic parameters. Define

$$
\ell_\lambda(H)
=\frac{\widehat B_r(H,S_\lambda)}{\widehat n_\lambda},
\qquad H\in\phi_r\Lambda.
\tag{1}
$$

Only the final norm occurs in (1). Orthogonality immediately gives

$$
\boxed{\quad \ell_\lambda(\phi_r f)=[P_\lambda]f.\quad}
\tag{2}
$$

Indeed, expand $f$ in the ordinary $P$ basis. Shapes outside the $(r,r)$ fat hook map to zero; shapes of smaller Durfee side have zero pairing with $S_\lambda$; the final $S_\lambda$ has norm $\widehat n_\lambda$. This argument uses the full superimage algebra before applying the pairing.

For a homogeneous $f_n\in\Lambda_n$ and any $\kappa$, the algebra-homomorphism property now proves

$$
\boxed{
\ell_\lambda(S_\kappa\,\phi_rf_n)
=[P_\lambda](P_\kappa f_n)
=0\quad\text{unless}\quad
\kappa\subseteq\lambda,\quad |\lambda/\kappa|=n.
}
\tag{3}
$$

The ordinary multiplication containment in (3) follows, for example, by expanding $f_n$ in products of the Macdonald complete functions $g_m$: each successive Pieri multiplication adds a horizontal strip and cannot remove a cell. The statement is independent of the chosen preimage of $\phi_rf_n$, since the kernel of $\phi_r$ is an ideal and (2) annihilates it.

The radical of the super pairing is a different object and is not an ideal. The vacuum has zero super norm for $r\geq1$, but $\ell_\lambda(1\cdot S_\lambda)=1$. More locally, take $\lambda=(r^r)$ and $\kappa=(r^{r-1},r-1)$. Then $\kappa$ has Durfee side $r-1$, yet the one-cell Pieri coefficient $[P_\lambda](P_\kappa p_1)$ is generically nonzero. Thus discarding lower-Durfee states before multiplication would already lose a degree-one contribution.

## Cauchy localization

Let $\mathcal B_r$ be the centered alphabet in [ward-superalphabet-character.md](ward-superalphabet-character.md). Its homogeneous Macdonald Cauchy expansion is

$$
\boxed{
h_N[\mathcal B_r]
=\sum_{\kappa\vdash N}b_\kappa
S_\kappa(X,Y)S_\kappa(X',Y').
}
\tag{4}
$$

Every $\kappa$ in the $(r,r)$ fat hook is included in (4), whether or not its super norm vanishes. The weights $b_\kappa$ are ordinary Macdonald inverse norms, not super inverse norms.

For $f\in\Lambda_n$, define Kronecker multiplication by its Frobenius characteristic through

$$
\mathsf K_f p_\nu=z_\nu[p_\nu]f\,p_\nu.
\tag{5}
$$

In particular, $\mathsf K_{s_\sigma}$ has diagonal character $\chi^\sigma$. Define ordinary skew functions by

$$
P_{\lambda/\kappa}=Q_\kappa^\perp P_\lambda,
\qquad
Q_{\lambda/\kappa}=P_\kappa^\perp Q_\lambda
=\frac{b_\lambda}{b_\kappa}P_{\lambda/\kappa},
\tag{6}
$$

where $\perp$ uses the ordinary bilinear $(q,t)$ scalar product. Equivalently, these $P$ skew functions satisfy the ordinary $P$ coproduct convention.

For $N+n=d$, equations (2)–(6) imply

$$
\boxed{
\begin{aligned}
\frac1{b_\lambda}
(\ell_\lambda\otimes\ell_\lambda)
\bigl(h_N[\mathcal B_r]f[\mathcal B_r]\bigr)
&=\sum_{\substack{\kappa\subseteq\lambda\\|\lambda/\kappa|=n}}
\frac{b_\kappa}{b_\lambda}
\left\langle
\mathsf K_fQ_{\lambda/\kappa},Q_{\lambda/\kappa}
\right\rangle_{q,t}\\
&=\sum_{\substack{\kappa\subseteq\lambda\\|\lambda/\kappa|=n}}
\frac{b_\lambda}{b_\kappa}
\left\langle
\mathsf K_fP_{\lambda/\kappa},P_{\lambda/\kappa}
\right\rangle_{q,t}.
\end{aligned}
}
\tag{7}
$$

There is no restriction $\operatorname{Durfee}(\kappa)=r$ and no division by a $\kappa$ super norm.

For a direct coefficient derivation, put

$$
v_{\lambda\kappa}(\nu)
=[P_\lambda](P_\kappa p_\nu)
=\langle p_\nu,Q_{\lambda/\kappa}\rangle_{q,t}.
$$

The $p_\nu$ term of $f[\mathcal B_r]$ contributes
$[p_\nu]f\,A_\nu v_{\lambda\kappa}(\nu)^2$, where $A_m=(1-t^m)/(1-q^m)$. Since $\langle p_\nu,p_\nu\rangle=z_\nu/A_\nu$, the sum of these contributions is exactly the first quadratic contraction in (7). The square is bilinear, not an absolute square. This proves (7) without estimating a transition matrix or resolving a degenerate super norm.

## Bernstein character identity

Let $\mu=(d-b,\tau)$, with $|\tau|=b$, and set

$$
f_j=e_j^{\perp_{\mathrm{Hall}}}s_\tau=s_{\tau/(1^j)},
\qquad n_j=b-j.
$$

Here the adjoint is for the Hall scalar product, unlike the Macdonald adjoints in (6). Bernstein creation and the unscaled projector formula give

$$
s_\mu=\sum_{j=0}^{\ell(\tau)}(-1)^j h_{d-b+j}f_j,
\qquad
Y_{\mu,\lambda}
=\frac1{b_\lambda}(\ell_\lambda\otimes\ell_\lambda)
s_\mu[\mathcal B_r].
$$

Consequently the fully localized identity is

$$
\boxed{
Y_{\mu,\lambda}(q,u)
=\sum_{j=0}^{\ell(\tau)}(-1)^j
\sum_{\substack{\kappa\subseteq\lambda\\|\lambda/\kappa|=b-j}}
\frac{b_\lambda}{b_\kappa}
\left\langle
\mathsf K_{s_{\tau/(1^j)}}P_{\lambda/\kappa},
P_{\lambda/\kappa}
\right\rangle_{q,u^{-1}}.
}
\tag{8}
$$

The $Q$ version in (7) is equally valid. The only symmetric functions inside each quadratic contraction now have degree $b-j$, even when $d$ and the arms or legs of $\lambda$ are arbitrarily large. The complete skew character remains intact; in particular its dimension bound $f^{\tau/(1^j)}\leq f^\tau$ is available for a later estimate.

## Common-rank normalization

For every $\theta$ in the $(r,r)$ fat hook, including lower-Durfee shapes and the vacuum, define

$$
s_r(\theta)=\#\{(i,j)\in\theta:i>r\},
\qquad
\bar b_\theta^{(r)}=c^{-s_r(\theta)}b_\theta.
\tag{9}
$$

This is an ordinary norm normalization at the same ambient rank $r$; it does not refer to the super norm of $\theta$. If $\kappa\subseteq\lambda$ and $|\lambda/\kappa|=n$, then

$$
\frac{b_\lambda}{b_\kappa}
=c^{s_r(\lambda)-s_r(\kappa)}
\frac{\bar b_\lambda^{(r)}}{\bar b_\kappa^{(r)}},
\qquad
0\leq s_r(\lambda)-s_r(\kappa)\leq n.
\tag{10}
$$

Fix $1/2\leq Q,U<1$ and an auxiliary radial Diophantine constant $c_0>0$ such that

$$
|m\log Q-n\log U|\geq\frac{c_0}{m+n}
\qquad(m,n\geq0,\ m+n>0).
\tag{11}
$$

There is $C_*=C_*(Q,U,c_0)$, independent of $r,d,\theta$, for which

$$
\boxed{
|\bar b_\theta^{(r)}|+
|\bar b_\theta^{(r)}|^{-1}
\leq e^{C_*r^4}(d+1)^{r^2}
\quad
(\theta\subseteq\lambda,\ |\lambda|=d).
}
\tag{12}
$$

The core/east/south proof of the normalization bound in [ward-super-projector.md](ward-super-projector.md) works with a partial core $\theta\cap(r^r)$ as well. There are at most $r^2$ core factors. Each costs at most $C_*(d+1)$ in either direction by (11). Outside the core, grouping by the bounded leg or arm produces $O(r^2)$ finite Pochhammer segments. For a segment with a fixed negative radial power of magnitude at most $r$, the logarithm of its upper bound and of its reciprocal lower bound is $O_*((r+1)^2)$. To obtain this estimate, split its geometric factors near the crossing of unit modulus: only $O_*(1)$ factors are close to one, their distance is at least $c_*/(r+1)$ by (11), and the remaining tails are geometric. The factors larger than one have total logarithm $O_*((r+1)^2)$. Multiplying the $O(r^2)$ segments proves (12). No full $r$-square is needed.

Since $|c|=(QU)^{-1}\leq4$, equations (10)–(12) imply

$$
\boxed{
\left|\frac{b_\lambda}{b_\kappa}\right|
\leq4^n e^{C_*r^4}(d+1)^{2r^2}
\qquad(\kappa\subseteq\lambda,\ |\lambda/\kappa|=n),
}
\tag{13}
$$

after enlarging $C_*$. The tail base $4$ is independent of the closing radii and of $r$. This is a pointwise auxiliary-torus estimate, not a holomorphy assertion for an individual projector.

## Intermediate count and remaining estimate

Both of the following counts are available:

$$
\boxed{
\#\{\kappa\subseteq\lambda:|\lambda/\kappa|=n\}
\leq\min\left\{(d+1)^{2r},\,
\mathcal Z(1/2)^{2r}2^n\right\}.
}
\tag{14}
$$

For the first, any diagram in the $(r,r)$ fat hook is determined by its first $r$ row lengths and first $r$ column lengths. For the second, $\lambda$ has at most $2r$ distinct positive row lengths. In each block of equal rows, the reversed sequence of removed row lengths is a partition. Ignoring the inequalities between different blocks embeds the possible removals into at most $2r$ independently colored partitions of total weight $n$. Their generating function is bounded by $\mathcal Z(z)^{2r}$; evaluating at $z=1/2$ gives (14).

Equations (8), (13), and (14) remove the zero-supernorm issue and localize both the ordinary normalization and the intermediate shape count. They leave the low-degree quantities

$$
\left\langle
\mathsf K_{s_{\tau/(1^j)}}P_{\lambda/\kappa},
P_{\lambda/\kappa}
\right\rangle_{q,u^{-1}}
$$

to be controlled while retaining $f^\tau$ and the signed intermediate sum. A tail base independent of the Durfee side cannot bound every separate local contraction, even at degree $d/2$ and zero south-degree difference, by [ward-spectral-rank-obstruction.md](ward-spectral-rank-obstruction.md). The exact containment and normalization above remain valid; the stronger estimate requires cancellation between intermediate shapes or an earlier full-trace recombination.
