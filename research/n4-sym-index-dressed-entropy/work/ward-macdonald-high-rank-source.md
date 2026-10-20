# Macdonald source bound at high finite rank

The complete native source at independent complex Ward parameters \(q,u\) has a uniform joint coefficient bound once the finite rank exceeds \(O_{Q,U}(r\log(r+1))\), where \(r\) is the source degree. Its source cost is \(p(r)+1\), with one prefactor depending on the strict parameter radii. The cutoff is independent of the thermal radius and the grand fugacity radius. The complete grand-rank tail satisfies the corresponding geometric estimate. This is a whole high-rank group estimate; it does not control the lower ranks or establish the full character-tail conjecture.

The derivation combines the existing joint coefficient stability in [ward-marked-rank-defect.md](ward-marked-rank-defect.md), the retained native insertion bound in [ward-thermal-skew-insertion.md](ward-thermal-skew-insertion.md), and the positive scalar bath in [ward-scalar-pressure-gap.md](ward-scalar-pressure-gap.md). The new result is the quantitative high-rank group estimate with an explicit cutoff. It is new exploration and inherits those inputs' awaiting-review status; the stable kernel and rank-defect support are established inputs, not new claims of this note.

## Source and stable value

Use the ordinary native Macdonald parameters \((h,u)\). The parameter \(q\) is the independent bath fugacity. Let

$$
W_N(h,u)=\frac{1}{(u;u)_N(u^Nh;h)_\infty},
\qquad
D_{N,\lambda}(h,u)
=\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}.
\tag{1}
$$

