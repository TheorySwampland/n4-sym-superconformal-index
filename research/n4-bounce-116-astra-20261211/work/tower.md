# A countably infinite system at every coupling

In [the mass argument](mass.md) the uniform estimate was needed only on two terminal arcs. An actual infinite tower at fixed coupling also needs a construction connecting those arcs to the right physical germ. We give one under fixed-label compactness assumptions. Together with [the kinetic argument](kinetic.md) this gives an obstruction for a countably infinite, coupled, second-order system with no common speed. The hypotheses are model conditions. An exact string equation and the required estimates for it are missing.

## Precise version

For each $j$ take a channel Hilbert space $\ell^2$, with $M=M_j$ diagonal of finite multiplicity, $M\ge1$, $M e_1=e_1$ and entries tending to infinity. Multiplicities can depend arbitrarily on level and label. Use the potential and equation
$$
 \begin{aligned}
 V_j&=-1/(4x^2)+M^2F(x)+B_*(x)e_1 e_1^t+D_j(x),\\
 (I+P_j(x))\partial_t^2\Psi+(-\partial_x^2+V_j(x))\Psi&=0
 \end{aligned}
 \tag{1}
$$
with $F,B_*$ as in [the mass decomposition](mass.md#form-of-the-result). The singular scalar term multiplies the identity. Use the same real-time boundary matching and temperature convention as in [the wave theorem](wave.md#thermal-and-wave-hypotheses). Assume the following for each small fixed end circle and all sufficiently late labels.

* On the finite real interval needed for the seed the matrices are real symmetric. The unweighted smallness (2) of [the kinetic result](kinetic.md#result) holds throughout the path neighborhoods, with the required real causal margin. On the terminal arcs take the weighted assumptions there and [(2) of the mass result](mass.md#form-of-the-result) for $D_j$, for **some** $\sigma_0>0$ independent of the radius and label, including the transposed lift requirements.
* At a **fixed label** on all the lifted chord neighborhoods of the connecting paths, including the arcs, suppose the matrices
  $$
   e^{\sigma M} D_j(x)e^{-\sigma M}M^{-2},
   \qquad e^{\sigma M}P_j(x)e^{-\sigma M}
   \tag{2}
  $$
  and their versions for transposed inputs are uniformly approximable in norm by finite channel sections, for every bounded interval $0\le\sigma\le\Sigma$. We allow an additional part of $P_j$ commuting with $M$ without this approximation. Require holomorphy in $x$ away from zero, boundedness up to zero in the required sectors, and the first-column estimate $O(|x|^\eta)$ for (2) including transposed inputs. Here one can use arbitrarily large constants depending on the fixed label, the fixed circle, and $\Sigma$. The requirements concern the compact chord sets with a small neighborhood, including near zero the specified sector bounds. In fact one sufficiently long finite interval of weights on these sets will suffice, as explained below.

The entries of (2) are first interpreted on the coordinate vectors and then by bounded extension. Equivalently one can assume norm-continuous compact-operator families in $(x,\sigma)$ on these sets including their endpoints at zero, with the stated rate on the first columns. The uniform finite section property follows by a finite covering. The estimates do not require a bound on the mass counting function.

**Conclusion.** The physical causal response at each sufficiently late fixed label is constructed locally at the real seed by the semibounded wave form below. It has analytic continuation along both paths to the terminal arcs, given by the limits of the corresponding finite-channel germs. On the arcs these limits tend to the classical response as $j\to\infty$. The common-width proposition for responses matched to (1) is false.

## Real seed

Fix the label. Work on $0<x<L$ with a far Dirichlet condition and $L$ slightly beyond the required causal region about the seed $t=1/2$. This is possible by the real margin hypothesis. On this interval $F$ is positive, comparable to $x^{-2}$. The base form with $D_j=0$, after adding a sufficiently large multiple of the squared norm, is equivalent to
$$
 \|U'\|^2+\|M U/x\|^2+\|U\|^2 .
 \tag{3}
$$
Use the closure of compactly supported finite-channel fields, and use (1) in the real scalar product with complexification for spectral theory. The claim follows from the one-dimensional Hardy inequality and boundedness of $B_*$. For multiplication by $D_j$, subtract a finite section, leaving a symmetric remainder $D_{\rm tail}$ with $\|D_{\rm tail}M^{-2}\|\le\epsilon$, uniformly in $x$. Then $\|M^{-1}D_{\rm tail}M^{-1}\|\le\epsilon$ by the three-lines theorem between the two adjoint endpoint bounds, first in finite sections and then by density. This is arbitrarily small relative to (3), and the finite section is bounded at this fixed label. Thus we have a closed semibounded form, uniformly bounded below also in every finite section. Use the equivalent Hilbert product defined by multiplication by $I+P_j$, which is uniformly positive at the seed.

The associated wave operator has the required finite speed. For example first take the finite sections, where the energy flux proof on truncated cones gives speed at most $(1-\|P_j\|_\infty)^{-1/2}$, and then pass to the limit. On any such finite section the bounded lower-order terms away from zero only contribute a Gronwall constant, and the singular boundary can be approached with an interior Dirichlet cutoff. To justify passage to the full space, take an increasing sequence of spectral cutoffs of $M$. The union of their form domains is dense in (3). At a sufficiently negative spectral parameter the restricted resolvent solution is the Galerkin projection in a coercive form of the full one, hence converges strongly. This also gives strong convergence, after the corresponding Hilbert projections, for continuous functions of the operator vanishing at infinity, by uniform polynomial approximation in that resolvent. Apply it to $\sin(t\sqrt z)/\sqrt z$ on the common lower-bounded spectral interval. The convergence is uniform on bounded time intervals, by compactness of this family in the uniform norm. A physical force $F$ in the unweighted product corresponds to $(I+P_j)^{-1}F$ in the weighted space. Projection in the latter space gives exactly the compressed kinetic inverse acting on the compressed force.

The two lift forces from [the wave pairing](wave.md#separated-boundary-pairing), including the terms $P_j\partial_t^2 E$, are in $L^1_T L^2_X$ by (2) at $\sigma=0$ and the first-column condition. Their finite sections are exactly the compressions, since the lifts use only $e_1$. We obtain convergence of the separated physical kernel in distributions at the seed. The response is independent of the artificial far boundary. No discretization of the spatial coordinate or of the temperature is used.

## An estimate for fixed-label continuation

The issue on the connecting paths is the lack of uniformity of the prefactor $C_j$ in [(3) of the kinetic estimate](kinetic.md#a-family-of-potential-insertions) **over all finite sections of this one label**. We need that uniformity without requiring small kinetic mixing in a large exponential norm.

Fix a sufficiently small circle and the slightly extended path charts used there. In the real diamond use as before
$$
 H=-\partial_X^2-1/(4X^2)+M^2 F_+(X)
$$
with $F_+$ positive and flattened near one before the end of its original interval of definition. Require $F_+(X)\ge c/X^2$ and $F_+(X)-1/X^2$ bounded near zero. On the whole fixed collection of paths and small charts we have
$$
 I=\sup_\gamma\int \sup_X X\,|\Delta_\gamma(T,X)|\,dT<\infty ,
 \qquad
 \Delta_\gamma=\gamma'(u)\gamma'(v)F(\gamma(u)-\gamma(v))-F_+(X).
 \tag{4}
$$
This time use just the boundedness of the chord sets away from the singularity and cancellation of the inverse square at zero, as in [the mass proof](mass.md#diagonal-optical-ray). The constant may depend on the fixed circle. Choose $\Sigma>2c^{-1/2}(I+1)$. The fixed-label requirement in (2) only needs this much weight, in addition to the small terminal weights.

Use a mass weight which is constant on an initial block of channels,
$$
 Z=(M-L_0)_+,\qquad e^{\sigma Z},\qquad 0\le\sigma\le\Sigma .
$$
For sufficiently large $L_0$, uniformly in the charts and $\sigma$, the conjugated kinetic perturbation has norm at most $2d_j$, replacing $d_j$ if necessary by any positive upper bound tending to zero. To prove it, subtract the commuting part and look at the norm of the change under conjugation. The low-low block $M\le L_0$ does not change. In the high-high block the conjugation is the original one with $M$. In the high-low block take the old conjugation and then multiply on the right by $e^{\sigma(M-L_0)}$ on the low space, a contraction. In the low-high block use the unweighted operator multiplied on the right by $e^{-\sigma Z}$. All three changed blocks and the old tails are small by (2). This proves the bound. The first-column estimates in the flattened weight can cost a label-dependent constant, since the lifts enter at most twice. Exactly the same block proof applies to the tails of $D_j M^{-2}$.

To see the energy estimate explicitly, put $J=\min(M,L_0)$ and $M=J+Z$. Split the large mass perturbation as
$$
 M^2\Delta_\gamma=JM\Delta_\gamma+ZM\Delta_\gamma .
$$
The first term maps energy into $L^2$ with an integrable norm bounded using $L_0$ and (4). It can enter the ordinary Gronwall estimate, without any loss of weight. The second term spends $\delta_\sigma$ of weight at cost
$$
 \frac{c^{-1/2}}{e\,\delta_\sigma}\sup_X X|\Delta_\gamma(T,X)|
$$
by the Hardy estimate $\|MU/X\|\le c^{-1/2}\|H^{1/2}U\|$. Likewise write the transformed $D_j$ as $Q M^2$ with $Q=\gamma'(u)\gamma'(v)D_j(\gamma(u)-\gamma(v))M^{-2}$. Use $Q JM$ at fixed-label Gronwall cost. For $Q ZM$ only the high **columns** of $Q$ are used, and their conjugated norm is arbitrarily small uniformly by increasing $L_0$. Thus the integral of the additional weight loss coefficient before $c^{-1/2}$ can be made smaller than one. The remaining $B_*$ and Schwarzian terms are bounded at fixed radius. All Gronwall costs are finite and independent of the channel cutoff. A map from energy to $L^2$ suffices for this step since its force is integrated in time. In particular the resulting propagator still has an $L^2$ displacement bound with a factor of elapsed time by integrating its energy bound for the time derivative.

Now use the ordered estimates of [the kinetic argument](kinetic.md#keeping-the-factorial-with-unbounded-masses) with $\Sigma$ in place of $\sigma_0$. The geometric sum converges by (4) and our choice of $\Sigma$. The factorial for the auxiliary potential remains unchanged, with $2d_j$ in place of $d_j$. Hence (3)–(4) there give an analytic kernel bounded independently of the finite section at this fixed label, on each connecting chart. The only smallness imposed for the convergence radius is the original unweighted kinetic smallness on this path, and all constants multiplying $d_j$ **inside** its geometric factor can be chosen independently of label. All other costs, including $L_0$, are in the prefactor.

## Identification and limit

The finite-section kernels converge in distributions at the real seed and are locally bounded holomorphic families there. Thus their holomorphic limits are unique and the convergence is locally uniform. Apply the same argument successively on overlapping charts, using uniqueness on the overlap, to identify the continued kernel along each path. On the terminal arcs use the original, **unflattened** small-weight assumptions, which are inherited by orthogonal finite sections commuting with $M$. The uniform estimates of [the mass proof](mass.md#passage-to-the-boundary-pairing) and [the kinetic extension](kinetic.md#recovering-a-kinetic-perturbation) there survive the section limit. They give the classical value on the arcs in the large-label limit. The same weighted circle integral contradicts a common width.

The two kinds of estimates are distinct. For example Gaussian decay in oscillator level at a fixed label can allow every fixed exponential mass weight there, while the resulting constants may grow without bound at larger labels. This is compatible with the fixed-label construction and does not supply the small weighted bound on terminal arcs. The polynomial level tail in [the illustrative tidal conversion model](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/radial-string-stationary.md#bounded-stationary-embedding) does not even give the first-column exponential estimates by itself.
