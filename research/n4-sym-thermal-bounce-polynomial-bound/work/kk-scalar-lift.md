# Dimension three KK scalar on an Einstein black brane

## Result

The actual chiral scalar in the $[0,3,0]$ representation has a linear metric–five-form lift on **any** five-dimensional Einstein factor with $R_{\mu\nu}=-4g_{\mu\nu}$, including the neutral AdS black brane. The lift does not require its five-dimensional Weyl tensor to vanish. Its two-derivative equation is $(\Box_5+3)q=0$.

In units of the common curvature radius, let $Y$ be a scalar harmonic of degree three on the unit five-sphere, so $\nabla_S^2Y=-21Y$. The metric fluctuation is

\[
\boxed{
h_{\mu\nu}=Y(\nabla_\mu\nabla_\nu q-3g_{\mu\nu}q),
\qquad
h_{ab}=6qYg_{ab},
\qquad h_{\mu a}=0.
}
\tag{1}
\]

Use first the reduced five-form convention of Lee–Minwalla–Rangamani–Seiberg (LMRS), in which

\[
F_0=\operatorname{vol}_5+\operatorname{vol}_S,
\qquad R_{MN}=\frac4{4!}F_{MPQRS}F_N{}^{PQRS}.
\tag{2}
\]

In the corresponding gauge, the four-form perturbation is

\[
\boxed{
a_4=Y\,*_5dq-q\,*_SdY,
\qquad \delta F_5=da_4.
}
\tag{3}
\]

The standard type-IIB convention used in the eight-derivative tensor has $R_{MN}=F^{\rm std}_{MPQRS}F_N^{{\rm std}\,PQRS}/96$. Therefore

\[
\boxed{F_5^{\rm std}=4F_5,\qquad \delta C_4^{\rm std}=4a_4.}
\tag{4}
\]

Missing this factor four would change every five-form term in the higher-derivative variation relative to the metric terms. Equations (1)–(3) are an on-shell linear lift. They do not specify a nonlinear KK ansatz or an off-shell action restriction, and do not make the first variation of the completion tensor $\mathcal T$ vanish.

## Source convention and canonical field

