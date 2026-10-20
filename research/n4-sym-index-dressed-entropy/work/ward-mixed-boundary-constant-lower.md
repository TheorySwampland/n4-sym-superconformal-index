# A lower bound for the mixed-boundary constant

The all-mode estimate has an essential singularity in its compact parameter. An explicit one-box transition gives

$$
\log K_Q\geq
\frac{\pi^2}{8(-\log Q)}
-O\!\left(\log\frac1{1-Q}\right)
\qquad(Q\uparrow1).
\tag{1}
$$

This rules out making the existing one-mode constant subexponential in the reciprocal closing gap. It does not give a lower bound of the same size per source mark in a complete multiplication word: the norm factors in a repeated word telescope.

## Exact transition

Use the ordinary Macdonald norm factor and the normalized multiplication operator from [the all-mode estimate](ward-macdonald-allmode.md):

$$
b_\lambda(q,t)=
\prod_{s\in\lambda}
\frac{1-q^{a(s)}t^{l(s)+1}}
{1-q^{a(s)+1}t^{l(s)}},
\qquad
T_1=
\sqrt{\left|\frac{1-t}{1-q}\right|}
\mathsf B^{-1/2}M_{p_1}\mathsf B^{1/2},
\quad
\mathsf B_{\lambda\lambda}=|b_\lambda|.
\tag{2}
$$

Fix $0<Q<1$ and take

$$
q=-iQ,\qquad t=i.
\tag{3}
$$

Let

$$
\kappa_n=(n,n-1,\ldots,1),
\qquad
\lambda_n=(n+1,n-1,\ldots,1).
\tag{4}
$$

The coefficient of $P_{\lambda_n}$ in $p_1P_{\kappa_n}$ is one. This is the first-row one-box Pieri coefficient: its column contains no older cell, so its Pieri product is empty.

Only the hooks in the first row change. An older first-row cell has $a=l$ with $a=0,\ldots,n-1$ in $\kappa_n$, and its arm increases by one in $\lambda_n$. The new cell has norm factor $(1-t)/(1-q)$, which cancels the scalar normalization in (2). Hence

$$
|T_{1,\lambda_n\kappa_n}|^2
=
\prod_{a=0}^{n-1}
\left|
\frac{(1-q^a t^{a+1})(1-q^{a+2}t^a)}
{(1-q^{a+1}t^a)(1-q^{a+1}t^{a+1})}
\right|.
\tag{5}
$$

At (3), one has $q^at^a=Q^a$. The factors with an imaginary argument telescope, while the two real factors remain:

$$
\boxed{
|T_{1,\lambda_n\kappa_n}|^2
=
\sqrt{\frac{2}{1+Q^{2n}}}
\prod_{a=0}^{n-1}\frac{1+Q^{a+2}}{1-Q^{a+1}}
=
\sqrt{\frac{2}{1+Q^{2n}}}
\frac{(-Q^2;Q)_n}{(Q;Q)_n}.
}
\tag{6}
$$

All factors in this calculation are nonzero. Thus no root-of-unity continuation is required for this particular transition.

## Closing-gap asymptotic

Suppose $K_Q$ is any constant satisfying

$$
\sup_{|q|\leq Q,\ |t|=1}
\|T_1:\Lambda_d\longrightarrow\Lambda_{d+1}\|
\leq K_Q\sqrt{d+1}
\qquad(d\geq0).
\tag{7}
$$

Since $|\kappa_n|=n(n+1)/2$, the single matrix entry in (6) implies

$$
K_Q\geq
\frac{|T_{1,\lambda_n\kappa_n}|}
{\sqrt{n(n+1)/2+1}}.
\tag{8}
$$

Put $\varepsilon=-\log Q$ and choose $n=\lceil\varepsilon^{-2}\rceil$. The difference between the logarithm of the finite product in (6) and the corresponding infinite product is

$$
O\!\left(\frac{e^{-\varepsilon n}}{\varepsilon}\right).
\tag{9}
$$

For the infinite product,

$$
\begin{aligned}
\log\frac{(-Q^2;Q)_\infty}{(Q;Q)_\infty}
&=
\sum_{k\geq1}
\bigl[\log(1+e^{-\varepsilon k})
-\log(1-e^{-\varepsilon k})\bigr]
-\log(1+Q)
\\
&=
\frac1\varepsilon
\int_0^\infty
\bigl[\log(1+e^{-x})-\log(1-e^{-x})\bigr]\,dx
O\!\left(\log\frac1\varepsilon\right)
\\
&=
\frac{\pi^2}{4\varepsilon}
O\!\left(\log\frac1\varepsilon\right).
\end{aligned}
\tag{10}
$$

The sum-integral error follows from monotonicity; the logarithmic singularity at zero contributes only the displayed logarithmic error. Expanding the two logarithms and integrating term by term gives

$$
\int_0^\infty\log(1+e^{-x})\,dx=\frac{\pi^2}{12},
\qquad
\int_0^\infty-\log(1-e^{-x})\,dx=\frac{\pi^2}{6}.
$$

Taking the square root in (6) divides (10) by two. Dividing by the degree factor in (8) costs $O(\log(1/\varepsilon))$, because $n\asymp\varepsilon^{-2}$. This proves (1).

In particular, there is no replacement for the all-mode theorem with
$\log K_Q=o((1-Q)^{-1})$ and the same normalization and uniformity.

## Complete-word limitation

The lower bound concerns a worst-case one-step operator norm. It must not be multiplied independently over consecutive marks.

For example, start at a fixed partition $\kappa$ and add $r$ boxes successively to its first row. Write $\lambda^{(j)}$ for the intermediate partition. Every raw first-row Pieri coefficient is one, and therefore

$$
\prod_{j=1}^r
|T_{1,\lambda^{(j)}\lambda^{(j-1)}}|^2
=
\left|\frac{1-t}{1-q}\right|^r
\left|\frac{b_\kappa}{b_{\lambda^{(r)}}}\right|.
\tag{11}
$$

The large interface factor exhibited in (6) is paid through the endpoint norm ratio in (11), not independently at every step. The corresponding matrix coefficient of $p_1^r$ also has only this path: an intermediate lower-row addition could not be removed before reaching the final shape.

Thus (1) does not disprove a universal-base bound for a complete source, a grouped multiplication word, or a character trace. Those estimates could retain precisely the telescoping that the product of separate one-mode bounds discards.

Moving the compact-parameter loss from a closing tangential radius to a thermal radius is consequently not a cost-free solution. A finite-radius argument based on that move needs either a quantitatively sharp reciprocal-gap constant or additional cancellation at the complete-source level.
