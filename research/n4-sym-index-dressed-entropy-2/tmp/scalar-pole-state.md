# Scalar-pole checkpoint

This recovery checkpoint is superseded by [scalar-pole-asymptotic.md](../work/scalar-pole-asymptotic.md) and its final companions. The notes below are retained only as recovery history.

Thirteenth batch after `5ef911a`, completed. The signed scalar packet outside the new phase band, the complete small-target rate, and the universal entropy proposition remain unresolved.

## Final artifact

* Parent: `work/scalar-pole-asymptotic.md`.
* Helper `balanced_mode`: `work/scalar-pole-resolvent.md`.
* Helper `stationary_moment`: `work/scalar-pole-completion.md`.

Root, synthesis, and filter_completion received final paths, constants, and scope. Both helpers finished. All three artifacts pass local-link, display/inline math delimiter, duplicate-tag, and control-character checks. One exact rational calculation checked the new fixed margins. No numerical scan, independent review, source cutoff, report edit, or commit was performed.

## Actual scalar packet and marker

The twelfth-batch construction remains unchanged: `I_N=S_sc+O_N`, with the complete scalar determinant-pole packet and the actual mixed-chamber outer current. `A=p+q−pq`, `L=(1−p)(1−q)f`; the derivative-bearing background `PE[Af·W]` is frozen at its physical endpoint. The auxiliary lambda marks only the finite alphabet L. It is not the ordinary-degree marker or the RH odd-source marker.

After exact scalar determinant inversion, the complete reflected source is

`F_out,m=(lambda x)^(-m)+A_m f_m+lambda^m(L_m−x^m)`.

The full gauge integrand is `(-lambda x)^(-N²) PE[F_out·W]`, with the original unmarked E retained outside. This combination is estimated before separate absolute values of the background and determinant factors.

## New nonzero raw amplitude

The companion evaluates the COMPLETE scalar packet on

`x=r_N>0`, `u=t exp(iθ)`, `v=t exp(−iθ)`, `p=t`, `q=r_N t`, `0<t≤1/4`, `r_N=exp(−1/log(N+e))`.

Every original mode obeys `0<f_m<1`. Jensen and the finite-rank Schur bound give

`1≤I_N≤[(r_N;r_N)_∞(t;t)_∞]⁻¹`, hence `log I_N=O(logN)` uniformly over the whole flavor circle.

On the ENTIRE outer circle `|lambda|=2`, the reflected modes have `Re F_out,m≤7/8` and `|F_out,m|≤21(2/3)^m` once `r_N≥999/1000`. Thus

`|O_N|≤2 exp(336) (2r_N)^(-N²)`.

Therefore `S_sc/I_N=1+O((2r_N)^(-N²))`, the whole scalar packet is eventually nonzero, and its exact signed raw pressure is zero through every integer rank. No four-charge lower bound is inferred from this physical family.

## Parent-owned four-phase band

On the single original torus `(r_N,1/4,1/4,1/4)`, define

`P={|arg x|≤1/2000, dist(arg u+arg v,2πZ)≤1/2000}`.

The relative flavor phase and p phase are completely free, so P has fixed positive four-dimensional volume. Use the legal outer radius `rho=sqrt(2)`; it defines the same O_N as radius2 because no pole lies between the circles.

Compare each physical mode to `X0=(1,u,conj(u),p)`, `q0=conj(p)`. At the scalar boundary `f_m0=1` and `A_m0=2s cos(mc)−s²`, `s=4^(−m)`. On the whole lambda circle,

`sup Re F0 = A_m0+|rho^(−m)−rho^m A_m0| <19/20`.

For the negative endpoint of A, the m1 bound is `(17sqrt(2)−9)/16`; for m≥2 it is at most97/128. Positive A gives at most rho^(−m).

For actual strict x, set `eps=(1−r)+|argx|+|arguv|`. The exact identity

`L_m−x^m=−A_m+(x^m−1)(−u^m−v^m+u^m v^m)`

gives the complete perturbation bound

`|F_out,m−F0_m|≤m eps[(rho r)^(−m)+(15/2)t^m+(7/2)(rho t)^m]≤(115/16)eps`.