The original linear diagonalization is in [LMRS, hep-th/9806074v3, equations (3.1)–(3.14)](https://arxiv.org/pdf/hep-th/9806074v3). Its scalar variables obey

\[
h_S{}^a{}_a=10kqY,\qquad b=-q,
\qquad m_k^2=k(k-4),
\tag{5}
\]

after the heavier scalar $t$ is set to zero. The explicit canonically normalized lift is collected in [Zarembo, arXiv:1008.1059v3, equations (2.10), (2.17)–(2.18)](https://arxiv.org/html/1008.1059v3#S2.SS1). In tensor-normalized harmonics

\[
Y_I(n)=K^I_{i_1\cdots i_k}n^{i_1}\cdots n^{i_k},
\qquad K^I\cdot K^J=\delta^{IJ},
\]

the canonical real five-dimensional field $s_I$ is related to $q_I$ by

\[
q_I=\frac{s_I}{\mathcal N_k},\qquad
\mathcal N_k^2=
\frac{N^2k(k-1)}{2^{k-3}\pi^2(k+1)^2},
\qquad
\mathcal N_3^2=\frac{3N^2}{8\pi^2}.
\tag{6}
\]

Its quadratic Euclidean action is $\frac12\int\sqrt g[(\nabla s)^2-3s^2]$. The harmonic norm is

\[
\int_{S^5}Y_IY_J\,d\Omega
=\frac{\pi^3}{2^{k-1}(k+1)(k+2)}\delta_{IJ},
\qquad \int Y^2=\frac{\pi^3}{80}\quad(k=3).
\tag{7}
\]

For example, the raw quadratic coefficient $240$ for $q_3$ combines with the ten-dimensional Einstein prefactor $4N^2/(2\pi)^5$ and (7) to give exactly $\mathcal N_3^2$.

The problem's real polarization is represented by

\[
e=(1,i,0,0,0,0)/\sqrt2,
\qquad
Y=\frac{(e\cdot n)^3+(e^*\cdot n)^3}{\sqrt2}.
\tag{8}
\]

Its symmetric traceless tensor has norm one, and it obeys (7). This is the real component of the desired charge-three multiplet, rather than a dilaton or a spectator scalar.

The canonical scalar has the standard vacuum source kernel $K_3(z,x;y)=2z^3/[\pi^2(z^2+|x-y|^2)^3]$. To couple a boundary source $J$ to an operator with unit two-point function, set

\[
s_{(0)}=\frac\pi2J,
\qquad
s(z,x)=\frac1\pi\int d^4y\,
\frac{z^3J(y)}{(z^2+|x-y|^2)^3}
\tag{9}
\]

in vacuum; $s\sim z\,s_{(0)}$ is the corresponding distributional boundary condition. Equivalently $O=\pi\lim_{z\to0}z^{-3}s$ in the extrapolate convention. The same asymptotic source normalization fixes the thermal boundary problem, with a different regular bulk solution.

Equations (6) and (9) are the classical large-rank bulk normalization. The exact finite-rank external normalization of problem 117 is known independently from its protected vacuum two-point function. Relative to the planar cubic trace normalization it has factor $N^2/\sqrt{(N^2-1)(N^2-4)}$, following from the color norm in [sym-control.md](sym-control.md). This is an external normalization conversion; it does not turn the classical bulk action into a complete finite-rank dictionary.

## Direct Einstein-factor extension

The cited vacuum lift can be extended without assuming a maximally symmetric five-dimensional Riemann tensor. The following direct verification explains why no independent Weyl-dependent mixing is needed at the linear two-derivative level.

For any integer $k\geq2$, put

\[
K=k(k+4),\qquad M=k(k-4),
\qquad
A=-\frac{2k(k-1)}{k+1},\quad
B=\frac4{k+1},\quad C=2k.
\tag{10}
\]

Let $\Box_5q=Mq$, $\Box_SY=-KY$, and use

\[
h_{\mu\nu}=Y(Ag_{\mu\nu}q+B\nabla_\mu\nabla_\nu q),
\qquad h_{ab}=CqYg_{ab},\qquad h_{\mu a}=0,
\tag{11}
\]

with (3). The traces are

\[
h_M=(5A+BM)qY=-6kqY,
\quad h_S=5CqY=10kqY,
\quad h=4kqY.
\tag{12}
\]

For the external Ricci variation, the Hessian part is a five-dimensional infinitesimal diffeomorphism:

\[
B\nabla_\mu\nabla_\nu q
=\mathcal L_{(B/2)\nabla q}g_{\mu\nu},
\qquad
\delta R_{\mu\nu}\big|_{\rm Hessian,\,5d}
=-4B\nabla_\mu\nabla_\nu q.
\tag{13}
\]

Equation (13) follows from covariance of the Ricci tensor and $R_{\mu\nu}=-4g_{\mu\nu}$. It includes all Riemann-commutator terms, including the black-brane Weyl tensor. Replacing those commutators individually by their pure-AdS values is unnecessary and would obscure the cancellation.

The remaining conformal and sphere-derivative terms give

\[
\begin{aligned}
\delta R_{\mu\nu}
={}&Y\left[-4B-\frac32A-\frac52C+\frac12KB\right]
\nabla_\mu\nabla_\nu q
+\frac12A(K-M)qYg_{\mu\nu}\\
={}&-4BY\nabla_\mu\nabla_\nu q+4kAqYg_{\mu\nu}.
\end{aligned}
\tag{14}
\]

Similarly, the internal and mixed components are

\[
\begin{aligned}
\delta R_{ab}
&=\left(-\frac32C+3k\right)q\nabla_a\nabla_bY
+\frac12C(K-M)qYg_{ab}
=4kCqYg_{ab},\\
\delta R_{\mu a}
&=-2(A+B+C)\nabla_\mu q\nabla_aY
=-8\nabla_\mu q\nabla_aY.
\end{aligned}
\tag{15}
\]

Only the Ricci condition enters the divergence identity $\nabla^\nu\nabla_\mu\nabla_\nu q=\nabla_\mu\Box q-4\nabla_\mu q$ used here.

In reduced five-form units, (3) gives the pure external and internal coefficients

\[
\delta F\big|_{(5,0)}=MqY\operatorname{vol}_5,
\qquad
\delta F\big|_{(0,5)}=KqY\operatorname{vol}_S,
\tag{16}
\]

and the mixed form $dY\wedge *_5dq-dq\wedge *_SdY$. The first variation of the flux stress tensor in (2) is

\[
\begin{aligned}
\delta\mathcal E_{\mu\nu}
&=-4h_{\mu\nu}+4h_Mg_{\mu\nu}-8MqYg_{\mu\nu}\\
&=-4BY\nabla_\mu\nabla_\nu q+4kAqYg_{\mu\nu},\\
\delta\mathcal E_{ab}
&=4h_{ab}-4h_Sg_{ab}+8KqYg_{ab}
=4kCqYg_{ab},\\
\delta\mathcal E_{\mu a}
&=-8\nabla_\mu q\nabla_aY.
\end{aligned}
\tag{17}
\]

The metric-inverse variations in the first two lines are essential. Equations (14)–(17) prove every component of the linear Einstein equation on the arbitrary Einstein product.

## Linear self-duality

Choose Lorentzian product orientation so $*_ {10}\operatorname{vol}_5=\operatorname{vol}_S$ and $*_ {10}\operatorname{vol}_S=\operatorname{vol}_5$. For a fixed differential form $\omega$, the metric variation of the Hodge star is

\[
\delta(*\omega)
=*\left[\frac12h\,\omega-h^\sharp\!\cdot\omega\right],
\tag{18}
\]

where $h^\sharp\!\cdot$ acts on every covariant form slot. By (12),

\[
\delta(*F_0)
=8kqY(\operatorname{vol}_S-\operatorname{vol}_5).
\tag{19}
\]

The difference between the two coefficients in (16) is $M-K=-8k$, so their antiself-dual part is exactly (19). The mixed form in (3) is self-dual in the same product orientation. Consequently

\[
\boxed{\delta F-*\delta F=\delta(*F_0),}
\tag{20}
\]

as required by varying $F=*F$. The Bianchi identity is automatic because $\delta F=da_4$. The metric perturbation and four-form perturbation must be continued together to Euclidean signature; the electric five-form becomes complex and the Lorentzian star condition analytically continues with its usual phase. Setting the Euclidean electric flux real while retaining Lorentzian self-duality would not be this lift.

## Useful spherical contractions

The quadratic angular contractions needed after substitution into a local scalar invariant include

\[
\begin{aligned}
\int Y^2&=z_3,&
\int \nabla_aY\nabla^aY&=21z_3,\\
\int \nabla_a\nabla_bY\nabla^a\nabla^bY&=357z_3,&
\int |\nabla_a\nabla_bY-\tfrac15g_{ab}\Box_SY|^2
&=\frac{1344}{5}z_3,
\end{aligned}
\qquad z_3=\frac{\pi^3}{80}.
\tag{21}
\]

The second-derivative identity follows by integration by parts and $R_{ab}=4g_{ab}$: $\int|\nabla^2Y|^2=K(K-4)\int Y^2$. These are contracted scalar identities; they should not be interpreted as averaging fixed tangent-frame components pointwise.

## Boundary of the result

The lift above fixes the actual on-shell linear probe and its normalization, and proves that black-brane Weyl curvature does not create an additional two-derivative linear mixing term. It does not imply that higher-derivative curvature couplings vanish. In particular, the first variation of $\mathcal T$ receives both $\delta F$ and metric-connection/Hodge terms from (1)–(4).

At first order in an eight-derivative coefficient $\gamma$, the corrected on-shell generating functional is $S_0[\Psi_0(J)]+\gamma S_1[\Psi_0(J)]$, where $\Psi_0(J)$ is the full two-derivative solution with boundary source $J$. Its quadratic correction contains

\[
\delta_J^2S_1[\Psi_0(J)]\big|_{J=0}
=S_1''[\Psi_0](\Psi_1,\Psi_1)
+S_1'[\Psi_0]\Psi_2.
\tag{22}
\]

Here $\Psi_1$ is the lift derived above and $\Psi_2$ is the second-order two-derivative response. Since the neutral thermal background has a nonzero eight-derivative source, the second term in (22) cannot generically be dropped. An equivalent calculation expands the two-derivative quadratic operator on the corrected background and uses a consistent nonlinear field convention. Thus this note supplies the required linear input to the full quadratic calculation, without claiming that insertion of (1) into the bare $C^4$ Hessian already computes the thermal two-point correction.
