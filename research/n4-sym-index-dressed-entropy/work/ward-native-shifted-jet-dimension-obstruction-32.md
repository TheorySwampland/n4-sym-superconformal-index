# Shifted matrix jet dimension obstruction

Date: 2026-10-23. The higher-rank regular-sequence requirement proposed in [the skew-current model](ward-native-skew-current-complex-31.md) fails already at the first positive mode. For every nonzero numerical deformation parameter and every rank $N\ge4$, the first shifted matrix jet has dimension strictly greater than its complete-intersection value. The excess is at least $\lfloor N/4\rfloor^2$. This is an obstruction to the proposed intermediate Koszul concentration, not a negative coefficient of the complete packet. The derivation below is new and awaits separate review.

## Statement

Fix $a,b,\kappa\in\mathbb C^\times$. Let $J_{N,1}^{a,b,\kappa}$ be the affine zero locus of the $2N^2$ scalar equations

$$
\begin{aligned}
X_0Y_0-\kappa Y_0X_0&=0,\\
aX_0Y_1+X_1Y_0-\kappa bY_0X_1-\kappa Y_1X_0&=0
\end{aligned}
\tag{1}
$$

in $\operatorname{Mat}_N^4$. These are exactly the coefficients of $t^0,t^1$ in

$$
X(t)Y(at)-\kappa Y(t)X(bt)=0\pmod{t^2}.
$$

Then

$$
\boxed{\quad
\dim J_{N,1}^{a,b,\kappa}
\ge 2N^2+\left\lfloor\frac N4\right\rfloor^2.
\quad}
\tag{2}
$$

In particular, when $N\ge4$, the equations in (1) are not a regular sequence. No choice of generic nonzero speeds or quantum-plane parameter removes this dimension obstruction. The assertion includes parameters for which the zero-mode quantum plane itself is a complete intersection.

## Lift corank

Write $X=X_0$, $Y=Y_0$. Over the zero-mode variety $XY=\kappa YX$, the positive-mode equation is the homogeneous linear map

$$
L_{X,Y}(U,V)=aXV+UY-\kappa bYU-\kappa VX.
\tag{3}
$$

With the nondegenerate trace pairing, its adjoint kernel is

$$
\ker L_{X,Y}^*
=\{C:YC=\kappa bCY,\quad aCX=\kappa XC\}.
\tag{4}
$$

Indeed, the coefficients of $U,V$ in $\operatorname{Tr}(CL_{X,Y}(U,V))$ are respectively $YC-\kappa bCY$ and $aCX-\kappa XC$. Introduce the incidence variety

$$
T_N=\{(X,Y,C):XY=\kappa YX,\quad
YC=\kappa bCY,\quad CX=(\kappa/a)XC\}.
\tag{5}
$$

On every constant-rank stratum of the zero-mode variety, the fibers of $T_N$ have dimension $c=\dim\ker L^*$, while those of $J_{N,1}$ have dimension $N^2+c$. A finite stratification by the rank of $L$ therefore gives the exact dimension identity

$$
\dim J_{N,1}=N^2+\dim T_N.
\tag{6}
$$

It remains to construct an excessively large family of triples in (5).

## Three-step family

First take $N=4s$, $s\ge1$. Choose a flag

$$
0\subset W_1\subset W_2\subset V,
\qquad \dim W_1=s,\quad\dim W_2=3s.
\tag{7}
$$

Its variety has dimension $5s^2$. Require each of $X,Y,C$ to lower this flag strictly. In a splitting with block sizes $(s,2s,s)$, write

$$
M_i=\begin{pmatrix}
0&A_i&D_i\\
0&0&B_i\\
0&0&0
\end{pmatrix},\qquad i\in\{X,Y,C\}.
\tag{8}
$$

Here $A_i$ is $s\times2s$, $B_i$ is $2s\times s$, and $D_i$ is $s\times s$. Every product has only its top-right block nonzero. Consequently (5) becomes

$$
\begin{aligned}
A_XB_Y&=\kappa A_YB_X,\\
A_YB_C&=\kappa b A_CB_Y,\\
A_CB_X&=(\kappa/a)A_XB_C.
\end{aligned}
\tag{9}
$$

There are $6s^2$ coordinates in each of $A=(A_i)$ and $B=(B_i)$, and $3s^2$ unrestricted coordinates in $D=(D_i)$. At

$$
A_X=(I_s\ \ 0),\qquad
A_Y=(0\ \ I_s),\qquad
A_C=(I_s\ \ I_s),
\tag{10}
$$

the linear map from the six blocks of $B$ to the three left sides of (9) is surjective. In fact its equations solve successively for

$$
B_Y^{\rm top}=\kappa B_X^{\rm bottom},\qquad
B_C^{\rm bottom}=\kappa b(B_Y^{\rm top}+B_Y^{\rm bottom}),\qquad
B_C^{\rm top}=(a/\kappa)(B_X^{\rm top}+B_X^{\rm bottom}).
\tag{11}
$$

Surjectivity holds on a nonempty open set of the $6s^2$-dimensional $A$ space. Its solution kernels are vector bundles of rank $3s^2$. Including $D$, this gives a family of dimension $12s^2$ over each fixed flag.

The flag is uniquely recoverable on a nonempty open set of this family. For an explicit point, retain (10) and choose

$$
B_X=\binom0{I_s},\qquad
B_Y=\binom{\kappa I_s}0,\qquad
B_C=\binom{(a/\kappa)I_s}{\kappa^2bI_s},
\qquad D_X=D_Y=D_C=0.
\tag{12}
$$

All equations hold. The common kernel of the three matrices is exactly $W_1$, and the sum of their images is exactly $W_2$. These equalities persist on an open set, because the required ranks are maximal within (8). Hence forgetting the flag has zero-dimensional fibers there; it does not discard a flag-sized multiplicity. We obtain

$$
\dim T_{4s}\ge12s^2+5s^2=17s^2=(4s)^2+s^2.
\tag{13}
$$

For $s=1$, this is the concrete $17$-dimensional family of quantum-commuting $4\times4$ triples, giving $\dim J_{4,1}\ge33$ instead of the expected $32$.

## Rank extension

Write $N=4s+m$, $0\le m\le3$. Append $m$ one-dimensional summands on which $X$ has distinct nonzero eigenvalues and $Y=C=0$. On the original $4s$-dimensional summand, $X$ is nilpotent. The original summand and the appended eigenlines are therefore recovered from the generalized eigenspace decomposition of $X$; ordering the eigenlines introduces only a finite multiplicity.

Choosing the decomposition contributes

$$
N^2-(4s)^2-m
$$

parameters, and choosing the nonzero eigenvalues contributes $m$. Together with (13), this gives

$$
\dim T_N\ge N^2-(4s)^2-m+17s^2+m=N^2+s^2.
\tag{14}
$$

Equation (2) follows from (6). For $N<4$, its weaker bound follows directly from the subvariety $Y=C=0$ of $T_N$; no regularity claim in those ranks is made here.

## Consequence for the current model

The shifted-current complex remains an exact Euler-character model. What fails is the attempt to replace its entire nilpotent-sector Koszul complex by an ordinary coordinate ring at every mode and rank. At $N\ge4$, positive Koszul homology is unavoidable already in the truncation through the first mode.

This statement alone does not determine the parity, invariant content, or complete current differential of that homology. In particular, it neither refutes generic normalized packet positivity nor contradicts the complete first-$h$ coefficient theorem: the latter concerns the full Euler coefficient after current and source contraction. Any geometric positivity proof must control the coupled derived complex, or identify a different exact deformation with a concentration mechanism that does not require regularity of (1).
