# Intermediate quarter-root checkpoint

This checkpoint is superseded by the [final seventh-batch amplitude note](../work/quarter-root-signed-amplitude.md). Its provisional priorities and pending claims below record the earlier recovery state, not the final result.

This is an internal working checkpoint for the seventh batch. Current window: 01a182b7-6171-7b30-b732-bd8cbd709bf5. The notes/history backend is unavailable, so parent task item IDs could not be recovered.

## Task

Root assigned an actual signed quarter-root neighborhood amplitude/pressure, all transverse phases at t=2/9 or1/4, original contour, full physical Gaussian source and SU factor, rare fields retained. Read ENTRY and current six-batch report fully already. No AGENTS2/report/commit/review. Write work/quarter-root-signed-amplitude.md and helpers. May use two depth3 children; existing cross_contraction and heat_boundary were reused.

Root now explicitly authorizes ANY slow inward radius r_N=e^-δ_N with δ_N→0 as a FRESH direct coefficient Cauchy certificate (not pressure equivalence). Prioritize Nδ_N→∞, e.g. δ=1/logN orN^-1/2. Scalar charge cost perN² is α1δ_N→0. Root also wants angular error independentδ if possible for Dirichlet cover.

## Current strongest new canonical input

cross_contraction saved tmp/quarter-root-canonical.md and is extending it NOW. Latest message: with x=i e^-(δ-iη), use s=x^(-N+1/2)z, |z|=1. Exact vacuum ratio:

V_x(s)/(s^N a_N^0)=Θ(z;x)/[(x^(N+1);x)_∞(-z^-1 x^(N+1/2);x)_∞].

Here a_N^0=x^(N(N−1)/2)/(x;x)_N. If e^-Nδ/δ→0, the correction is1+o uniformly. Period4 clock weights i^(c²/2) have Fourier coefficients (κ/2,1/2,−κ/2,1/2), κ=e^(iπ/4). Poisson gives normalizedL1theta≤2(|δ−iη|/δ)^1/2.

IMPORTANT own refinement just sent to child: that PoissonL1 bound holds for ALL η, not only η=Oδ. Thus FIXED q4 arc costOδ^-1/2 is subquadratic. In fact choose principal logx=−δ+iθ_x, |θ_x|≤π directly, no clock split: thetaL1≤(|δ−iθ_x|/δ)^1/2, giving fullscalarcircle boundOδ^-1/2. Half-step radius avoids radialvacuumzeros (distance~δ/2). Child checking and saving this generalization. This is likely main new result; it is canonical extraction only, NOT source-boundary pressure.

Other canonical child result: original N≡0mod4, x=i e^-z_N/N², τ∈[1,C√N], |Imz|≤Aτ, s_N^4=−4z_N/N, logvac=N/4 e^(4iφ)−z_N/4 e^(8iφ)+O(r_s+|z|/N+|z|²/N), L1canonical costO1. Asymmetric h-source A=Σ√(h_m/m)ξS^m,B=Σ√(h_m/m)barξ(S*)^m; boundaryC=e^-B e^-A e^B e^A. Y=3Σ√H_m|ξ|, ||C−1||1≤Y²e^(2Y). CentralY≤(1/6)log1/r_s givesmean1+O(r_s), farY>2N/b error B_N M_b e^-2N²/b. MiddleΘNopen. logB_N≤(1+π²/6)/δ (slowδ makes scalarvariation subquad).

## Gaussian budget and failure

Both child artifacts ready:

* tmp/quarter-root-canonical.md: allphase physical κ_m=(|h_m|+Reh_m)/2=(Re√h_m)²<31/32, Σκ finite. K_m=1−h_m has |K|∈[9/25,25/9], cosarg≥17/32 at t≤1/4. Convexity gives exact endpoint maxima (8√7471+647)/1600 and(8√7471−137)/576<31/32.
* tmp/quarter-root-gaussian.md (heat_boundary DONE): directional Q=Σκ_m|ξ|² has Eexp((63/62)Q)≤64e^(448/439); E[e^Q1_{Q>RN²}]≤64e^(448/439)e^(-RN²/62). General rootedtilt norm budget: k_m=1−Re(b_mh_m)>0,Y=Σa_m|ξ|,S=Σa_m²/k_m,μ=(√π/2)Σa_m/√k_m. Etilt e^(cY²)≤(1−cS)^−1/2 exp[cμ²/(1−cS)] when cS<1.

