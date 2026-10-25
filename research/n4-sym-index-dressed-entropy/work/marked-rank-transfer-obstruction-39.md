# Ordinary-rank transfer and the marked boundary hierarchy

Date: 2026-10-25. Batch 39. The exploration entry was reread in full. The complete-source marked coefficient has an exact rank-step hierarchy, but this hierarchy introduces a boundary occupation observable. A finite character calculation proves that even the coefficient with $(N,r)=(1,2)$ cannot be a source-independent scalar linear combination of ordinary-rank indices. This obstruction survives Gaussian contraction. It does not exclude nonlinear identities, source-dependent coefficients, inserted observables, or an identity confined to the physical one-parameter source curve. No signed growing-superrank bound is obtained here.

## Complete-source notation

Use the character formula proved in [batch 37](marked-gaussian-hook-coefficient-37.md):

$$
W_\lambda(f)=\sum_{\mu\vdash|\lambda|}\frac{\chi^\lambda(\mu)^2}{z_\mu}f_\mu,
\qquad
C(f)=\prod_{m\ge1}(1-f_m),
$$

$$
r_N(\lambda)=\#\{i:\lambda_i-i\ge N\},
\qquad
a_{N,r}(f)=C(f)\sum_{r_N(\lambda)=r}W_\lambda(f).
\tag{1}
$$

The corresponding ordinary index is

$$
Z_M(f)=\sum_{\ell(\lambda)\le M}W_\lambda(f),
\qquad R_M(f)=C(f)Z_M(f)=a_{M,0}(f).
\tag{2}
$$

Transposition does not change $W_\lambda$, so the length cutoff in (2) can equally be a width cutoff. Treat $f_m$ as independent variables of weighted degree $m$ when comparing source identities. Every homogeneous degree is finite. The fixed-hook convergence from batch 37 also makes (1) meaningful at every geometrically decaying complete source, including the physical source.

## Exact boundary recurrence

Define the boundary occupation coefficient, for $r\ge1$, by

$$
b_{N,r}(f)
=C(f)\sum_{\substack{r_N(\lambda)=r\\\lambda_r=N+r}}W_\lambda(f),
\qquad b_{N,0}(f)=0.
\tag{3}
$$

The Maya positions $\lambda_i-i$ strictly decrease with $i$. Consequently, a partition with $r_N(\lambda)=r$ has an occupied position exactly at $N$ if and only if $\lambda_r=N+r$. Raising the threshold from $N$ to $N+1$ decreases its particle count by one precisely in this case. This gives the coefficientwise identity

$$
\boxed{
a_{N+1,r}-a_{N,r}=b_{N,r+1}-b_{N,r}
\qquad(N,r\ge0).
}
\tag{4}
$$

The sums defining each $b_{N,r}$ are restricted fixed-hook sums, so the same absolute convergence argument as for (1) proves (4) for the complete physical source. No infinite sum in $r$ is exchanged with a Gaussian integral.

In particular,

$$
b_{N,1}=R_{N+1}-R_N.
\tag{5}
$$

Thus ordinary-rank data determine the first boundary flux. The next rank-step equation already asks for $b_{N,2}$. The formal generating version is

$$
\sum_{r\ge0}(a_{N+1,r}-a_{N,r})u^r
=(1-u)\sum_{r\ge1}b_{N,r}u^{r-1}.
\tag{6}
$$

Equation (6) is only a formal identity in the mark until its series converge. It supplies no mark radius. The new boundary observable in (3) is a restriction on an interior row of the partition, which ordinary gap probabilities do not directly encode.

## Contracted obstruction at source degree six

For a weighted source polynomial or formal series $P$, define the finite coefficient functional

$$
\begin{aligned}
\mathcal L(P)={}&-6[f_6]P-40[f_5f_1]P+16[f_4f_2]P\\
&-18[f_3^2]P+48[f_3f_2f_1]P.
\end{aligned}
\tag{7}
$$

The following exact identities hold:

$$
\boxed{\mathcal L(Z_M)=0\quad\text{for every }M\ge0,}
\qquad
\boxed{\mathcal L(a_{1,2}/C)=6.}
\tag{8}
$$

Here is a small character-table proof. For a cycle type $\mu\vdash6$, put

$$
Q_M(\mu)=\sum_{\substack{\lambda\vdash6\\\ell(\lambda)\le M}}\chi^\lambda(\mu)^2.
$$

The five rows needed in (7) are as follows. They follow directly from the Murnaghan–Nakayama recursion; the values are integers.

| $\mu$ | $z_\mu$ | $Q_1$ | $Q_2$ | $Q_3$ | $Q_4$ | $Q_5$ | $Q_6$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $(6)$ | $6$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $(5,1)$ | $5$ | $1$ | $2$ | $3$ | $4$ | $4$ | $5$ |
| $(4,2)$ | $8$ | $1$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| $(3,3)$ | $18$ | $1$ | $6$ | $15$ | $16$ | $17$ | $18$ |
| $(3,2,1)$ | $6$ | $1$ | $2$ | $4$ | $5$ | $5$ | $6$ |

The coefficient vector in (7), divided entrywise by $z_\mu$, is

$$
v=(-1,-8,2,-1,8).
$$

Its dot product with every column of the table vanishes. Ranks $M\ge6$ have the same degree-six data as $M=6$, while rank zero has no positive-degree term. This proves the first identity in (8) for all ordinary ranks, not just a finite set chosen for comparison.

At weighted degree six, the condition $r_1(\lambda)=2$ forces $\lambda=(3,3)$. Its squared characters on the five listed cycle types are

$$
\bigl(\chi^{(3,3)}(6)^2,\chi^{(3,3)}(5,1)^2,
\chi^{(3,3)}(4,2)^2,\chi^{(3,3)}(3,3)^2,
\chi^{(3,3)}(3,2,1)^2\bigr)
=(0,0,1,4,1).
$$

Therefore

$$
\mathcal L(a_{1,2}/C)=v\cdot(0,0,1,4,1)=2-4+8=6,
$$

which proves the second identity. This is a character identity after the Gaussian source contraction; it is stronger than observing that two Schur partitions have the same width but different interior diagonal counts.

## Scope of the rank obstruction

Suppose one sought an identity of complete-source functions

$$
a_{1,2}(f)=\sum_M c_M R_M(f)
\tag{9}
$$

with scalar coefficients independent of $f$. A finite sum is impossible by dividing by $C$ and applying (8). The same argument excludes an infinite sum whenever it is meaningful coefficientwise and permits the five finite coefficient extractions in (7). Thus ordinary-rank bounds cannot be transferred to all marked coefficients merely by such a linear reconstruction. The conclusion also excludes an affine version: $1/C=\prod_m(1-f_m)^{-1}$ gives $\mathcal L(1/C)=-6-40+16-18+48=0$.

One can formulate the normalized witness directly as $\mathcal L_C(P)=\mathcal L(P/C)$: it kills every $R_M$ but not $a_{1,2}$. The inversion of $C$ is harmless in the formal source ring because its constant term is one.

This does **not** prove that the physical marked series diverges. It does not exclude a recurrence with source-dependent coefficients, differential operators in the sources, products or joint moments of indices, or the boundary data in (3). In addition, the independent-source identity fails before restriction to the physical activity curve; that failure does not exclude an accidental relation only on that curve. The exact hierarchy (4) and its degree-six obstruction identify the additional information that a useful signed rank recurrence must carry.
