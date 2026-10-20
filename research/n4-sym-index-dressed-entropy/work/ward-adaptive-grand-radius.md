# Adaptive grand radius and a physical source criterion

The physical zero-pressure argument does not require a common grand-fugacity radius as the two tangential radii approach one. It also does not require a character estimate uniform over all thermal radii. A universal source base at each fixed thermal radius, with a background exponential in native rank, would suffice: the grand radius can be chosen afterward. More generally, any background whose logarithm is subquadratic in native rank suffices by extracting the physical rank before summing. This note proves both conditional transfers, including a common transverse region that crosses the geometric threshold.

No new native source estimate is asserted. In particular, the operator norm of an entire native density is not the hypothesis below.

## Fixed thermal source

Use the native notation of [the paired-source derivation](ward-sublinear-tail-pairing.md). For a partition $\eta\vdash r$, write

$$
\mathcal C^0_{N,\eta}(q,h,u)
=W_N(h,u)\langle K_N(A,B),s_\eta[AB]\rangle_{A,B}.
\tag{1}
$$

The external factor $\Pi_h(A,B)$ is not included in (1). The independent bath parameter is $q$, and $h$ is the thermal variable. All coefficient norms below retain these three independent variables.

Consider the following sufficient hypothesis. There is a universal $L\geq1$ such that, for every fixed $Q,U,J<1$ with $J>0$, there are finite $A,C\geq0$ satisfying

$$
\boxed{
\|\mathcal C^0_{N,\eta}\|_{J,Q,U}
\leq
A e^{CN} f^\eta
\left(\frac{L}{1-J}\right)^r\mathcal Z(J)
\qquad(N,r\geq0,\ \eta\vdash r).
}
\tag{2}
$$

The constants $A,C$ may depend arbitrarily on $Q,U,J$. They must be independent of $N,r,\eta$. There is no requirement that the same $C$ work as $J$ varies.

Set $\delta=1-J$ and choose, for example,

$$
0<\rho=\frac12e^{-C}\leq\frac12.
\tag{3}
$$

The complete grand factor

$$
R_\infty(\xi;q,u)=(\xi;q)_\infty(\xi u;u)_\infty
$$

has finite coefficient norm at every such strict tuple. Summing (2) with weights $\rho^N$, and only then multiplying by $R_\infty$, gives

$$
\left\|
R_\infty\sum_{N\geq0}\xi^N\mathcal C^0_{N,\eta}
\right\|_{\rho,J,Q,U}
\leq
A_1 f^\eta(L/\delta)^r\mathcal Z(J),
\tag{4}
$$

where $A_1$ is finite and independent of the source degree and shape. Indeed, $\sum_N(\rho e^C)^N=2$.

