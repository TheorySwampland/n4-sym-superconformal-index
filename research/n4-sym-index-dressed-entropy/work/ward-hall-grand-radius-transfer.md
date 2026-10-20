# Grand-radius transfer on the Hall axis

Date: 2026-10-20. The quadratic Hall valuation transfers a bound at a larger Hall radius and one strict grand-fugacity radius to every finite grand-fugacity radius. Applied to the complete growing-tail scalar asymptotic, it preserves the tail range $b\leq d^\alpha$ for every $\alpha<1/2$ and also permits explicitly growing grand radii. This deduction uses the complete trace, introduces no fixed-tail constant, and awaits independent review. It extends the fugacity range; it does not extend the available character-tail range or settle the uniform all-tail norm problem.

## Radius transfer

For a formal series $F(\xi,u)=\sum_{r,m\geq0}f_{r,m}\xi^ru^m$, write

$$
\|F\|_{\rho,U}=\sum_{r,m\geq0}|f_{r,m}|\rho^rU^m.
$$

Suppose, for an integer $b\geq0$, that

$$
\operatorname{ord}_{u=0}[\xi^r]F
\geq \binom{\max(r-b,0)}2.
\tag{1}
$$

Fix $\rho_0>0$, $0<U<U_+<1$, and suppose $\|F\|_{\rho_0,U_+}<\infty$. Put

$$
t=\max(1,\rho/\rho_0),\qquad L=\log t,\qquad
\kappa=\log(U_+/U)>0.
$$

Then every finite $\rho\geq0$ satisfies

$$
\boxed{
\|F\|_{\rho,U}
\leq t^b\sup_{s\in\mathbb Z_{\geq0}}
\left(t^se^{-\kappa s(s-1)/2}\right)
\|F\|_{\rho_0,U_+}
\leq t^{b+1}e^{L^2/(2\kappa)}\|F\|_{\rho_0,U_+}.
}
\tag{2}
$$

Indeed, (1) gives

$$
\|[\xi^r]F\|_U
\leq e^{-\kappa\binom{\max(r-b,0)}2}
\|[\xi^r]F\|_{U_+}.
$$

For $r\leq b$, the extra factor $t^r$ is at most $t^b$. For $r=b+s$ with $s\geq0$, it is bounded by the supremum in (2). If $s\geq1$, then

$$
t^se^{-\kappa s(s-1)/2}
\leq t\exp\left(L(s-1)-\frac\kappa2(s-1)^2\right)
\leq te^{L^2/(2\kappa)}.
$$

The $s=0$ term is also at most this quantity. Summing the coefficient estimate proves (2), including finiteness of the norm at the larger grand radius. The exact supremum is available if needed: for $m=\lfloor L/\kappa\rfloor$ it equals $t^{m+1}e^{-\kappa m(m+1)/2}$; at integral $L/\kappa$ there are two adjacent maximizers.

At $U=0$, (1) says $\deg_\xi F(\xi,0)\leq b+1$. Consequently

$$
\boxed{
\|F\|_{\rho,0}\leq t^{b+1}\|F\|_{\rho_0,U_+}.
}
\tag{3}
$$

This is the $\kappa=+\infty$ form of the final bound in (2). Neither estimate requires the separate entire fixed-tail theorem.

## Complete scalar error

For a valid partition $\mu=(d-b,\tau)$ with $|\tau|=b$, use

$$
X_\mu(\xi,u)=\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_\mu\mathsf R_\xi(0,u)\bigr),
\qquad
E_\mu(\xi,u)=X_\mu(\xi,u)-R_\infty(\xi,u)
\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu,
$$

$$
R_\infty(\xi,u)=(\xi;u)_\infty.
\tag{4}
$$