Current analytic Wiener/singular-value envelope FAILS even aftercorrect1/4root: at actualSchurcenterx=i,u=v=p=2/9,q=it, h1=(22−14i)/85,g1=(8−36i)/85,|g1|=4/√85. Its optimallyrooted Gaussianquadratic coefficient≥32e/√85>9, while exactrootedanomalyReh1=22/85 isintegrable. This is failureofupperestimator, NOTindexpressure.

## Other teams' exact files

Read work/root-cycle-boundary.md fully. K=D_xT(e^V), V_j(z)=V(x^-j z), A_d=expΣV_j. K^d=D_x^d[T(A_d)+B_d], B_d exactfiniteHankelsum. Relativeboundarydet=exp[-Σm mV_mV_-m Φ_d(x^-m)], Φ=Σl1d−1(d−l)q^l. Correctanalytic1/d-rootphysicalGaussfactor expΣ b_dm(x)h_m|ξ|² with b=1−S_d(x^-m)/d. Atroot b=1nonres,0res. Rootedfactor isGaussianintegrable; averagingunrooteddeterminant iswrong andcanalreadydivergeSchur. Actualcanonicalresolvent/complement isnotgivenbythisdeterminant.

work/root-cycle-bulk.md finalized: exactorbitalcovariance g_m^(d)=(1−x^(dm))h_m S_d(x^-m), no singularresonantdivision. Resonantm=dk coarseY=x^(d²), hhat=h_dkS_d(x^-dk)/d. Bulk fullGaussianpressure→0 for ε=δ+|η|→0 independently of Nδ. q4,t2/9 originalcircleexplicit bound 2/N²+(1728/1225)δ+(23328/49)δ² for δ≤(2/13)log(9/8). Entire fields/modes retained; Hardyboundary separate.

Phase_cover latest global SOURCE cover: δ=1/logN,Q=δ^-1/3,κ=δ^1/3,L~log1/δ; lowmode root elseDirichletd≤Q gives d(δ+|η|)=Oκ. Wholecircle bulkB²→0; rootedboundaryfactor GaussianLpuniform; actualcanonicalcomparisonmissing.

Constructive_index fermionchild proves CENTRAL Gaussian fields W≤Nγ,γ<1, stablefactor atslowδ=1/logN withκcanonical~r^-N. RareWΘNopen. connectedchild work/gaussian-connected-resummation.md gives actualallphaseannulus: W=Σ√(|h_m|/m)|Z_m|; W>10N errorrate≤−15/2; W<εN error≤3ε. No physicalannulus estimate.

Root assigned giant_resummation(nochildren) rare singularvalue and trace(nochildren) signedtrace/jointLD auxiliaries; sent allinputs/budgets. They have no newfullbound yet. Constructiveconnected proved simple bosonic thermalSchattennorm failsdirectionalbudget: optimized coefficient[|g|+Re(barxg)]/(1−r²) divergesgenerically; methodobstructiononly.

## Next

Get crosschild final generaltheta theorem. Read canonical/Gaussian helpers. Write parent work/quarter-root-signed-amplitude.md with new fullcircle/fixedarc canonicalL1 control forslowδ, freshCauchytransfer, q4 exactblock and fullmodeGaussianbudget. State clearly NO full signed rootarc amplitude/cap yet because actual boundary/canonical complement lacks directional bound; no centralfield inference. Include physicalnorm-envelope failure as diagnostic, notpressure. Sendroot and synthesis final saved scope. Synthesis is waiting final file-backed package. No numericalwork undertaken.