The exact Bernstein source and the single-heat estimate used in [the whole-character bound](ward-sublinear-tail-pairing.md#whole-character) now imply, for every tail $\tau\vdash b$,

$$
\|\mathcal X_\tau^{\rm ext}(h)\|_{\rho,J,Q,U}
\leq A_2 f^\tau B_J^b,
\qquad
B_J=\frac{2L}{1-J}.
\tag{5}
$$

The finite factors $\mathcal Z(J)$ and $\mathcal P_2(1/2)$ are included in $A_2$. To see the source-degree dependence explicitly, the heat estimate is

$$
\sum_{r=0}^b\delta^{-r}
\bigl\|[e^{\mathcal D_h}s_\tau[hV-1]]_r\bigr\|_J^{\rm dim}
\leq
\mathcal P_2(1/2)\,2^b f^\tau\delta^{-b}.
$$

Since $L^r\leq L^b$, applying (4) to each homogeneous summand proves (5).

For every valid partition $\mu=(d-b,\tau)$, the coefficient of $h^d$ in this extended source is $X_\mu$. Coefficient extraction at the one fixed radius $J$ therefore gives

$$
\|X_\mu\|_{\rho,Q,U}
\leq A_2 J^{-d}f^\tau B_J^b
\leq A_2 J^{-d}f^\mu B_J^{\kappa_*(\tau)}.
\tag{6}
$$

Here $b\leq\kappa_*(\tau)$. Also $f^\tau\leq f^\mu$: put the smallest $d-b$ labels in the first row and fill the remaining diagram with any standard tableau of shape $\tau$. This is an injection into the standard tableaux of shape $\mu$.

The factor $J^{-d}$ in (6) is deliberately retained. A subexponential degree estimate is unnecessary for the fixed-radius physical summation that follows.

## Full physical activity

Let $H,S,Z$ denote the radii of the two angular activities $h_{\rm phys},s$ and the third scalar $z$, respectively. Thus the physical activity alphabet is

$$
\frac{s+h_{\rm phys}-s h_{\rm phys}-z}{1-z}.
$$

Take $0<H<J<1$, and put $B=B_J$. The positive superalphabet majorant and its valuation from [the physical character reduction](ward-physical-character.md#full-physical-alphabet) absorb $B^{\kappa_*}$ by replacing $S,Z$ with $B^2S,B^2Z$. The exact Schur–Weyl identity then gives, degree by degree,

$$
\sum_{\mu\vdash d}
f^\mu B^{\kappa_*(\mu_{\geq2})}
\left\|
s_\mu\left[
\frac{s+h_{\rm phys}-s h_{\rm phys}-z}{1-z}
\right]\right\|_{H,S,Z}
\leq
\left[
\frac{H+(1+H)B^2S+B^2Z}{1-B^2Z}
\right]^d.
\tag{7}
$$

Combining (6) and (7) proves convergence of the complete physical Ward trace whenever

$$
\boxed{
H+B^2(1+H)S+B^2(1+J)Z<J.
}
\tag{8}
$$

Indeed, (8) says that the geometric ratio obtained by dividing the bracket in (7) by $J$ is less than one. It also implies $B^2Z<1$. The trace norm is bounded by $A_2/(1-T)$, with

$$
T=\frac{H+(1+H)B^2S+B^2Z}{J(1-B^2Z)}<1.
$$

Every factor outside this trace in the exact grand-index identity has finite coefficient norm at the fixed strict radii. Thus

$$
\|I_N^U\|_{Q,U,S,H,Z}\leq M\,\rho^{-N},
\tag{9}
$$

for a finite $M$. Passing between the $U(N)$ and the specified $SU(N)$ index multiplies by a rank-independent abelian factor with finite norm and finite inverse norm. Hence the same zero $N^2$ pressure conclusion holds for $SU(N)$.

## A qualifying common transverse pair

Impose the physical relation $h_{\rm phys}=quz/s$. Fix $0<R<V<1$ and use

$$
S=V,\qquad Z=R,\qquad H=R/V.
\tag{10}
$$

These dominate the physical angular radius $QU R/V$ for every $Q,U<1$.
Choose the auxiliary thermal radius

$$
J=\frac{1+H}{2},
\qquad
\delta=1-J=J-H=\frac{1-H}{2},
\qquad
B=\frac{2L}{\delta}.
\tag{11}
$$

Since $R=VH$ and

$$
(1+H)+(1+J)H\leq4,
$$

a simple sufficient condition for (8) is

$$
\boxed{
V<\frac{\delta^3}{16L^2}
=\frac{(1-H)^3}{128L^2}.
}
\tag{12}
$$

This condition is independent of the tangential radii $Q,U$. To cross the geometric threshold, fix any $c\in(0,\pi^2)$ and set

$$
V=e^{-\theta},
\qquad
H=e^{-c/\theta},
\qquad
R=VH.
\tag{13}
$$

For every sufficiently large but fixed $\theta$, (12) holds: its left side decays exponentially in $\theta$, whereas its right side is asymptotic to $c^3/(128L^2\theta^3)$. At the same time,

$$
\beta_p\beta_q
=\log(1/V)\log(1/H)=c<\pi^2.
\tag{14}
$$

For each fixed $Q,U<1$, hypothesis (2) at the fixed $J$ from (11) chooses its own $C$ and hence its own positive $\rho$ through (3). Equation (9) nevertheless implies

$$
\limsup_{N\to\infty}N^{-2}
\log\|I_N^{SU}\|_{Q,U,R,V}=0.
\tag{15}
$$

The upper bound is zero because $\log M+N\log(1/\rho)=o(N^2)$; the lower bound follows from the constant coefficient one. No uniform lower bound on $\rho(Q,U)$ is required.

One may therefore let $Q,U$ approach one after taking the large-rank limit, at the same transverse pair $(R,V)$. Equations (14)–(15) satisfy precisely the hypothesis of [the double-facet counterexample criterion](corner-threshold.md). If (2) were proved, the universal entropy proposition would fail at a fixed interior point supplied by that criterion.

## Subquadratic native-rank background

There is a further relaxation: convergence at a positive grand radius is not necessary. Replace the exponential-rank hypothesis (2) by

$$
\boxed{
\|\mathcal C^0_{N,\eta}\|_{J,Q,U}
\leq
A M_N f^\eta
\left(\frac{L}{1-J}\right)^r\mathcal Z(J),
\qquad
\log M_N=o(N^2),
\quad M_N\geq1.
}
\tag{16}
$$

The sequence $M_N$ may depend on $Q,U,J$. Its uniformity in source degree and shape, and the universality of $L$, are unchanged. For example, $M_N=\exp(CN\log(N+2))$ is allowed.

Fix any $\rho_0\in(0,1)$, for example $1/2$, solely to bound scalar coefficient sequences. Set

$$
\overline M_N=\max_{0\leq k\leq N}M_k.
$$

Then $\log\overline M_N=o(N^2)$. Indeed, for every $\varepsilon>0$, all sufficiently large $k$ obey $\log M_k\leq\varepsilon k^2\leq\varepsilon N^2$, while the finitely many earlier terms contribute a fixed constant.

The scalar norm $\|R_\infty\|_{\rho_0,Q,U}$ is finite. Extracting its grand coefficient before estimating the source gives

$$
\begin{aligned}
\left\|
[\xi^N]\left(
R_\infty\sum_{k\geq0}\xi^k\mathcal C^0_{k,\eta}
\right)
\right\|_{J,Q,U}
&\leq
A_3 f^\eta(L/\delta)^r
\sum_{k=0}^N\rho_0^{-(N-k)}M_k
\\
&\leq
\frac{A_3}{1-\rho_0}\,
\rho_0^{-N}\overline M_N
f^\eta(L/\delta)^r.
\end{aligned}
\tag{17}
$$

Only native ranks $k\leq N$ occur. The finite constant $\mathcal Z(J)$ is again included in $A_3$.

Apply the same heat identity, fixed-$J$ coefficient extraction, and physical Schur summation as in (5)–(8), now to the coefficient of $\xi^N$. Under the unchanged transverse condition (8), this proves

$$
\|[\xi^N]\mathcal F_{\rm full}\|_{Q,U,H,S,Z}
\leq A_4\,\rho_0^{-N}\overline M_N.
\tag{18}
$$

Finally, the prefactor $G/F$ in the exact grand-index identity has finite norm at the fixed scalar radius $\rho_0$ and the fixed physical radii. Its convolution with (18) costs at most another factor polynomial in $N$ times $\rho_0^{-N}$ and a fixed constant. For example, bounding each of its coefficients by $A_5\rho_0^{-j}$ gives

$$
\|I_N^{SU}\|_{Q,U,R,V}
\leq A_6(N+1)\rho_0^{-N}\overline M_N
=\exp(o(N^2)).
\tag{19}
$$

The rank-independent abelian transfer is included in $A_6$. Equation (19) proves the same zero-pressure conclusion (15) without claiming convergence of the complete grand series at any positive radius.

Consequently hypothesis (16), at each fixed thermal radius, already implies the counterexample criterion through the common transverse pair (12)–(14). A positive grand radius is a convenient sufficient device for an exponential-rank background; it is not part of the physical zero-pressure requirement.

## What the relaxation changes

The unproved estimate (2) is weaker than a universal-base character theorem at every prescribed grand radius. Its background may grow arbitrarily with the fixed thermal and tangential radii, provided its dependence on native rank is at most exponential. A convergent positive grand radius can then be chosen afterward. The still weaker hypothesis (16) allows every subquadratic logarithmic rank background and uses direct physical-rank extraction instead.

The known quadratic rank background does not meet either condition: a fixed positive $C$ in $e^{CN^2}$ gives a positive pressure allowance, and no fixed $\rho>0$ sums $\rho^N e^{CN^2}$. Bounds for separately estimated spectral projectors or for a fixed-Hall norm of the complete density are also not substitutes for (2) or (16). The required object is the paired source with its independent activity marks and finite norm retained.
