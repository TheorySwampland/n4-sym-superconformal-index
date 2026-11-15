# An exact passive envelope for the paired-horizon tail

The subsequent [actual wall matching](kk-actual-core-wall-limit.md) proves that the conditional candidate in equation (30) below has twice the correct coefficient for this exact reflection-odd projection. The corrected coefficient is $-\pi^3\mathfrak R_0/8$, the weighted limit is $\pi^3M_0/8$, and the spatial coefficient is $(i\pi/16)\Omega^3XM_0$. Equations (30)–(32) are retained as the historical conditional candidate, superseded by that result. All unconditional bounds and uniform-integrability arguments in this note are unchanged.

## Result

The actual reflection-odd classical response has a uniform momentum envelope at the canonical frequency wall. This conclusion uses the physical incoming horizon condition, an exact passive Robin identity, and positive transfer through the outer central ray. It does not estimate an unknown numerator by dividing an algebraic whole-source error by an exponential.

Use horizon units and put

\[
\omega=e^{i\pi/4}W,\qquad k=e^{-i\pi/4}K,
\qquad s=K/W,\qquad \kappa=sW^{2/3},\qquad
Q=\sqrt{W^2+K^2}.
\tag{1}
\]

The symbol $\kappa$ in this note is the positive magnitude on the canonical core ray. Let $\mathcal G_{\rm odd}$ be the exact horizon-pair half-difference, with the contact convention of [kk-central-ray-connection.md](kk-central-ray-connection.md). For every $W\ge1$, $\kappa\ge2$,

\[
\boxed{
|\mathcal G_{\rm odd}(W,K)|
\leq 2\sqrt2\,\pi^2e^6 Q^2
\exp[-2W\mathcal J(s)],
}
\tag{2}
\]

where

\[
\mathcal J(s)=\int_{r_t(s)}^\infty
\frac{\sqrt{s^2+(1+s^2)x^4}}{1+x^4}\,dx,
\qquad
r_t(s)=\left(\frac{s^2}{1+s^2}\right)^{1/4}.
\tag{3}
\]

This moving-anchor action has a strict gap above its zero-momentum value:

\[
\boxed{
\mathcal J'(s)=\frac{r_t(s)}{\sqrt2}
\left[\ell-\frac1{1+2s^2}\right],
\qquad
2\mathcal J(s)-\frac\pi{\sqrt2}
\geq\frac{\ell-1}{\sqrt2\ell}\,\mathcal D(s)>0,
}
\tag{4}
\]

with $\ell=\int_1^\infty du/\sqrt{u^4-1}>1$ and $\mathcal D$ the [canonical action gap](kk-canonical-action-gap.md). In particular, $\mathcal J(0)=\pi/(2\sqrt2)$.

The wall bounce factor is $X=e^{i\omega t_b}$, $t_b=\pi(1+i)/2$, so $|X|=e^{-\pi W/\sqrt2}$. Combining (2)–(4) gives the actual normalized bound

\[
\boxed{
\frac{|\mathcal G_{\rm odd}(W,K)|}{W^2|X|}
\leq C_*(1+\kappa^2)
\exp\left[-c_*\min(\kappa^{3/2},\kappa W^{1/3})\right],
}
\tag{5}
\]

where one explicit choice is

\[
C_*=2\sqrt2\pi^2e^6,
\qquad
c_* =\frac{4(\ell-1)}{3\,2^{3/4}}>0.
\tag{6}
\]

There is no positive frequency power in the prefactor after the physical $W^2$ boundary scale is removed. The estimate covers all ratios in the stated $\kappa$ tail, including $s\to0$ and $s\to\infty$. It applies to the exact full reflection-odd response at this wall. It does not, by itself, separate its individual bounce sectors, provide nearby complex-frequency derivatives, or estimate the protected coupling derivative.

## Physical current and outer transfer