For eventual `r_N≥.999`, eps≤1/500 on P. Thus every reflected mode has `Re≤1543/1600<39/40`, with full envelope `|F_out,m|≤61(3/4)^m`. Finite-rank positive Schur comparison bounds the ENTIRE gauge integral uniformly, giving

`sup_P |O_N|≤C (sqrt(2) r_N)^(-N²)`.

This is a pointwise whole-current bound, so an external phase partition on P is now legitimate; the old coefficient-support argument alone did not justify that partition.

The original complete Haar unit-arc mechanism gives raw cap1/750 on P: `|h_m|≤8t^m`, `[Re(f_m−1)]_+≤|1−x^m||h_m|`, and the complete sum is at most `(8/3)(delta_N+|argx|)`. Thus the whole scalar packet also has raw cap1/750.

Its actual assigned original phase coefficient has Gaussian ceiling

`1/750+H(alpha_star)log4+3log²4/(4kappa)`.

Using the inherited allowance `Sstar−Hlog4>27/1000`, this lies below `Sstar−1/40` for every kappa≥4096. The exact rational excess in the margin is923/3072000. Every original charge tail is included. Both original local and Gaussian equality tests transfer to the scalar packet outside P above this error ceiling; the outside rate remains unknown.

## An actual unstable point in the band

At the scalar boundary set `x=exp(iθ)`, `u=v=−exp(−iθ)/4`, `p=1/4`, `q=exp(−iθ)/4`. Direct algebra gives

`Re(f1−1)=5(1−cosθ)(8cosθ−1)/(3(17−8cosθ))>0` when1/8<cosθ<1.

For any fixed0<θ<1/4000 this lies strictly inside P; inward `x=r_N exp(iθ)` preserves the sign for all sufficiently large ranks. Hence the controlled scalar-packet band includes an open unstable first-mode region. No higher mode is deleted.

## Weighted interface

All phase-band estimates permit any physical-independent gauge multiplier chi with `|chi|≤1` that is invariant under common gauge rotation. This preserves the SU-to-U normalization. In particular, it applies to the entire unmasked neutral insertion band. Its exact scalar-pole transport and global outer support survive because chi adds no physical charge. On P, the new pointwise outer bound justifies the assigned phase decomposition directly.

This is an ALTERNATIVE whole-coefficient carrier. The optimized-radius unstable mask in neutral-band-pressure.md and filter_completion's near-unit Ω live on other tori. They are not intersected with P or subtracted as disjoint errors. Moving the whole unmasked coefficient array is legal; combining the separate phase patches requires an additional complete transport/overlap current. This distinction was explicitly shared with filter_completion.

## Supporting coefficient route

The second helper completed the exact transverse-first scalar convolution. For charge `(A,B,C,D)`, `H=B+C+D`, `ell=min(B,C)`, `d=|B−C|`, the regular scalar polynomial has sharp degree `M=H+ell`. Its leading coefficient is

`(-1)^d chi_{Λ^d adj} chi_{Sym^(ell+D) adj} chi_{Sym^ell adj}`.

After multiplying by scalar SU factor1−x, the entire scalar packet for H<N² is the finite signed gauge convolution `Σ_{j≤M+1}Q_j(U) h_{A−j}[U⊗U⁻¹]`. At the target every scalar index is at least `(581/1125+o(1))N²`. The top layer on B=C is a nonzero negative invariant multiplicity, but neither its asymptotic nor its complete lower-degree complement is controlled. No pressure theorem or original lower bound is assigned to it. The parent records this as a supporting exact interface only.

## Work boundary

Only this research unit and temporary storage may be modified. Do not read AGENTS2.md, edit AGENTS.md or reports, commit, repeat unchanged checks, or run scans. Helpers are completed; further delegation waits for the next explicit root task. Current context window: `01a1844b-ac3c-7612-be13-53531dcf69b8`. Private history was unavailable, so the latest root message's opaque identifier could not be recovered. Its task was the thirteenth-batch instruction to evaluate the entire scalar-pole packet, allowing up to two children with no child delegation.

A brief literature search on complex one-mode GWW saddles did not provide a full-source theorem and was not used in the results. No one-mode saddle value or uncompleted residue is imported as index evidence.
