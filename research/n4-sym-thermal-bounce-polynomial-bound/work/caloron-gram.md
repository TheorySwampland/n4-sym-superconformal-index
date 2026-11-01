# Caloron spectator Gram factor

## Result

At fixed ADHM size $\rho$, the spectator fermion Gram matrix and the spectator bosonic orientation Gram matrix of the trivial-holonomy Harrington–Shepard caloron equal their zero-temperature counterparts. Their thermal-to-vacuum Jacobian ratios are therefore exactly one in the same collective coordinates. They supply no additional factor $f(\rho/\beta)^{N-2}$.

This statement includes the background-gauge projection and spectator–core orthogonality. It does not evaluate the core Gram matrix, the nonzero-mode determinant, or the complete one-loop thermal measure. In particular it does not establish a cancellation between spectator saturation and a proposed thermal mass term.

## Fermion block

Embed the caloron in the first two color rows. For each Weyl flavor, take spectator ADHM data

\[
\mu_{u,i}=s_i\nu_u,\qquad
\bar\mu_{i,u}=s_i\bar\nu_u,\qquad
\mathcal M'=0,
\qquad
s_i=(-1)^i,
\qquad u=3,\ldots,N.
\tag{1}
\]

Because $w$ has support only in rows $1,2$, both $\bar w\mu$ and $\bar\mu w$ vanish. The fermionic ADHM constraints are therefore satisfied without an induced lower block. The simultaneous chain-index shift changes the sign of (1), so the physical modes are antiperiodic. These are actual spectator modes, not a projection of the periodic supersymmetry modes.

The Corrigan overlap follows from the local identity in [Dorey et al., hep-th/9901128v3, equations (2.10) and (2.63)](https://arxiv.org/pdf/hep-th/9901128). The asymptotic projector is $P_\infty=\operatorname{diag}(\mathbf1_N,0)$, so the overlap weight is

\[
P_\infty+1=\operatorname{diag}(2\mathbf1_N,\mathbf1_{2K}).
\tag{2}
\]

For upper-block data alone, the finite-chain bilinear overlap per cell is thus

\[
\begin{aligned}
\frac1K\mathcal B_K(\nu,\nu')
&=-\frac{\pi^2}{K}\sum_{i=0}^{K-1}\sum_{u=3}^N
\left(s_i\bar\nu_u\,s_i\nu'_u
+s_i\bar\nu'_u\,s_i\nu_u\right)\\
&=-\pi^2\sum_{u=3}^N
\left(\bar\nu_u\nu'_u+\bar\nu'_u\nu_u\right).
\end{aligned}
\tag{3}
\]

This is the Grassmann bilinear convention of the cited identity. The positive Hermitian Gram matrix obtained with a consistent charge-conjugation convention is likewise the BPST Gram matrix. In particular, the conclusion about its thermal ratio is independent of this conventional overall normalization.

The direct periodic Corrigan identity gives the same result: [Kraan, hep-th/9811179, equations (58), (64), and (67)](https://arxiv.org/pdf/hep-th/9811179), together with the antiperiodic replica construction and overlap in [García Pérez–González-Arroyo–Sastre, 0905.0645, equations (7.3) and (7.6)](https://arxiv.org/pdf/0905.0645). On the doubled circle, the spacetime overlap and the number of cells both double, so no extra factor of two remains per original period. Restoring the physical period likewise introduces no new factor when the same dimensionful ADHM coordinates are used.

Spectator–core fermion overlaps vanish: the spectator upper block has color support $3,\ldots,N$, the core upper block has support $1,2$, and the spectator lower block is zero. This remains true in the weighted overlap (2). Consequently a change of the core Gram matrix cannot induce a spectator Schur-complement factor. The Berezin Jacobian ratio is one for all four Weyl flavors, whether one works with the original $\nu,\bar\nu$ coordinates or transforms both the thermal and vacuum calculations to the same normalized basis.

## Bosonic orientation block

Let a spectator orientation variation be represented by

\[
c_i=\delta w,
\qquad Y=\delta a'=0,
\qquad \delta w_{u\dot\alpha}=0\quad(u=1,2),
\tag{4}
\]

with $c_i$ independent of the chain index, as required for a periodic bosonic mode. Since

\[
w^\dagger c=c^\dagger w=0
\tag{5}
\]

for every pair of chain indices, both the linearized ADHM constraint and the horizontal/background-gauge condition vanish. The compensating ADHM gauge parameter can be taken to be zero. Thus the simple upper-block variation is already horizontal; no uncomputed gauge projection changes its norm.

Kraan's normalized periodic metric, equations (48) and (55)–(67) of the cited source, then gives

\[
g_{\rm spec}=\operatorname{tr}_2(c^\dagger c).
\tag{6}
\]

Writing $\delta w=\rho B$, this is

\[
g_{\rm spec}=\rho^2\operatorname{tr}(B^\dagger B),
\qquad
-\int_{\rm cell}\operatorname{tr}_N
(\delta A_\mu\delta A_\mu)
=4\pi^2\rho^2\operatorname{tr}(B^\dagger B).
\tag{7}
\]

An overall $g_{\rm YM}^{-2}$, and any common real-coordinate normalization factor, must be included consistently in the collective-coordinate convention; neither depends on the thermal period. Kraan uses period one. Restoring $\beta$ multiplies the physical $L^2$ metric by $\beta^2$, while its dimensionless upper-block coordinate is $c/\beta$, so the two factors cancel in (7).

There are $4(N-2)$ real spectator orientation directions. Their metric-volume factor is therefore

\[
J_{{\rm B},{\rm spec}}
\propto(4\pi^2\rho^2)^{2(N-2)}
\tag{8}
\]

in the displayed $L^2$ convention, times a period-independent coordinate density. The core size and internal $SU(2)$ variations have upper support in rows $1,2$; translations have lower ADHM variation $Y$. Both are orthogonal to (4) in the Corrigan metric. A period-dependent core block therefore does not feed into (8).

Global $SU(N)$ rotation transports this horizontal decomposition over the orientation orbit. Its stabilizer is $SU(N-2)\times U(1)$, up to the usual discrete identifications, and the associated group-volume and coordinate factors do not depend on $\beta$. Thus the global orientation integral introduces no hidden thermal factor raised to $N-2$.

## Limit of the conclusion

The result is a zero-mode normalization statement. It removes one possible rank-enhanced thermal factor from the measure calculation but leaves the nonzero-mode determinant and the finite-dimensional core metric untouched. Whether a spectator Grassmann-saturation factor cancels a term in that determinant must be decided using the actual determinant coefficient and the same conventions; it is not a consequence of the Gram identities alone.