The ingredients are derived in [kk-horizon-passive-impedance.md](kk-horizon-passive-impedance.md) and [kk-horizon-current-bound.md](kk-horizon-current-bound.md). Their use here is explicit. On the central ray $r=e^{-i\pi/4}x$, set $U=xh$, where $h$ is the actual incoming solution continued below the physical horizon. Then

\[
-(pU')'+qU=0,
\quad p=x^3+x^{-1},
\quad q=K^2x^{-1}+\frac{W^2x^3}{1+x^4}-x^{-3}.
\tag{7}
\]

At $d=r_t(s)$, the actual horizon condition gives $U(d)\ne0$ and

\[
\operatorname{Re}z_d>0,
\qquad z_d=p(d)U'(d)/U(d).
\tag{8}
\]

This follows from a dissipative contour energy identity and is not an assumed boundary condition. Let $F,G$ be the real outer solutions with

\[
F(d)=1,\quad p(d)F'(d)=0,
\qquad G(d)=0,\quad p(d)G'(d)=1,
\]

\[
a_d=F(\infty),\qquad b_d=G(\infty).
\tag{9}
\]

The limits are their actual boundary source coefficients because $U=A+O(x^{-2}\log x)$ at infinity. If $q\ge0$ outside $d$, both coefficients are positive, and exact linearity gives $A=U(d)(a_d+b_dz_d)$. The conserved current then gives

\[
\mathcal G_{\rm odd}
=\frac{\pi^2}{4}\frac{\operatorname{Im}z_d}{|a_d+b_dz_d|^2},
\qquad
\boxed{|\mathcal G_{\rm odd}|\leq\frac{\pi^2}{8a_db_d}.}
\tag{10}
\]

The last inequality is uniform over $\operatorname{Re}z_d\ge0$. It is the step that removes the uncontrolled magnitude of the open connection numerator. It retains both actual horizon solutions and all contributions to their difference.

## Positivity and a monotone impedance scale

Define

\[
Z(x)=\sqrt{p(x)q(x)},\qquad
Z^2=Q^2x^2+K^2x^{-2}-1-x^{-4}.
\tag{11}
\]

At the moving anchor, $d^2=K/Q$. Hence the positive part

\[
A(x)=Q^2x^2+K^2x^{-2}
\]

is increasing on $x\ge d$, while $1+x^{-4}$ is decreasing. Moreover,

\[
\frac{1+d^{-4}}{A(d)}
=\frac{1+2s^2}{2\kappa^3\sqrt{1+s^2}}
\leq\frac{\sqrt{1+\kappa^2}}{\kappa^3}
\leq\frac{\sqrt5}{8}<\frac13.
\tag{12}
\]

Here $s\leq\kappa$ follows from $W\ge1$. It follows that

\[
Z^2\geq\frac23 A>0\quad(x\ge d),
\qquad
(Z^2)'=2Q^2x-2K^2x^{-3}+4x^{-5}>0.
\tag{13}
\]

Thus $q>0$ on the whole outer interval. The negative scalar mass term has been retained in (11)–(13); positivity is a derived tail condition. Also $K\ge2$, $Q>2$, $d\le1$, and

\[
(Kd)^2=\frac{K^3}{Q}
=\frac{\kappa^3}{\sqrt{1+s^2}}>1.
\tag{14}
\]

Put

\[
\lambda(x)=\sqrt{q/p}=Z/p,
\qquad T(x)=\int_d^x\lambda(t)dt,
\qquad R=Q.
\tag{15}
\]

A useful uniform derivative bound on $d\le x\le R$ is

\[
\boxed{0\leq\frac{d\log Z}{dT}\leq6.}
\tag{16}
\]

For details, (13) bounds this ratio by

\[
\left(\frac32\right)^{3/2}
\frac{p(Q^2x+2x^{-5})}{(Q^2x^2+K^2x^{-2})^{3/2}}.
\]

For $d\le x\le1$, use $p\le2/x$, $A\ge2QK$, $x^{-6}\le d^{-6}=(Q/K)^3$, and $Kd>1$. The result is less than $4$. For $1\le x\le Q$, use $p\le2x^3$, $A\ge Q^2x^2$ and $Q>2$; the result is less than $5$. The convenient common constant $6$ proves (16).

## Quantitative source product

For the positive Neumann solution $F$, introduce

\[
v=\frac{pF'}Z,
\qquad F'=\lambda v,
\qquad v'=\lambda F-(\log Z)'v.
\tag{17}
\]

Positivity gives $v\ge0$. The difference satisfies $(F-v)'=-\lambda(F-v)+(\log Z)'v$ with positive initial value, so $v\le F$. For $w=F+v$,

\[
w'=\lambda w-(\log Z)'v
\geq\left[\lambda-\frac12(\log Z)'\right]w.
\]

Since $w(d)=1$ and $w\le2F$, this yields

\[
\boxed{
F(R)\geq\frac12e^{T(R)}\sqrt{\frac{Z(d)}{Z(R)}}.
}
\tag{18}
\]

The same system gives $F'/F\le\lambda$, hence $F(x)\le e^{T(x)}$.

Reduction of order retains the exact normalization of $G$:

\[
G(x)=F(x)\int_d^x\frac{dt}{p(t)F(t)^2},
\qquad
b_d=a_d I_\infty,
\quad I_\infty=\int_d^\infty\frac{dt}{p(t)F(t)^2}.
\tag{19}
\]

There is always at least an action interval $0\le T\le1/4$ before $R$. Indeed $[1,2]\subset[d,R]$, and on that interval $p\le17/2$, $q\ge K^2/x-x^{-3}\ge1$, giving $T(R)\ge\sqrt{2/17}>1/4$.

Using $dt/p=dT/Z$, (16), and $F\le e^T$ on this first action interval gives

\[
I_\infty\geq\frac1{Z(d)}\int_0^{1/4}e^{-8T}dT
\geq\frac{e^{-2}}{4Z(d)}.
\tag{20}
\]

Since $a_d\ge F(R)$ and $Z(R)\le\sqrt2Q^2$, equations (18)–(20) imply

\[
a_db_d=a_d^2I_\infty
\geq\frac{e^{-2}}{16\sqrt2Q^2}e^{2T(R)}.
\tag{21}
\]

The dependence on the possibly small moving anchor cancels between the Neumann and Dirichlet sources. This cancellation is what avoids an additional positive power of $W$ in the normalized tail.

## Comparison with the leading action

The leading positive central density is

\[
\lambda_0(x)=\frac{\sqrt{K^2+Q^2x^4}}{1+x^4},
\qquad
\lambda_0^2-\lambda^2=\frac1{x^2(1+x^4)}.
\tag{22}
\]

Therefore

\[
0\le\int_d^\infty(\lambda_0-\lambda)dx
\leq\int_d^\infty\frac{dx}{x^2\sqrt{K^2+Q^2x^4}}
\leq\frac1{Kd}<1.
\tag{23}
\]

Also $\lambda_0\le Q/\sqrt{1+x^4}\le Q/x^2$, so its tail beyond $R=Q$ is at most one. Since $\int_d^\infty\lambda_0dx=W\mathcal J(s)$,

\[
T(R)\ge W\mathcal J(s)-2.
\]

Substituting in (21) proves the explicit source product

\[
\boxed{
a_db_d\geq\frac{e^{-6}}{16\sqrt2Q^2}
\exp[2W\mathcal J(s)].
}
\tag{24}
\]

Equation (10) now proves (2). This argument has the same positive-system structure as [kk-central-source-action-bound.md](kk-central-source-action-bound.md), but treats the actual passive outer transfer product rather than replacing the incoming column by the origin-regular central source.

## Exact moving-anchor action gap

Let

\[
\mathcal H(s)=\int_0^\infty
\frac{\sqrt{s^2+(1+s^2)x^4}}{1+x^4}dx.
\]

The central action identity gives $\mathcal H'=\sqrt2\ell r_t$ and $\mathcal H(0)=\pi/(2\sqrt2)$. Differentiate the omitted interval $[0,r_t(s)]$ directly. The derivative of its integrand is $s/\sqrt{s^2+(1+s^2)x^4}$, hence the integral part equals

\[
r_t\int_0^1\frac{du}{\sqrt{1+u^4}}=\frac{\ell r_t}{\sqrt2}.
\tag{25}
\]

The last equality uses reciprocal symmetry of the integral over $[0,\infty)$ and its beta value $\sqrt2\ell$. The moving-endpoint term is

\[
\frac{\sqrt{s^2+(1+s^2)r_t^4}}{1+r_t^4}\,r_t'
=\frac{r_t}{\sqrt2(1+2s^2)}.
\tag{26}
\]

Subtracting (25)–(26) from $\mathcal H'$ proves the derivative in (4). Since $\ell>\int_1^\infty u^{-2}du=1$, it is strictly positive. Also $\mathcal D'=2\ell r_t$, so integration from zero gives

\[
2[\mathcal J(s)-\mathcal J(0)]
\geq\frac{\ell-1}{\sqrt2\ell}\mathcal D(s).
\tag{27}
\]

The established bound $\mathcal D(s)\ge4\ell\min(s^{3/2},s)/(3\,2^{1/4})$, together with $Q^2/W^2=1+s^2\le1+\kappa^2$, proves (5)–(6). The gap constant is weaker than the sharp candidate bounce-action constant, but it is strictly positive and accompanies an exact bound on the actual paired-horizon response.

## Uniform integrability and the conditional core moment

The compact core-momentum range also has a uniform bound, without a fixed-core matching assumption. For $W\ge8$ and $0\le\kappa\le2$, choose instead

\[
d=2W^{-1/3}\le1.
\tag{28}
\]

This lies above $r_t(s)$, so the actual passive Robin condition still holds. Here $K\le2W^{1/3}$, $Q^2\le5W^2/4$ and $Wd^3=8$. On $x\ge d$, the increasing positive part $A(x)=Q^2x^2+K^2x^{-2}$ obeys

\[
\frac{1+d^{-4}}{A(d)}
\le\frac{1+d^{-4}}{W^2d^2}\le\frac1{32}.
\]

The derivative estimate (16) remains valid. On $d\le x\le1$, its earlier upper bound is now at most

\[
\left(\frac32\right)^{3/2}
\left[\frac{2(Q/W)^2}{Wx^3}+\frac4{(Wx^3)^3}\right]<6,
\]

since $Wx^3\ge8$; on $1\le x\le Q$ the previous estimate is unchanged. The first action interval of length $1/4$ still exists, because $q\ge1$ on $[1,2]$. The mass correction in (23) is bounded instead by $1/(3Qd^3)\le1/24$. Therefore (24) holds with this anchor and with its actual outer leading action $S_d=\int_d^\infty\lambda_0dx$ in place of $W\mathcal J(s)$.

The action removed below the new anchor has a constant upper bound:

\[
\int_0^d\lambda_0dx\le Kd+\frac{Qd^3}{3}
\le4+\frac{4\sqrt5}{3}<7.
\]

Since the full central action is at least $W\pi/(2\sqrt2)$, this proves

\[
\boxed{
\frac{|\mathcal G_{\rm odd}(W,K)|}{W^2|X|}
\le\frac54 C_*e^{14},
\qquad W\ge8,\quad0\le\kappa\le2.
}
\tag{29}
\]

The generous constant is immaterial. Equations (5) and (29) give a frequency-independent integrable majorant after multiplication by the radial core measure $\kappa^2d\kappa$. Indeed, for $\kappa\ge2$ and $W\ge1$, $\min(\kappa^{3/2},\kappa W^{1/3})\ge\kappa$.

This closes the uniform-integrability part of a classical core-to-momentum passage for this exact projection. The identification of its limiting function is separate. Suppose the actual horizon-pair response, with the same canonical normalization and contour, satisfies the fixed-core comparison

\[
\boxed{
\frac{\mathcal G_{\rm odd}(W,W^{1/3}t)}{W^2X(W)}
\longrightarrow-\frac{\pi^3}{4}
\mathfrak R_0(e^{-i\pi/3}t)
\quad\text{for each fixed }t\ge0.
}
\tag{30}
\]

This is a statement about the actual exact response after exponential normalization. A formal connection coefficient, or algebraic convergence of the whole radial solution, is not by itself (30). The previous notes determine the candidate and its prefactor, but do not yet prove this exponentially accurate pointwise comparison for the exact projected response.

If (30) is established, dominated convergence now gives

\[
\int_0^\infty t^2\frac{\mathcal G_{\rm odd}(W,W^{1/3}t)}{W^2X(W)}dt
\longrightarrow\frac{\pi^3}{4}M_0,
\quad
M_0=-\int_0^\infty t^2\mathfrak R_0(e^{-i\pi/3}t)dt.
\tag{31}
\]

The measure and phase are fixed: $k=e^{-i\pi/4}K$ gives $k^2dk=e^{-3i\pi/4}K^2dK$, and $K=W^{1/3}t$ gives $K^2dK=Wt^2dt$. Hence the corresponding canonical-ray spatial integral would satisfy

\[
\frac1{2\pi^2}\int_0^{e^{-i\pi/4}\infty}
k^2\mathcal G_{\rm odd}(\omega,k)dk
\sim\frac{i\pi}{8}\omega^3 X M_0,
\qquad \omega=e^{i\pi/4}W.
\tag{32}
\]

The integral here is the indicated exact wall projection, not an asserted independent thermal correlator. Relating it to a pure bounce sector or to the full selected time continuation remains additional. The uniform tail and compact domination are proved above; the core-limit identification (30) and any subsequent frequency-to-time transfer are explicitly conditional. No first-coupling-derivative dominated convergence follows from this classical estimate.

## What has and has not been transferred

The estimate concerns the exact classical combination

\[
\mathcal G_{\rm odd}=\frac{G_R[h]-G_R[h^\sharp]}2
=\frac{i\pi^2}{8}\frac{\mathscr W(h,h^\sharp)}{|A|^2}
\]

at the specified wall, with the boundary contact convention transported as in the central connection note. It is not an arbitrary surrogate scalar or a bound on the entire $G_R$ used in place of its small component. The passive contour identity controls the actual horizon-pair numerator before the positive radial transfer is estimated.

The real central comparison cancels from this combination. Nevertheless it still contains every global contribution to that horizon-pair difference; a statement that it equals one selected future-bounce transseries sector requires a separate identification. Equations (2) and (5) do not infer such an identity.

The passive energy argument used real central coefficients and the exact wall angles. Its extension to a complex frequency neighborhood, with suitable derivative estimates, is not supplied here. Nor is positivity of the finite-$\gamma$ effective operator assumed. In particular no bound for the first protected coupling derivative or for the exact finite-rank correlator follows by differentiating (5). These remain separate tasks.

Restoring physical units multiplies the momentum-space response by $r_0^2$ and replaces $(W,K)$ by $(|\omega|/r_0,|k|/r_0)$. The normalized ratio in (5) is unchanged after its physical $\omega^2$ scale is removed. Spatial integration and the selected time continuation still require their established measure and branch conventions.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-passive-tail-envelope.py` for the new exact potential, derivative and action-gap algebra. The proof of the inequalities is given above; no previous kernel, determinant or local Airy calculation is rerun.