The [Hall valuation theorem](ward-hall-grand-valuation.md#character-contraction) proves (1) for $X_\mu$. Euler's identity gives

$$
[\xi^r]R_\infty
=\frac{(-1)^ru^{\binom r2}}{(u;u)_r}.
\tag{5}
$$

Thus $R_\infty\operatorname{Tr}\mathsf K_\mu$ has at least the valuation required in (1), and subtraction preserves that lower bound. Therefore (2) and (3) apply to the complete error $E_\mu$, including grand degrees $r>d$, where only the scalar comparison term remains.

Fix $0<\rho_0<1$, $0\leq U<U_+<1$, and $0\leq\alpha<1/2$. The [growing-tail theorem](ward-hall-growing-tail.md#statement), applied at $(\rho_0,U_+)$, supplies $c_+>0$ and $d_0$ such that

$$
\|E_\mu\|_{\rho_0,U_+}
\leq f^\tau p(d)e^{-c_+\sqrt d},
\qquad d\geq d_0,\quad b\leq d^\alpha.
\tag{6}
$$

Combining this with (2) proves the explicit transferred estimate

$$
\boxed{
\|E_\mu\|_{\rho,U}
\leq f^\tau p(d)
\exp\left[-c_+\sqrt d+(b+1)L+\frac{L^2}{2\kappa}\right],
\quad
L=\log\max(1,\rho/\rho_0).
}
\tag{7}
$$

Use $\kappa=+\infty$ at $U=0$. The constants $c_+,d_0$ in (7) are independent of the chosen finite target radius $\rho$; its entire cost is displayed explicitly.

For every fixed finite $\rho$, $(b+1)L=o(\sqrt d)$ uniformly over $b\leq d^\alpha$. After increasing the onset, (7) yields

$$
\boxed{
\|X_\mu-R_\infty\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu\|_{\rho,U}
\leq f^\tau p(d)e^{-c\sqrt d},
\qquad b\leq d^\alpha,
\quad \rho<\infty,\quad U<1,
}
\tag{8}
$$

for some $c>0$. In particular, character boundedness, $f^\tau\leq f^\mu$, and $\|R_\infty\|_{\rho,U}=(-\rho;U)_\infty<\infty$ imply

$$
\boxed{
\|X_\mu\|_{\rho,U}
\leq A_\alpha(\rho,U)p(d)f^\mu,
\qquad b\leq d^\alpha,
\quad \rho<\infty,\quad U<1.
}
\tag{9}
$$

The finitely many valid partitions below the onset are absorbed into $A_\alpha$. Thus the Hall growing-tail norm still has tail base $B=1$ throughout the enlarged fugacity domain. Parameter exchange gives the same conclusion on the other zero-parameter axis.

The same transfer preserves the sufficiently small constant multiple of $\sqrt d/\log(d+2)$ admitted by the quantitative pressure estimate in the growing-tail theorem: for fixed $\rho$, its extra exponent in (7) is still $o(\sqrt d)$. The permitted constant is determined by the pressure gap at $U_+$.

## Growing grand radius

Estimate (7) also applies when the target radius depends on degree. Write

$$
L_d=\log\max(1,\rho_d/\rho_0).
$$

For any sequence of allowed tails, the scalar error remains exponentially small relative to $f^\tau p(d)$ provided

$$
bL_d+L_d^2=o(\sqrt d).
\tag{10}
$$

More generally, exponential decay is retained whenever the limsup of $((b+1)L_d+L_d^2/(2\kappa))/\sqrt d$ is strictly less than $c_+$. At $U=0$, the quadratic term is absent, so the sufficient condition improves to $(b+1)L_d=o(\sqrt d)$.

For an explicit uniform region, let $b\leq d^\alpha$ and $L_d=O(d^\beta)$, with

$$
\boxed{
0\leq\alpha<\frac12,
\qquad
0\leq\beta<\min\left(\frac12-\alpha,\frac14\right).
}
\tag{11}
$$

Then (10) holds uniformly, so (8) remains valid at radii as large as $\rho_d=\rho_0\exp(Kd^\beta)$ for every fixed $K>0$. Small enough amplitudes can also be admitted on the boundary of (11) by the explicit inequality (7). For example, if the initial pressure theorem is used uniformly for $b\leq\gamma\sqrt d/\log d$, then a polynomial grand radius $\rho_d=d^\eta$ retains exponential error decay whenever $\gamma\eta<c_+$; the $L_d^2$ term is $o(\sqrt d)$.

This is an estimate on the scalar error. At growing $\rho_d$, the scalar norm $(-\rho_d;U)_\infty$ also grows, so (9) should not be read as asserting a prefactor independent of $d$ at those radii.

## Sharp fixed-tail growth

The quadratic cost in the logarithm of the grand radius reflects actual growth of the dimension-normalized character family. Fix a tail $\tau\vdash b$ and $0<U<1$, and define

$$
M_\tau(\rho,U)
=\sup_{\substack{d\geq1\\d\geq b+\tau_1}}
\frac{\|X_{(d-b,\tau)}\|_{\rho,U}}
{p(d)f^{(d-b,\tau)}}.
\tag{12}
$$

For the empty tail, use $b=\tau_1=0$. Then

$$
\boxed{
\lim_{\rho\longrightarrow\infty}
\frac{\log M_\tau(\rho,U)}{(\log\rho)^2}
=\frac1{2\log(1/U)}.
}
\tag{13}
$$

For the upper bound, the [entire fixed-tail estimate](ward-hall-grand-valuation.md#entire-fixed-tail-bound) gives

$$
M_\tau(\rho,U)
\leq C_b\frac{\max(1,\rho)^b}{(U;U)_b}
(-\rho(1+U);U)_\infty.
\tag{14}
$$

Let $a_U=\log(1/U)$ and $L=\log\rho$. Splitting the product at $k\simeq L/a_U$ yields, for every fixed $c>0$,

$$
\log(-c\rho;U)_\infty
=\sum_{k\geq0}\log(1+ce^{L-a_Uk})
=\frac{L^2}{2a_U}+O_{c,U}(L+1).
\tag{15}
$$

For example, subtract $\max(0,L+\log c-a_Uk)$ from each summand: the remaining sum is bounded by two geometric series, while the subtracted arithmetic progression has the displayed quadratic asymptotic. Equations (14) and (15) prove the required limsup and finiteness of $M_\tau$ at every finite radius.

For the lower bound, the [highest-band character identity](ward-hall-character-band.md#column-projector-contraction) is

$$
[\xi^d]X_\mu=(-1)^d\operatorname{fd}_{\mu'}(u).
$$

The principal-specialization hook formula shows that the fake-degree polynomial has leading term $u^{n(\mu')}$ with coefficient one. For $\mu=(d-b,\tau)$,

$$
n(\mu')=\binom{d-b}2+\sum_i\binom{\tau_i}2.
$$

Hence

$$
M_\tau(\rho,U)
\geq\frac{\rho^dU^{\binom{d-b}2+\sum_i\binom{\tau_i}2}}
{p(d)f^{(d-b,\tau)}}
\tag{16}
$$

for every valid $d$. The tableau injection obtained by recording the labels below the first row gives

$$
f^{(d-b,\tau)}\leq\binom db f^\tau.
$$

Thus its logarithm is $O_\tau(\log(d+1))$ at fixed tail, while $\log p(d)=O(\sqrt d)$. Choose $d=b+n$, where $n$ is the nearest integer to $L/a_U+1/2$; the partition is valid for all sufficiently large $L$. Completing the square in (16) then gives

$$
\log M_\tau(\rho,U)
\geq\frac{L^2}{2a_U}
+\left(b+\frac12\right)L
-O_{\tau,U}(\sqrt L+\log(L+1)+1).
\tag{17}
$$

This proves the matching liminf in (13). In particular, no uniform fixed-tail bound polynomial in the grand radius can hold over all external degrees. The coefficient $1/(2\log(1/U))$ in the leading quadratic grand growth is optimal for each fixed tail.

## Remaining tail restriction

The transfer begins with an established complete error estimate at $(\rho_0,U_+)$. It therefore preserves its allowed tail set and cannot supply a new bound when $b$ is outside that set. Its gain is independent of the superexponential fixed-tail path constant: that constant never enters (2) or (7). The remaining source estimate at larger $b$, and the uniform all-tail norm with one exponential base, still require a separate improvement.
