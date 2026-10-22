# Positive pressure from coupled native microcore paths

Date: 2026-10-23. Paying the initial partition's thermal energy does not rescue a positive path estimate of the native source pressure. Many finite wavefront cores can be coupled by an ordering constraint. Their selected creation histories then have exactly the multiplicity of standard Young tableaux, while a fixed gap buffer makes every interaction between different cores uniformly inexpensive. The resulting positive paired-path generating function has a quadratic rank pressure that grows exponentially along the proposed corner whenever \(c<\pi^2\).

This is an obstruction to estimates that retain separate source paths positively. It does not lower-bound the actual signed source or index. The construction keeps complete normally ordered source histories, the initial bath weight, and the prescribed order of limits. The derivation awaits independent review.

## Finite core and positive path envelope

Use the balanced native multiplication matrix \(\widetilde M_N\) from [the creation shuffle](ward-native-creation-shuffle.md), with

\[
F(a,d)=\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)}.
\]

At a fixed point \(|h|=H<1\), \(|u|=U<1\), define the positive path envelope

\[
\begin{aligned}
E_{N,r}(Q;h,u)
={}&\sum_{\ell(\nu)\le N}Q^{|\nu|}
\sum_{\substack{\lambda\supseteq\nu\\|\lambda|-|\nu|=r}}
\left(\sum_{\sigma:\,\nu\nearrow\lambda}
|\operatorname{wt}(\sigma;h,u)|\right)^2,\\
\mathcal Z_N^+(z)
={}&\sum_{r\ge0}\frac{z^r}{r!}E_{N,r}(Q;h,u),
\qquad z>0,\\
\mathcal P^+(z)
={}&\limsup_{N\to\infty}\frac1{N^2}
\log\bigl(1+\mathcal Z_N^+(z)\bigr).
\end{aligned}
\tag{1}
\]

The inner paths are complete legal creation words, and the square pairs two independent such words with the same endpoint. The second word is reversed in the annihilation half. Thus (1) preserves normal order. A coefficient-norm estimate that first separates these complete path pairs dominates (1), since a joint coefficient norm dominates evaluation on its parameter torus.

Fix integers \(K,L\ge1\), and let \(n_0=KL\). The finite core partition \(\nu^0\) has \(K\) blocks of height \(L\), with lengths \(K-1,K-2,\ldots,0\). Follow the wavefront word from [the repeatable cycle](ward-native-wavefront-cycle.md): for each within-block row offset, process the blocks from bottom to top. One period adds a box to every row and returns all row gaps to their starting values.

Let \(a_p>0\), \(0\le p<n_0\), be the modulus of its successive balanced edges, and set

\[
J=\left(\prod_{p=0}^{n_0-1}a_p\right)^{1/n_0}.
\tag{2}
\]

The local trajectory extends periodically after each determinant shift. A positive periodic gauge is defined by

\[
g_0=1,\qquad g_{p+1}=\frac J{a_p}g_p,
\qquad g_{n_0}=g_0,
\qquad G=\max_{0\le p<n_0}g_p\ge1.
\tag{3}
\]

Thus \(a_p=Jg_p/g_{p+1}\). The gauge is only a finite bookkeeping device for the selected positive histories.

## Ordered copy and fixed gap buffer

Write \(\beta=-\log H\). Choose \(0<\varepsilon\le1\), and put

\[
B=2+\left\lceil\frac1\beta
\log\frac{16n_0}{\varepsilon}\right\rceil,
\qquad C=K-1+B.
\tag{4}
\]

For any integer \(m\ge1\), take \(N=mn_0\) and stack \(m\) copies of the core. Number them from top to bottom. The initial partition is

\[
\nu^{(m)}_{(j-1)n_0+a}
=C(m-j)+\nu^0_a,
\qquad 1\le j\le m,\quad1\le a\le n_0.
\tag{5}
\]

Adjacent cores have a boundary gap \(B\). Its area is exactly

\[
|\nu^{(m)}|
=m|\nu^0|+\frac{n_0 C m(m-1)}2.
\tag{6}
\]

Let \(l_j\) denote the number of local wavefront steps taken in core \(j\), and restrict to progress vectors

\[
l_1\ge l_2\ge\cdots\ge l_m\ge0.
\tag{7}
\]

A selected global step increases one \(l_j\) by one, retaining (7), and makes the prescribed next local wavefront addition in that core. These selected global paths are in bijection with ordinary Young-lattice paths on at most \(m\) rows.

To verify actual partition legality, write \(l_j=q_jn_0+p_j\), with \(0\le p_j<n_0\). Every row in that core has length

