# Hall normalization at smaller endpoint deficit

Date: 2026-10-20. The character-dimension contraction extends from maximal endpoint deficit $\delta=b$ to every $0\leq\delta\leq b$, with the sole additional factor $\binom b\delta$. This closes the smaller-deficit gap for every fixed loss depth. In particular, all paths losing boxes only from the first row, together with the diagonal, have contracted transition mass at most $(-U;U)_\infty6^b p(d)\dim\mu$. Their complete grand-fugacity contribution has a base independent of the Hall radius. These are new derivations awaiting review; unrestricted loss depth remains open.

## Intersection contraction

Let $\mu=(d-b,\tau)$, $|\tau|=b$, fix $\alpha\vdash d$, and fix a partition $\eta\subseteq\alpha$ with $|\alpha/\eta|=\delta\leq b$. Then

$$
\boxed{
\sum_{\substack{\beta\vdash d\\\alpha\cap\beta=\eta}}
g_{\mu,\alpha,\beta}\,f^{\beta/\eta}
\leq
\binom db f^\tau\binom b\delta f^{\alpha/\eta}
\leq
2^b\binom b\delta f^\mu f^{\alpha/\eta}.
}
\tag{1}
$$

Here $f^{\lambda/\nu}$ denotes the dimension of the skew representation, equivalently its number of standard tableaux. The exact-intersection condition is part of the assertion. The last inequality is the established [hook-dimension comparison](ward-hall-finite-tail.md#completion-of-the-bound).

Put $m=d-b$. Pieri's rule makes $[\mu]$ a constituent of $\operatorname{Ind}_{S_m\times S_b}^{S_d}(\mathbf1\otimes[\tau])$. Restriction and Frobenius reciprocity therefore give

$$
g_{\mu,\alpha,\beta}
\leq
\sum_{\substack{\kappa\subseteq\eta\\|\kappa|=m}}
\sum_{\rho,\sigma\vdash b}
c_{\kappa,\rho}^{\alpha}
c_{\kappa,\sigma}^{\beta}
g_{\tau,\rho,\sigma}.
\tag{2}
$$

The hypothesis $\alpha\cap\beta=\eta$ ensures that every common $m$-cell subshape $\kappa$ lies inside $\eta$. All terms in (2) are nonnegative.

Branching gives $f^{\beta/\eta}\leq f^\beta/f^\eta$. After making this replacement, enlarge the sum over $\beta$ to every partition of $d$. The two ordinary representation-dimension identities

$$
\sum_{\beta\vdash d}c_{\kappa,\sigma}^{\beta}f^\beta
=\binom db f^\kappa f^\sigma,
\qquad
\sum_{\sigma\vdash b}g_{\tau,\rho,\sigma}f^\sigma
=f^\tau f^\rho
\tag{3}
$$

then show that the left side of (1) is at most

$$
\frac{\binom db f^\tau}{f^\eta}
\sum_{\substack{\kappa\subseteq\eta\\|\kappa|=m}}
f^\kappa f^{\alpha/\kappa}.
\tag{4}
$$

The remaining factor is controlled before replacing any tableau dimension by a factorial. Split a standard tableau of $\alpha/\kappa$ into its $\delta$ cells in $\alpha/\eta$ and its $b-\delta$ cells in $\eta/\kappa$. Recording the set of labels used in the first piece and standardizing both pieces gives an injection, so

$$
f^{\alpha/\kappa}
\leq\binom b\delta
f^{\alpha/\eta}f^{\eta/\kappa}.
\tag{5}
$$

Finally, the branching dimension identity for $[\eta]$ is

$$
\sum_{\substack{\kappa\subseteq\eta\\|\kappa|=m}}
f^\kappa f^{\eta/\kappa}=f^\eta.
\tag{6}
$$

Substituting (5) and (6) into (4) proves (1). In particular, the sum over the residual $b-\delta$ common cells creates no degree-dependent or factorial factor.

## Source shape in a fixed number of rows

For fixed $\alpha$, let $\eta$ vary over the intersections for which the removed shape $\alpha/\eta$ has $\delta$ cells, all in the first $K$ rows. Then

$$
\boxed{
\sum_{\substack{\eta\subseteq\alpha,\ |\alpha/\eta|=\delta\\
\alpha/\eta\text{ lies in rows }1,\ldots,K}}
f^{\alpha/\eta}\leq K^\delta.
}
\tag{7}
$$

Read each standard removal tableau in decreasing label order. It specifies a valid chain of $\delta$ corner removals from $\alpha$, each in one of the first $K$ rows. The word of row choices determines both the chain and the tableau, and there are at most $K^\delta$ such words. Thus (1) can be summed over these intersections with only the exponential expense $K^\delta$.

For a Hall path whose positive-loss prefix length never exceeds $K$, rows strictly below $K$ never decrease, so every endpoint loss belongs to the first $K$ rows. The fixed-depth history encoding in [the bounded-loss-depth note](ward-hall-bounded-loss-depth.md), together with (1) and (7), therefore covers every deficit $\delta\leq b$. The remaining unrestricted-depth issue is distinct from the smaller-deficit issue settled here.

## First-row-loss path sum

Write $\mathcal M^{(1)}_\mu(z;U)$ for the sum over Schur paths with positive-loss prefix length one at every transition, including the diagonal path, of

$$
z^j g_{\mu,\alpha,\beta}
\left\|\prod_{t=1}^{j}
[s_{\lambda^{(t)}}]T_us_{\lambda^{(t-1)}}\right\|_U,
\qquad z\geq0.
$$

For a path of deficit $\delta\geq1$, its intersection is $\eta=\alpha-\delta e_1$, so $f^{\alpha/\eta}=1$. The [tableau-normalization construction](ward-hall-tableau-normalization.md#first-row-loss-sector) gives at most $\binom{\delta-1}{j-1}f^{\beta/\eta}$ paths of length $j$. The complete transition coefficients have the form $-u^a(1-u^h)$, and their positive gap exponents $h$ strictly decrease along such a path. Hence their product norm costs at most the single factor

$$
A(U)=(-U;U)_\infty,
\qquad 0\leq U<1.
\tag{8}
$$

For fixed deficit the weighted composition sum is

$$
\sum_{j=1}^{\delta}
\binom{\delta-1}{j-1}z^j
=z(1+z)^{\delta-1}.
\tag{9}
$$

Apply (1), sum over $1\leq\delta\leq b$, and sum the $p(d)$ initial shapes. The diagonal mass is at most $p(d)f^\mu$. Thus

$$
\boxed{
\mathcal M^{(1)}_\mu(z;U)
\leq p(d)f^\mu
\left[
1+A(U)\,2^b\frac{z}{1+z}
\bigl((2+z)^b-1\bigr)
\right].
}
\tag{10}
$$

For $b=0$ the second term is zero. Since $A(U)\geq1$, (10) implies the simpler universal-base bound

$$
\boxed{
\mathcal M^{(1)}_\mu(z;U)
\leq A(U)\,[2(2+z)]^b\,p(d)f^\mu.
}
\tag{11}
$$

At $z=1$ this gives $\mathcal M^{(1)}_\mu(1;U)\leq A(U)6^b p(d)f^\mu$. The more precise positive-length contribution is $A(U)2^{b-1}(3^b-1)p(d)f^\mu$.

## Entire fugacity consequence

Let $X_\mu^{(1)}$ denote the part of the complete width expansion obtained by keeping the diagonal and precisely those Schur paths with positive-loss prefix length one at every transition. This is a specified part of the full Hall trace, not a claim about the omitted paths. The [entire scalar bound](ward-hall-grand-valuation.md#scalar-divided-difference) gives

$$
\|\mathcal F_{w_0,\ldots,w_j}\|_{\rho,U}
\leq\frac{\rho^j}{(U;U)_j}
(-\rho(1+U);U)_\infty
\leq\frac{\rho^j}{(U;U)_\infty}
(-\rho(1+U);U)_\infty.
$$

Using (11) with $z=\rho$ proves, for every finite $\rho\geq0$ and $0\leq U<1$,

$$
\boxed{
\|X_\mu^{(1)}\|_{\rho,U}
\leq
\frac{(-U;U)_\infty
(-\rho(1+U);U)_\infty}{(U;U)_\infty}
\,[2(2+\rho)]^b\,p(d)\dim\mu.
}
\tag{12}
$$

The tail base $2(2+\rho)$ is independent of the Hall radius and the external degree. The proof keeps the source and target skew-tableau dimensions through the induced-character contraction; the residual-tail sum cancels by (6). It does not require coefficient positivity of the full Hall trace.