The complete source from [ward-generic-growing-tail.md, equation (7)](ward-generic-growing-tail.md#exact-paired-kernel) is

$$
K_{N,r}(A,B)
=\sum_{\substack{\kappa\subseteq\lambda,\ |\lambda/\kappa|=r\\
\ell(\lambda)\leq N}}
q^{|\kappa|}D_{N,\lambda}
Q_{\lambda/\kappa}\!\left[\frac{A}{1-u};h,u\right]
P_{\lambda/\kappa}[-(1-q)B;h,u].
\tag{2}
$$

For \(r\geq1\) and \(\eta\vdash r\), define the contracted source

$$
\mathcal C_{N,\eta}(h;q,u)
=W_N(h,u)\left\langle K_{N,r}(A,B),s_\eta[AB]\right\rangle_{A,B}.
\tag{3}
$$

Both auxiliary pairings are ordinary bilinear Hall pairings. All minus signs inside alphabets are virtual. Write

$$
Z(x)=(x;x)_\infty^{-1},
\qquad
\Sigma_\eta(h)
=\sum_{\nu\vdash r}\chi^{\eta'}(\nu)
\prod_{m\in\nu}\frac{1}{1-h^m}.
\tag{4}
$$

The stable kernel of [the marked rank-defect note, equation (6)](ward-marked-rank-defect.md#kernel-and-stable-part), in the present normalization and after character contraction, is

$$
\boxed{
\mathcal S_\eta(h;q,u)
=(-1)^r Z(q)Z(u)\Sigma_\eta(h).
}
\tag{5}
$$

To prove this, first replace \(D_{N,\lambda}\) by one and remove the length restriction. The thermal skew Cauchy identity gives

$$
\sum_{\kappa\subseteq\lambda}q^{|\kappa|}
Q_{\lambda/\kappa}[X;h,u]P_{\lambda/\kappa}[Y;h,u]
=Z(q)\operatorname{Exp}\!\left[
\frac{(1-u)XY}{(1-h)(1-q)}
\right].
\tag{6}
$$

This identity follows mode by mode by taking the degree-weighted trace of adjoint multiplication followed by multiplication in the stable Macdonald space. Set \(X=A/(1-u)\) and \(Y=-(1-q)B\). The complete bath factor \(1-q\) cancels before any estimate, leaving

$$
K_{\infty,r}
=Z(q)\operatorname{Exp}\!\left[-\frac{AB}{1-h}\right]_{(r,r)}.
\tag{7}
$$

Also \(W_N\) tends coefficientwise to \(Z(u)\). The power-sum expansion of the exponential in (7) has coefficient

$$
\frac{(-1)^{\ell(\nu)}}{z_\nu}
\prod_{m\in\nu}(1-h^m)^{-1}
$$

on \(p_\nu[A]p_\nu[B]\), while \(s_\eta[AB]\) has coefficient \(\chi^\eta(\nu)/z_\nu\). The double Hall pairing supplies \(z_\nu^2\). Thus no factor \(z_\nu^{-1}\) remains in (4). Finally,

$$
(-1)^{\ell(\nu)}\chi^\eta(\nu)
=(-1)^r\chi^{\eta'}(\nu),
$$

which proves (5). In particular, the stable source at \(h=q=u=0\), for \(\eta=(1^r)\), has absolute value \(p(r)\), rather than one.

For the joint Taylor coefficient norm, put

$$
\|F\|_{H,Q,U}
=\sum_{a,n,m\geq0}|[h^a q^n u^m]F|H^aQ^nU^m,
\qquad
\delta=1-H.
$$

Character boundedness immediately yields

$$
\|\mathcal S_\eta\|_{H,Q,U}
\leq Z(Q)Z(U)f^\eta p(r)\delta^{-r}.
\tag{8}
$$

## Joint coefficient stability

The support theorem of [ward-marked-rank-defect.md, equation (14)](ward-marked-rank-defect.md#charge-support) gives, for \(N>r\),

$$
\boxed{
[q^n u^m]\bigl(\mathcal C_{N,\eta}-\mathcal S_\eta\bigr)=0
\quad\text{whenever}\quad n+m<N-r.
}
\tag{9}
$$

The equality holds as a full thermal power series, not just at a positive value of \(h\). The Haar source in that note is \((h;h)_\infty W_NK_N\), with the simultaneous source sign alphabet removed as allowed there. Its extra thermal scalar is independent of \(q,u\) and invertible, so its joint support is unchanged. The following restatement in native bath variables explains how the established support applies to (2).

Fix a bath partition \(\kappa\) of size \(n_0\). Every upper partition in its degree-\(r\) source has size \(n_0+r\), and therefore \(\ell(\lambda)\leq n_0+r\). For an included partition,

$$
D_{N,\lambda}-1
=O\!\left(u^{N-\ell(\lambda)}\right)
$$

when \(\ell(\lambda)<N\); at \(\ell(\lambda)=N\), the asserted lower bound is the trivial order zero. Native Macdonald source coefficients are regular power series in \(u\) at zero, with thermal coefficients analytic for \(|h|<1\). The substitution \(-(1-q)B\) is polynomial in \(q\) in fixed source degree and introduces no negative power. Thus multiplication by the bath factor \(q^{n_0}\) makes every finite-norm defect have joint degree at least

$$
n_0+N-\ell(\lambda)\geq N-r.
$$

An omitted partition with \(\ell(\lambda)>N\) requires \(n_0+r\geq N+1\), so its bath degree alone is at least \(N+1-r\). Finally,

$$
W_N-Z(u)=O(u^N),
$$

and this contributes no lower joint degree. These three contributions prove (9). They also justify the coefficientwise stable limit used in (5).

Consequently, if \(Q<Q_1<1\), \(U<U_1<1\), and

$$
\tau=\max(Q/Q_1,U/U_1)<1,
$$

then

$$
\boxed{
\|\mathcal C_{N,\eta}-\mathcal S_\eta\|_{H,Q,U}
\leq\tau^{N-r}
\|\mathcal C_{N,\eta}-\mathcal S_\eta\|_{H,Q_1,U_1},
\qquad N>r.
}
\tag{10}
$$

Only the defect receives this radius transfer. No separate Macdonald projector is estimated.

## Explicit radius choice

Fix \(0<Q,U<1\). The following choices make every cutoff constant explicit:

$$
Q_1=\frac{1+Q}{2},
\qquad
Q_2=\frac{1+Q_1}{2},
\qquad
U_1=\frac{1+U}{2},
$$
$$
\tau=\max(Q/Q_1,U/U_1),
\qquad
\sigma=\frac{1+\tau}{2},
\qquad
\alpha=\frac{\tau}{\sigma}<1,
$$
$$
a=\log(Q_2/Q_1)>0,
\qquad
c=(1-Q_2)(1-U_1),
\qquad
V=1-c.
\tag{11}
$$

Here \(\sigma\) is an auxiliary rank radius; it need not equal or exceed the final grand radius \(\rho\). It is chosen above \(\tau\) so that the radius-transfer gain dominates extraction of one finite-rank coefficient.

Let \(C_{U_1}\) be the raw power-sum multiplication constant at ordinary parameter radii \((1,U_1)\) in [ward-macdonald-skew.md, equation (6)](ward-macdonald-skew.md#endpoint-restriction), and set

$$
L=8C_{U_1}^2(2+a^{-1}),
\qquad
F_r=(r!)^5r^r,
$$
$$
G(\sigma,Q_2,U_1)
=\prod_{i,j\geq0}(1-\sigma Q_2^iU_1^j)^{-1},
$$
$$
A_{\rm bath}
=\frac{e^L\sigma G(\sigma,Q_2,U_1)}{c},
\qquad
A=\max\!\left(A_{\rm bath},Z(Q_1)Z(U_1)\right).
\tag{12}
$$

These are finite and independent of \(r,N,H,\rho\). Define also

$$
Z_V(H)=(VH;H)_\infty^{-1}.
$$

The retained insertion bound, enlarged only in the bath radius from \(Q_1\) to \(Q_2\), gives

$$
\sum_{N\geq1}\sigma^N
\|\mathcal C_{N,\eta}\|_{H,Q_1,U_1}
\leq A_{\rm bath}f^\eta F_r\delta^{-3r}Z_V(H).
\tag{13}
$$

For clarity, the insertion estimate before summing its bath is

$$
Q_1^n\|\mathcal J_{N,\kappa,r}\|
\leq Q_2^n L^r(r!)^4r^r\delta^{-3r}
\leq e^LQ_2^nF_r\delta^{-3r},
$$

where \(n=|\kappa|\) and the paired source norm is weighted by the two Schur dimensions. The inequality \(L^r\leq e^Lr!\) places all parameter dependence outside the source-degree factor. Contraction against \(s_\eta[AB]\) costs at most \(f^\eta\), as in the generic growing-tail note.

The positive completed bath then supplies

$$
\begin{aligned}
&\sum_{N\geq1}\sigma^N
\sum_{\ell(\kappa)\leq N}Q_2^{|\kappa|}
(W_ND_{N,\kappa})(H,U_1)\\
&\qquad\leq
\sigma G(\sigma,Q_2,U_1)
\frac{(Q_2U_1;H)_\infty}
{(Q_2;H)_\infty(U_1;H)_\infty}.
\end{aligned}
\tag{14}
$$

The elementary inequality

$$
Q_2^m+U_1^m-(Q_2U_1)^m
\leq(Q_2+U_1-Q_2U_1)^m=V^m
$$

implies that the product ratio in (14) is at most

$$
\frac1{(V;H)_\infty}=\frac{Z_V(H)}{c}.
$$

For example, the inequality follows by taking \(m\) independent pairs of Bernoulli events of probabilities \(Q_2,U_1\): the union of the two events that one coordinate succeeds in every pair is contained in the event that at least one coordinate succeeds in each pair. Equivalently, it is a polynomial probability identity. This proves (13) with the constants in (12), without needing a dilogarithm asymptotic.

## Uniform high-rank estimate

The pressure comparison is

$$
\log\frac{Z_V(H)}{Z(H)}
=-\sum_{m\geq1}\frac{1-V^m}{m}\frac{H^m}{1-H^m}
\leq c-\frac{c}{\delta}.
$$

Therefore, for \(r\geq1\),

$$
\delta^{-2r}\frac{Z_V(H)}{Z(H)}
\leq e^c\left(\frac{2r}{ec}\right)^{2r},
\qquad 0\leq H<1.
\tag{15}
$$

Extracting the \(N\)-th rank coefficient from (13), then applying (8) and (10), gives

$$
\begin{aligned}
\|\mathcal C_{N,\eta}-\mathcal S_\eta\|_{H,Q,U}
&\leq f^\eta\tau^{N-r}\left[
A_{\rm bath}\sigma^{-N}F_r\delta^{-3r}Z_V(H)
 +Z(Q_1)Z(U_1)p(r)\delta^{-r}
\right]\\
&\leq A f^\eta\tau^{-r}\alpha^N M_r\delta^{-r}Z(H),
\end{aligned}
\tag{16}
$$

where

$$
M_r=e^cF_r\left(\frac{2r}{ec}\right)^{2r}+p(r).
\tag{17}
$$

In the second line, \(\tau^N\leq\alpha^N\), since \(\sigma<1\). Define the integer cutoff

$$
\boxed{
N_0(r;Q,U)=
\max\!\left\{
r+1,\;
\left\lceil
\frac{r\log(1/\tau)+\log M_r}{\log(1/\alpha)}
\right\rceil
\right\}.
}
\tag{18}
$$

Every \(N\geq N_0\) then satisfies

$$
\boxed{
\|\mathcal C_{N,\eta}\|_{H,Q,U}
\leq A\bigl(p(r)+1\bigr)f^\eta\delta^{-r}Z(H).
}
\tag{19}
$$

Indeed, (18) makes the defect bound in (16) at most \(Af^\eta\delta^{-r}Z(H)\), and (8) bounds the stable contribution by \(Ap(r)f^\eta\delta^{-r}Z(H)\). All thermal coefficients and both independent tangential coefficient directions are included.

For the fixed radii in (11),

$$
\log M_r=O_{Q,U}(r\log(r+1)),
\qquad
N_0=O_{Q,U}(r\log(r+1)).
$$

The source factor \(p(r)+1\) is subexponential. A simple universal exponential version is \(p(r)+1\leq2^r\) for \(r\geq1\). Neither \(H\) nor \(\rho\) enters the cutoff.

## Complete grand-rank tail

The full Ward prefactor is

$$
R_\infty(\xi;q,u)=(\xi;q)_\infty(\xi u;u)_\infty,
$$

with finite coefficient norm

$$
J(\rho,Q,U)=(-\rho;Q)_\infty(-\rho U;U)_\infty,
\qquad 0\leq\rho<1.
$$

Summing (19) over the entire high-rank group gives

$$
\boxed{
\left\|
R_\infty
\sum_{N\geq N_0}\xi^N\mathcal C_{N,\eta}
\right\|_{\rho,H,Q,U}
\leq
\frac{\rho^{N_0}}{1-\rho}
J(\rho,Q,U)\,
A\bigl(p(r)+1\bigr)f^\eta
\delta^{-r}Z(H).
}
\tag{20}
$$

The prefactor is retained as a complete product. This estimate does not replace the full paired kernel's separate factor \(\Pi_h(A,B)\); moving that factor to a character test uses the existing finite heat contraction.

The unestimated group is \(1\leq N<N_0(r;Q,U)\). In particular, (20) is not an all-rank source theorem, and increasing the permitted thermal pressure does not by itself bound that lower group. The result isolates a finite-rank range while preserving a universal source base and the full independent complex-parameter norm.