\[
C(m-j)+\nu^0_a+q_j+\chi_{p_j,a},
\qquad \chi_{p_j,a}\in\{0,1\}.
\]

The order in (7) implies \(q_j\ge q_{j+1}\). Consequently every boundary gap remains at least \(B-1\ge1\). Internal additions remain legal by the local wavefront construction. Distinct progress vectors give distinct actual endpoints, since the number of added boxes in each fixed row block recovers \(l_j\).

## Uniform interaction cost

Internal row-pair factors of a selected global edge are exactly its isolated-core factors. For an external row in a core at distance \(s\ge1\), the arm exponent satisfies

\[
a-1\ge B-2+(s-1)C.
\tag{8}
\]

Indeed, the row-length difference between the cores is at least
\(sC-(K-1)-1\); the two orientations in the balanced edge give (8) or the stronger bound with \(B-1\).

For every \(a,d\ge1\), all four monomials in \(F(a,d)\) have modulus at most \(H^{a-1}\). Hence

\[
\sqrt{|F(a,d)|}
\ge\frac{1-H^{a-1}}{1+H^{a-1}}.
\tag{9}
\]

There are at most \(2n_0\) external factors at each core separation. Let
\(t_s=H^{B-2+(s-1)C}\). Since \(t_s\le\varepsilon/(16n_0)\le1/16\), equations (8)–(9) and
\(\log((1+t)/(1-t))\le4t\) give

\[
\begin{aligned}
\log|\text{external factor}|
&\ge-8n_0\sum_{s\ge1}t_s\\
&=-\frac{8n_0H^{B-2}}{1-H^C}
\ge-\varepsilon.
\end{aligned}
\tag{10}
\]

This bound is uniform in \(m\), in the source degree, and in every selected progress vector. No independence assumption about the actual native interactions is used.

For a selected path of length \(r\) ending at the progress partition \(l\), equations (3) and (10) therefore imply

\[
|\operatorname{wt}(\sigma)|
\ge (Je^{-\varepsilon})^r
\prod_{j=1}^m g_{p_j}^{-1}
\ge G^{-m}(Je^{-\varepsilon})^r.
\tag{11}
\]

If \(f^l\) is the number of standard tableaux of \(l\), there are exactly \(f^l\) selected paths to this actual endpoint. Retaining these paths and the one initial bath partition gives

\[
\boxed{
E_{mn_0,r}(Q;h,u)
\ge Q^{|\nu^{(m)}|}G^{-2m}
(Je^{-\varepsilon})^{2r}
\sum_{\substack{l\vdash r\\\ell(l)\le m}}(f^l)^2.
}
\tag{12}
\]

The source entropy in (12) comes from interleaving individual local steps. Replacing a whole local cycle by one indivisible source event would lose this entropy and would not establish a quadratic pressure bound.

## Haar count and pressure

Schur expansion of \(p_1^r\), followed by Haar orthogonality on \(U(m)\), gives the exact combinatorial identity

\[
\sum_{\substack{l\vdash r\\\ell(l)\le m}}(f^l)^2
=\int_{U(m)}|\operatorname{Tr}U|^{2r}\,dU.
\tag{13}
\]

This auxiliary positive Haar integral only counts the selected Young paths. It is not an absolute value inserted into the physical native bath integral. Put

\[
x=zJ^2e^{-2\varepsilon}.
\]

Summing (12) now gives

\[
\mathcal Z_{mn_0}^+(z)
\ge Q^{|\nu^{(m)}|}G^{-2m}
\int_{U(m)}e^{x|\operatorname{Tr}U|^2}\,dU.
\tag{14}
\]

An elementary eigenangle restriction suffices. For \(0<a<1/2\), restrict all eigenangles to \([-\pi a,\pi a]\). Rescale \(\theta_j=a\phi_j\) in the Weyl integration formula. Concavity of sine gives

\[
\left|e^{ia\phi_i}-e^{ia\phi_j}\right|
\ge a\left|e^{i\phi_i}-e^{i\phi_j}\right|
\qquad(-\pi\le\phi_i,\phi_j\le\pi).
\]

The Jacobian and the squared Vandermonde therefore show that this event has Haar probability at least \(a^{m^2}\). On it,
\(|\operatorname{Tr}U|\ge m\cos(\pi a)\). Consequently

\[
\int_{U(m)}e^{x|\operatorname{Tr}U|^2}\,dU
\ge\exp\left[m^2\bigl(x\cos^2(\pi a)+\log a\bigr)\right].
\tag{15}
\]

