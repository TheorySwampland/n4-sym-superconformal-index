# NSNS invariant scalar basis

The first massive NSNS $44$ and $84$ contain nine product-group scalar channels after pairing their left and right chiral factors. The explicit projectors below give an orthonormal reflected basis for the constant-five-form map. They retain the symmetric-tensor Gram metric and the two distinct Hodge channels of the three-form.

The reusable module [ns-invariant-basis.py](ns-invariant-basis.py) returns exact integer projector numerators. Loading it through `runpy.run_path` or `importlib` executes no verification and imports no earlier research calculation.

## Symmetric tensor channel

Let $A$ and $S$ be the orthogonal vector projectors onto the four AdS and five sphere spatial directions. The symmetric-traceless chiral representation branches as

\[
44=(3,3;1)\oplus(1,1;14)\oplus(2,2;5)\oplus(1,1;1).
\tag{1}
\]

Their dimensions are $9,14,20,1$. Tensor indices below range over the nine spatial directions, and the inner product is the full Frobenius pairing $\sum_{ij}\overline{t_{ij}}u_{ij}$. The four projectors are

\[
\begin{aligned}
(P_{A})_{ij;kl}
&=\tfrac12(A_{ik}A_{jl}+A_{il}A_{jk})-\tfrac14A_{ij}A_{kl},\\
(P_{S})_{ij;kl}
&=\tfrac12(S_{ik}S_{jl}+S_{il}S_{jk})-\tfrac15S_{ij}S_{kl},\\
(P_{AS})_{ij;kl}
&=\tfrac12(A_{ik}S_{jl}+A_{il}S_{jk}+S_{ik}A_{jl}+S_{il}A_{jk}),\\
(P_{0})_{ij;kl}
&=\frac{(5A_{ij}-4S_{ij})(5A_{kl}-4S_{kl})}{180}.
\end{aligned}
\tag{2}
\]

The relative-trace tensor is $(5A-4S)/\sqrt{180}$: it is traceless and has unit Frobenius norm. The projectors sum to

\[
\tfrac12(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})
-\tfrac19\delta_{ij}\delta_{kl}.
\]

The right-moving physical reflection is $r_i=-1$ on AdS and $r_i=+1$ on the sphere. Its eigenvalues on the four channels are respectively $+1,+1,-1,+1$. Thus the unit reflected closed scalar in a channel of dimension $d_\alpha$ is

\[
C_{44,\alpha}=\frac{r_\alpha P_\alpha}{\sqrt{d_\alpha}}.
\tag{3}
\]

No orthonormality of the earlier integer spanning basis of symmetric tensors is assumed. Formula (2) uses the full tensor metric directly and is therefore suitable for contracting an amplitude tensor with indices $ij;kl$.

## Three-form channel

Use the lexicographic increasing triples $I=(i<j<k)$ as the orthonormal exterior-coordinate basis. It is the same triple ordering as the constant-flux Clifford script. The decomposition is

\[
\begin{aligned}
84={}&(2,2;1)\oplus(3,1;5)\oplus(1,3;5)\\
&\oplus(2,2;10)\oplus(1,1;10),
\end{aligned}
\tag{4}
\]

with dimensions $4,15,15,40,10$. The first, fourth and fifth projectors are diagonal characteristic functions of triples having respectively three, one and zero AdS indices.

For two AdS indices and one sphere index, keep the sphere index fixed and use the four-dimensional Hodge star. With orientation $1234$,

\[
(\star_A)_{ab,s;cd,t}=\epsilon_{abcd}\delta_{st},
\qquad a<b,\quad c<d.
\tag{5}
\]

The complementary AdS pairs are the only nonzero entries. This star is symmetric and squares to the identity on the thirty-dimensional two-AdS sector. Its two rank-fifteen projectors are

\[
P_{2,+}=\tfrac12(P_2+\star_A),
\qquad
P_{2,-}=\tfrac12(P_2-\star_A).
\tag{6}
\]

The reflection is $(-1)^{n_A}$ on a triple. Its signs on the five channels in (4) are $-1,+1,+1,-1,+1$. Their unit reflected closed coefficients are

\[
C_{84,\alpha}=\frac{r_\alpha P_\alpha}{\sqrt{d_\alpha}}.
\tag{7}
\]

The two fifteen-dimensional channels are inequivalent under connected Spin$(4)$ and cannot be merged when computing a general invariant cubic matrix. In a full antisymmetric three-index representation, the normalized exterior basis has components $\epsilon_{abc}/\sqrt{6}$ on each ordered triple. Equation (7) is in exterior coordinates; converting it to six unrestricted tensor indices requires those basis factors. The existing Clifford cubic written on increasing triples already uses exterior coordinates, so it should not receive an extra factor of six merely from adopting (7).

## Normalization of the known scalar

Each pair of channel projectors is orthogonal, and its Hilbert-Schmidt norm squared is its dimension. Therefore (3) and (7) are unit, mutually orthogonal physical closed states. The complete reflected states obey

\[
|44\rangle=\sum_{\alpha\subset44}\sqrt{d_\alpha/44}\,|\alpha\rangle,
\qquad
|84\rangle=\sum_{\alpha\subset84}\sqrt{d_\alpha/84}\,|\alpha\rangle.
\tag{8}
\]

All coefficients are positive because each channel state already includes the physical reflection. Consequently the bright NSNS state has the particularly simple nine-channel expansion

\[
\boxed{|B\rangle=\sum_{\alpha=1}^{9}\sqrt{d_\alpha/128}\,|\alpha\rangle.}
\tag{9}
\]

The established map $V|R\rangle=8\zeta|B\rangle$ therefore has component $\zeta\sqrt{d_\alpha/2}$ in every one of these normalized channels. This gives a normalization interface for the enlarged invariant block without changing the sphere-coupling or kinetic-picture convention.

The representation types in (1) and (4) have no overlap. Hence the mixed $44\otimes84$ and $84\otimes44$ sectors have no product-group singlet. Together with the six RR singlets of [rr-subgroup-decomposition.md](rr-subgroup-decomposition.md), these nine NSNS directions give a fifteen-dimensional invariant scalar space before further dynamical closure is tested.

## Integer module interface

The module uses zero-based spatial indices $0,1,2,3$ for AdS and $4,\ldots,8$ for the sphere. Its public definitions are:

* `projectors_44_scaled()` returns `(projector_dict, 180)`. Each dictionary value is a `numpy.int64` array with shape `(9,9,9,9)` equal to $180P_\alpha$.
* `projectors_84_scaled()` returns `(projector_dict, 2)`. Each value is an `84` by `84` integer array equal to $2P_\alpha$.
* `META_44` and `META_84` list `(name, dimension, reflection_sign)` in the orders of (1) and (4).
* `TRIPLES` supplies the common lexicographic exterior ordering.
* `closed_scalar_channels()` returns the nine records with numerator, denominator, dimension and reflection sign. A unit closed coefficient is `reflection * numerator / (denominator * sqrt(dimension))`.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/ns-invariant-basis.py` for the new exact projector verification. It checks idempotence, orthogonality, completeness, ranks and reflection eigenvalues using integer arithmetic. The command exits with code zero. It does not rerun an earlier flux, boost or background calculation.

This basis supplies the finite representation space and normalization for a new cubic computation. It does not assert that the full fifteen-dimensional block is reached from the existing states or determine its eigenvalues; those are dynamical questions for the actual constant-flux map.
