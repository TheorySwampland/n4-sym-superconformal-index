# Positive-weight Koszul rigidity

Date: 2026-10-23. This elementary graded lemma identifies the first possible positive Koszul homology degree after the regular zero-mode equations have been contracted. It does not require the remaining coefficient ring to be regular or reduced.

## Lemma

Let $R=\bigoplus_{d\ge0}R_d$ be a nonnegatively graded commutative ring, and let $f_1,\ldots,f_m$ be homogeneous elements with strictly positive integral weights $w_j$. Write

$$
K_m=K_R(f_1,\ldots,f_m),\qquad
\mu_i(K_m)=\inf\{d:H_i(K_m)_d\ne0\},
$$

where the Koszul generator for $f_j$ has weight $w_j$ and $\inf\varnothing=\infty$. Then, if $H_1(K_m)\ne0$,

$$
\boxed{\quad \mu_i(K_m)\ge\mu_1(K_m)+i-1\qquad(i\ge1).\quad}
\tag{1}
$$

If $H_1(K_m)=0$, every positive Koszul homology group vanishes. In particular, if some positive Koszul homology exists, its smallest weight is attained in $H_1$, and no $H_i$ with $i\ge2$ occurs at that weight.

More generally, if all $w_j\ge w>0$, the right side of (1) can be replaced by $\mu_1(K_m)+(i-1)w$.

## Proof

Adjoining the last Koszul generator is a mapping cone. Consequently there is a homogeneous short exact sequence

$$
0\longrightarrow
H_i(K_{m-1})/f_mH_i(K_{m-1})
\longrightarrow H_i(K_m)
\longrightarrow
\operatorname{Ann}_{H_{i-1}(K_{m-1})}(f_m)(-w_m)
\longrightarrow0.
\tag{2}
$$

The shift convention means that an element of weight $d$ in the annihilator contributes weight $d+w_m$ in the last term.

If $H_1(K_{m-1})$ is nonzero, its smallest-weight component survives the quotient by $f_m$, because multiplication by $f_m$ strictly raises weight. The injection in (2) for $i=1$ therefore gives

$$
\mu_1(K_m)\le\mu_1(K_{m-1}).
\tag{3}
$$

Assume (1) for $K_{m-1}$ and take $i\ge2$. The left term of (2) starts no earlier than $\mu_1(K_{m-1})+i-1$. The right term starts no earlier than

$$
\mu_{i-1}(K_{m-1})+w_m
\ge\mu_1(K_{m-1})+i-2+w_m
\ge\mu_1(K_{m-1})+i-1.
$$

Together with (3), this proves (1). If instead $H_1(K_{m-1})=0$, induction says that every positive homology group of $K_{m-1}$ vanishes, so (2) gives $H_i(K_m)=0$ for $i\ge2$. This also handles the initial case $m=1$. The same induction with $w_m\ge w$ proves the stronger version.

## Application to the shifted equation

The zero-mode equations $X_0Y_0-\kappa Y_0X_0$ form a regular sequence at generic $\kappa$. Contracting their Koszul complex replaces the coefficient ring by its zero-mode quotient with the higher matrix modes still adjoined. This ring is nonnegatively graded by loop weight. Every remaining coefficient of

$$
X(t)Y(at)-\kappa Y(t)X(bt)
$$

has strictly positive loop weight, so the lemma applies to any finite set of these coefficients. No complete-intersection assumption on this quotient ring is used.

The argument also applies to the full collection of modes, interpreted degree by degree. Only finitely many equations have weight at most any given bound. Equations of larger weight cannot change homology below that bound. Adjoining positive-weight equations cannot increase the least weight of a nonzero $H_1$, by (3). Thus a finite truncation with nonzero positive Koszul homology forces nonzero $H_1$ in the full complex at some finite loop weight.

For a separate Hochschild–Serre argument, the useful consequence is the following precise input: if $d$ is the least loop weight of positive Koszul homology, then $H_1$ is nonzero at weight $d$ and $H_i$ vanishes in every loop weight below $d+i-1$. The passage from this input to framed current cohomology requires its own grading and spectral-sequence check.