In particular, \(a=1/4\) gives \(x/2-\log4\). Write \(\tau=-\log Q\). Taking \(m\to\infty\) at fixed core, parameters, and buffer, equations (6), (14), and (15) prove

\[
\boxed{
\mathcal P^+(z)
\ge
\frac{zJ^2e^{-2\varepsilon}/2-\log4}{n_0^2}
-\frac{\tau C}{2n_0}.
}
\tag{16}
\]

The finite gauge cost \(G^{2m}\) and the internal core area are only rank-linear costs. The gap buffer contributes the actual quadratic bath penalty displayed in (16). The subsequence \(N=mn_0\) is enough for the stated rank limsup.

## Physical corner and density

Choose the same anisotropic sequence as in the wavefront note:

\[
\begin{gathered}
\beta=\frac c\theta,\qquad
\delta=\frac12\theta^{-\kappa},\qquad
0<c<\pi^2,\quad\kappa>1,\\
H=e^{-\beta},\quad U=e^{-\delta},\quad
h=-H,\quad u=Ue^{i\pi/L},\\
L=\left\lfloor\sqrt{\frac\beta\delta}\right\rfloor,
\qquad
K=\left\lceil\beta^{-1}\log(1/\beta)\right\rceil.
\end{gathered}
\tag{17}
\]

The established complete-cycle limit is

\[
\beta\log J\longrightarrow\frac{\pi^2}{2}.
\tag{18}
\]

Fix \(\varepsilon=1\), take \(Q=U\), and first set \(z=e^{-\theta}\). Then

\[
\log(zJ^2e^{-2})
=\left(\frac{\pi^2}{c}-1\right)\theta+o(\theta).
\tag{19}
\]

The quantities \(n_0=KL\), \(B\), and \(C\) grow at most polynomially in \(\theta\), with logarithmic factors. Thus the positive term in (16) grows exponentially in \(\theta\), while its bath subtraction is only polynomial. In particular \(\mathcal P^+(e^{-\theta})>0\) for all sufficiently large \(\theta\), and

\[
\boxed{
\liminf_{\theta\to\infty}
\frac1\theta\log\mathcal P^+(e^{-\theta})
\ge\frac{\pi^2}{c}-1>0.
}
\tag{20}
\]

For every \(\theta\), all parameters and the finite core are frozen before taking the large-rank limit. Equation (20) takes the subsequent corner limit only after that rank limit.

The same exponential obstruction retains the actual first-mode source factor. Use the physical native substitution \(h=quw\), with

\[
q=U,\qquad u=Ue^{i\pi/L},\qquad
w=h/(qu),\qquad V=e^{-\theta}.
\]

The single-letter expansion in [the pressure criterion](corner-positive-pressure-criterion.md) has the first-mode source

\[
-a_1\frac{v}{1-v}\,p_1p_{-1},
\qquad
a_1=\frac{(1-q)(1-u)(1-w)}{1-h}.
\tag{21}
\]

Retaining its first positive \(v\)-degree at each insertion replaces \(z\) in (14)–(16) by \(V|a_1|\). At (17),

\[
|a_1|\sim\frac{\pi\delta}{L},
\qquad \log|a_1|=O(\log\theta),
\tag{22}
\]

so the exponential rate (19) is unchanged. The omitted higher source terms are not needed for this positive-path lower bound.

The density and common prefactor of the actual native packet can also be retained inside each absolute path term. From [the determinant-layer packet](corner-native-layer-source-packet.md),

\[
|D_{N,\nu}(h,u)|\ge D_-(H,U)^{-1}>0
\]

uniformly in \(N,\nu\). Moreover,

\[
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}
\quad\Longrightarrow\quad
|W_N|\ge
\frac1{(-U;U)_\infty(-H;H)_\infty}>0.
\tag{23}
\]

These are fixed-parameter constants, independent of rank. They do not change (16) or (20). Thus the obstruction applies even to an envelope that combines each complete physical path term, with its density and source factor, before taking its coefficient norm. It does not depend on separately majorizing these scalar factors.

## Remaining signed problem

The construction shows why the quadratic bath penalty alone cannot make a positive path method useful at this corner: the sharp local cycle rate is reproduced at linearly many cores, and the admissible interleavings supply the full Young-lattice source entropy. The resulting source pressure overwhelms the explicitly retained bath penalty.

There is no lower bound here for the actual signed packet. Different legal words can cancel inside one endpoint coefficient, different endpoints can cancel in the paired sum, and the thermal density remains analytic rather than positive. The complete repeated-endpoint coefficient in the wavefront note already demonstrates exponential cancellation of individual large words. A viable pressure estimate must retain such cancellation before replacing these histories by positive contributions.
