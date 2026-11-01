# Dimension-eight resonant block

## Result and scope

There is concrete vacuum mixing information for the first resonant block of the dimension-three probe. Leading supergravity data give nonzero mixing between normalized $\mathcal O_2\mathcal O_2$ and $\mathcal O_3\mathcal O_3$ species, with matrix elements of order $N^{-2}$. The dimension-eight thermal stress-pair vector has norm of order $c_N$. Their product can therefore give a finite continuation effect while resolved spectral coefficients grow like $c_N$.

The quantitative consequence below is conditional on a complete finite-$N$ cluster reproducing this fixed-dimension large-rank limit. Under explicitly stated cluster assumptions, its continuation and signed transport cost are $O(1)$, but its sharp dimension-cutoff norm is $\Omega(c_N)$. This is a fixed-block result and does not bound the full correlator. The supplied classical logarithm and the vacuum mixing formulas are leading supergravity inputs, not exact finite-rank thermal data.

## Vacuum mixing input

[Aprile, Drummond, Heslop and Paul, *Unmixing Supergravity*, arXiv:1706.08456v2](https://arxiv.org/html/1706.08456v2), §§5.1–5.3, resolve singlet long double-trace superprimaries. At classical twist $2t$ and spin $\ell$, use normalized generalized-free species

$$
\mathcal O_p\Box^{t-p}\partial^\ell\mathcal O_p,
\qquad p=2,\ldots,t.
$$

Their eigen-dimensions obey the source convention

$$
\Delta_{t,\ell,i}=2t+\ell+\frac{2}{N^2}\eta_{t,\ell,i}+\cdots,
\qquad
\eta_{t,\ell,i}=-\frac{2(t-1)_4(t+\ell)_4}{(\ell+2i-1)_6}.
$$

The ellipsis is not a rigorous rank-uniform remainder on the trajectory in problem 117. The source's normalized orthogonal mixing matrix $U$ has species rows $p$ and eigenoperator columns $i$. Define

$$
K_{t,\ell}=U\operatorname{diag}(\eta_i)U^{\mathsf T},
\qquad \Gamma_{t,\ell}=\frac{2K_{t,\ell}}{N^2}.
$$

Evaluating the explicit twist-six and twist-eight matrices in that source gives

$$
K_{3,0}=
\begin{pmatrix}
-30&90\sqrt{14}/7\\
90\sqrt{14}/7&-660/7
\end{pmatrix},
\qquad
K_{3,2}=
\begin{pmatrix}
-8&8\\
8&-44/3
\end{pmatrix},
$$

$$
K_{4,0}=
\begin{pmatrix}
-72&36\sqrt{14}&-16\sqrt{105}\\
36\sqrt{14}&-282&66\sqrt{30}\\
-16\sqrt{105}&66\sqrt{30}&-520
\end{pmatrix}.
$$

For example,

$$
U_{3,0}=\frac13
\begin{pmatrix}\sqrt2&\sqrt7\\-\sqrt7&\sqrt2\end{pmatrix},
\qquad
\eta_{3,0}=(-120,-30/7),
$$

directly reproduces the first matrix. The corresponding $p=2\leftrightarrow p=3$ entries are

$$
(\Gamma_{3,0})_{23}=\frac{180\sqrt{14}}{7N^2},
\qquad
(\Gamma_{3,2})_{23}=\frac{16}{N^2},
\qquad
(\Gamma_{4,0})_{23}=\frac{72\sqrt{14}}{N^2}.
$$

The off-diagonal signs use the source's bare-species phase convention. Changing an eigenoperator sign does not change $K$; changing a species sign changes the corresponding off-diagonal signs. These are actual leading vacuum mixing entries, rather than parameters fitted to a two-state model.

## Component embedding

The matrices above are superprimary data. The physical $TT$ and $\mathcal O_3\mathcal O_3$ resonance must also include superdescendants. The singlet component expansion in [Dolan and Osborn, hep-th/0112251v2](https://arxiv.org/abs/hep-th/0112251v2), §8, Eqs. (8.1), (8.7), (8.11), gives the following stress-accessible long families at bosonic dimension eight.

| Bosonic spin | Superprimary family $(\Delta_{\rm sp},\ell_{\rm sp})$ | Leading $\eta$ group |
| --- | --- | --- |
| $0$ | $(4,0)$ | $-8$ |
| $0$ | $(6,0)$ | $-120,-30/7$ |
| $0$ | $(6,2)$ | $-2$ |
| $0$ | $(8,0)$ | $-840,-30,-4$ |
| $2$ | $(4,0)$ | $-8$ |
| $2$ | $(6,0)$ | $-120,-30/7$ |
| $2$ | $(6,2)$ | $-2$ |
| $2$ | $(8,2)$ | $-20,-8/3$ |

These are seven and six anomalous-dimension groups, not complete state counts: distinct superdescendants can share one dimension. Protected groups have zero anomalous dimension. Other channels in $\mathcal O_3\times\mathcal O_3$ may occur, but do not acquire a leading $TT$ overlap from the stress-multiplet bottom $\mathcal O_2\times\mathcal O_2$ selection rule.

Within the displayed long families, the leading dimension ranges are

$$
8-\frac{1680}{N^2}\leq\Delta_{J=0}\leq8-\frac4{N^2},
\qquad
8-\frac{240}{N^2}\leq\Delta_{J=2}\leq8-\frac4{N^2}.
$$

Superconformal descendant maps act identically on the species index at leading order. Thus these matrices already establish $O(N^{-2})$ cross-species transport within the stress-accessible long double-trace sector. To obtain an individual normalized $TT\leftrightarrow[\mathcal O_3\mathcal O_3]_{m,J}$ number, one must still insert the component Clebsch coefficients, including protected components where appropriate. No one of the displayed $2\times2$ or $3\times3$ matrices is the complete bosonic resonance block.

## Thermal size

Let $\widehat T_{\mu\nu}$ have unit vacuum two-point coefficient and write

$$
\langle\widehat T_{\mu\nu}\rangle_\beta
=\beta^{-4}b_T B_{\mu\nu},
\qquad
B_{\mu\nu}=e_\mu e_\nu-\frac14\delta_{\mu\nu}.
$$

The stress Ward normalization and the leading black-brane pressure give $b_T=O(\sqrt{c_N})$ with nonzero leading coefficient. Fixed-order large-rank thermal factorization then gives a normalized no-derivative stress pair a thermal coefficient of order $c_N$.

This scaling can be checked before resolving supermultiplets. In the Gaussian large-rank tensor normalization, the symmetric traceless rank-two representation in four dimensions has dimension nine. Unit-normalized scalar and spin-two products can be taken as

$$
Q_0=\frac{:\widehat T_{\mu\nu}\widehat T_{\mu\nu}:}{\sqrt{18}},
\qquad
(Q_2)_{\mu\nu}=\frac1{\sqrt2}
\left(:\widehat T_{\mu\alpha}\widehat T_{\nu\alpha}:
-\frac14\delta_{\mu\nu}:\widehat T_{\alpha\beta}\widehat T_{\alpha\beta}:\right).
$$

Since $\operatorname{tr}B^2=3/4$ and $(B^2)_{\rm ST}=B/2$, factorization gives

$$
b_{Q_0}=\frac{b_T^2}{4\sqrt2}+o(c_N),
\qquad
b_{Q_2}=\frac{b_T^2}{2\sqrt2}+o(c_N).
$$

The $\sqrt2$ normalization of $Q_2$ follows from Wick contraction on the nine-dimensional symmetric traceless space; its unnormalized two-point coefficient is two. Resolving these products into orthonormal supermultiplet components preserves their total norm. Thus the leading stress-pair thermal vector is $O(c_N)$ even though its individual exact eigencomponents are not supplied by a Ward identity.

This reasoning uses fixed-order thermal factorization and the leading strong-coupling plasma state. It is not an exact finite-$N$ estimate. Ordinary thermal supersymmetry does not determine the remaining superdescendant one-point functions. All other leading thermal directions, all protected components, and their remainders must be included before applying a statement to a complete exact cluster.

## Classical logarithmic datum

The supplied [integer-dimension source](../input/arxiv-2510.20894v2/source/sections/blackbranev2.tex), equations `eq:a84`, `eq:a82`, `eq:a80`, gives

$$
\operatorname*{Res}_{\Delta_\phi=3}a_{8,4}=0,
\qquad
\operatorname*{Res}_{\Delta_\phi=3}a_{8,2}=\frac{\widetilde f_0^2}{1120},
\qquad
\operatorname*{Res}_{\Delta_\phi=3}a_{8,0}=-\frac{\widetilde f_0^2}{1120}.
$$

At zero spatial separation, the spin weights are $C_J^{(1)}(1)=J+1$. The aggregate residue is therefore $\widetilde f_0^2/560$. The source's regularization multiplies the residue by $-2\log z$. In the Schwarzschild black-brane convention $\widetilde f_0=\pi^4$, the dimension-eight term in the normalized classical $H$ is consequently

$$
H_{8,\rm cl}(z)=z^8\left(B+A\log z\right),
\qquad
A=-\frac{\pi^8}{280}\ne0.
$$

The finite constant $B$ is not fixed here. The displayed value of $A$ is a leading minimally coupled classical-scalar datum. Its use as a limit of a particular complete exact SYM spectral cluster is an additional matching assumption. It must not be inferred solely from the vacuum eigenvalue table.

The vacuum mixing explains how such a limit can occur. In a fixed family, leading thermal and probe species directions can be proportional to row two and row three of $U$, giving

$$
\sum_iU_{2i}U_{3i}=0,
\qquad
\sum_i\eta_iU_{2i}U_{3i}=(K_{t,\ell})_{23}\ne0.
$$

An $O(c_N)$ coefficient multiplying the first sum cancels. Multiplication by the dimension shift $2\eta_i/N^2$ leaves an $O(1)$ first centered moment. Component coefficients and thermal normalization determine the final weighted sum; the identities establish the mechanism within the actual vacuum mixing data.

## Conditional finite-cluster estimate

The following assumptions state exactly what is needed to pass from the leading data to a finite-$N$ block claim. Let $\mu_N=\sum_{\delta\in I_N}w_{\delta,N}\delta_\delta$ be the signed thermal OPE measure of a complete dimension interval $I_N\subset[8-h_N,8+h_N]$. One may use $w_{\delta,N}=a_{\delta,N}$, or $a_{\delta,N}r_0^\delta$ for a fixed allowed radius. Equal exact dimensions are grouped as in the problem.

* The interval is a complete cluster: no eigenstate in the interval is omitted because it was labeled a different OPE sector or supermultiplet.
* Its width satisfies $h_N\leq K/c_N$.
* Its total mass $S_N=\sum w_{\delta,N}$ is bounded.
* Its total variation satisfies $V_N=\sum|w_{\delta,N}|\leq K'c_N$.
* Its first centered moment $m_{1,N}=\sum(\delta-8)w_{\delta,N}$ tends to a nonzero $A_0$. Matching the unweighted classical block above would give $A_0=A$; weighting by $r_0^\delta$ changes this limit to $r_0^8A$.

The total-variation assumption follows from spectral Cauchy–Schwarz if the complete cluster has thermal-vector norm $O(c_N)$ and probe-vector norm $O(1)$:

$$
\sum_\delta|\langle E_\delta\Psi,E_\delta u\rangle|
\leq\left(\sum_\delta\|E_\delta\Psi\|^2\right)^{1/2}
\left(\sum_\delta\|E_\delta u\|^2\right)^{1/2}.
$$

For fixed complex $t$, Taylor's formula now gives

$$
\sum_\delta w_{\delta,N}e^{t\delta}
=e^{8t}\left[S_N+t\,m_{1,N}+R_N(t)\right],
\qquad
|R_N(t)|\leq\frac{|t|^2}{2}e^{|t|h_N}h_N^2V_N=O(c_N^{-1}).
$$

At the requested branch, $t=\log r_b+3\pi i/4$ for the unweighted measure. Thus this entire resonant block is $O(1)$ under the assumptions. The estimate does not divide by the separation between individual eigenvalues.

A corresponding signed transport estimate follows by pairing positive and negative mass inside the interval. Write their total masses as $P_N$ and $Q_N$. The unmatched mass is $|S_N|$, and the paired mass is $\min(P_N,Q_N)\leq V_N/2$. Every transport distance is at most $2h_N$. For $t=-\epsilon+i\theta$, the mean-value estimate

$$
|e^{tx}-e^{ty}|
\leq |t|\,|x-y|e^{-\epsilon(8-h_N)}
$$

therefore bounds the paired contribution by

$$
2h_N|t|e^{-\epsilon(8-h_N)}\min(P_N,Q_N)=O(1).
$$

Including unmatched mass preserves $O(1)$. A relative-distance cost with denominator at least $8-h_N$ is likewise bounded by $|S_N|+2h_N\min(P_N,Q_N)/(8-h_N)=O(1)$.

In contrast, define the within-cluster sharp partial-sum norm

$$
M_{\rm block,N}=\sup_{x\in I_N}
\left|\sum_{\delta\leq x,\ \delta\in I_N}w_{\delta,N}\right|.
$$

Summation by parts on $[8-h_N,8+h_N]$ gives

$$
|m_{1,N}|\leq h_N|S_N|+2h_NM_{\rm block,N}.
$$

Since $m_{1,N}\to A_0\ne0$, this forces $M_{\rm block,N}=\Omega(c_N)$. A local partial sum is the difference of two global partial sums. Consequently the full sharp-cutoff norm obeys

$$
M_{\rm full,N}\geq\frac{|m_{1,N}|-h_N|S_N|}{4h_N}
=\Omega(c_N).
$$

Thus a nonzero classical resonant logarithm, together with the stated exact cluster scaling, entails a fixed-dimension enhancement of the sharp cutoff norm. This is compatible with bounded continuation and bounded transport cost. It does not refute a polynomial bound on either the full cutoff norm or the requested endpoint.

## Block transport and isolation

The actual vacuum matrices also support a direct operator formulation. On a complete invariant block, let $P,Q$ be orthogonal projectors with $P+Q=I$, put $D_0=PDP+QDQ$, and set $V=D-D_0$. For example, $P$ can select the bare stress species and $Q$ all remaining species, including $p=4$ where it occurs. If $D,D_0\geq d_{\min}$ and $t=-\epsilon+i\theta$, Duhamel's formula gives

$$
\|Pe^{tD}Q\|
\leq |t|e^{-\epsilon d_{\min}}\|PDQ\|.
$$

Within the displayed leading double-trace families, $\|PDQ\|=O(N^{-2})$. Pairing a thermal stress-pair vector of norm $O(c_N)$ with a probe vector of norm $O(1)$ gives an $O(1)$ cross contribution. Same-sector contributions, protected pieces, and all remainders still need their own estimates; the formula is not a bound on a selectively truncated exact thermal observable.

If a complete exact cluster is separated from all neighboring dimensions by a fixed gap, its spectral projector has norm one, and a fixed enclosing Riesz contour has resolvent bounded by the inverse exterior gap. Shrinking internal level splittings do not create a projector cost when the whole cluster is retained. The supplied leading double-trace spectrum motivates this organization but does not prove the required full finite-$N$ gap or closure along $\lambda_N=\sqrt N$.

## Remaining task

The source data settle the leading vacuum mixing scale and exhibit nonzero entries relevant to dimension eight. The following pieces remain unproved for the exact thermal sequence.

* Complete control of the spectral interval, including protected components, coincident superdescendants, other long channels, higher-trace states, and their mixing. The displayed eigenvalue groups are not a complete exact interval.
* Bounds on all thermal components and on corrections to fixed-order thermal factorization. A vacuum mixing matrix does not determine ordinary thermal one-point functions.
* Remainder estimates justifying $h_N=O(c_N^{-1})$, $V_N=O(c_N)$, bounded $S_N$, and the nonzero moment limit simultaneously on the chosen joint rank/coupling trajectory.
* Uniform control of the sum over growing dimension. No finite collection of blocks, including this first resonance, establishes the full polynomial proposition.

The immediate useful conclusion is methodological and quantitative: actual SYM vacuum data support organizing this resonance as one complete block. Under the natural but still additional finite-$N$ cluster assumptions, retaining its cancellations costs $O(1)$ whereas resolving it by a sharp dimension cutoff costs at least one power of $c_N$.
