# Quantum complex ninth-batch checkpoint

This intermediate checkpoint is superseded by the ninth [divisor-localized-entropy.md](../work/divisor-localized-entropy.md) and tenth [divisor-segment-asymptotic.md](../work/divisor-segment-asymptotic.md) records. Its provisional choices and status statements below are retained only as recovery history; use those final theorems for current claims.

Parent assignment: work/divisor-localized-entropy.md, evaluated local-window or Gaussian estimate at uncontrolled density, or rigorous local transfer of actual complete divisor channels. Base commit 40b26b1, root owns reports and commits. Only two existing children; no delegation below them, no AGENTS2. ENTRY reread after private history service failed. Markdown style skill read: use * bullets, no hard-wrap prose.

## Existing input

Eighth work/scalar-divisor-signed-entropy.md: actual full derivative-complete cohomology H_N and collision/normal ideal M_N have delta contraction on a1>a3. delta shifts -e2, h shifts +e2, {delta,h}=nu=n1+n3>0. K=ker delta; F=sch M_>=(1-x2)sch K. For any closed scalar g,E with wt(E)=x2 wt(g), complete derived quotients G=(1-wt(g))K and A=(1-wt(E))K obey F=A-x2G. All annihilator/Tor terms retained. Eighth E=Tr X^2Y, g=Tr X^2 gives mu=(2,1,0,0). Global norm comparisons do NOT yield local equality.

## Children

* torsion_sector owns new work/divisor-charge-transport.md. Derived complete signed anisotropic norm tube: x1=x3=e^-eta, p=1/16, x2=R=eta^2/(8192 e^14), 0<eta<=1; rank-uniform coefficient norm; log R^-1<24+2log(1/eta). Exact finite transport (1-x2) sum_{r=0}^{L-1} X^{r mu} A=(1-X^{L mu})F; terminal tail is one shifted original F, not sum of absolute channel entries.
* At small alpha=(1,b,b,0), b=544/3375, S=8pi sqrt2/75, use E=Tr X^2Y, L=floor(499N^2/3375). Shifted target alpha'=(2377/3375,1/75,544/3375,0). Tube eta=1/75 gives local terminal cap<34/75. At kappa>=32768 complete Gaussian cap<7/15; outside a1>a3 is negative-rate. Child writing this.
* New benchmark repair: use genuine scalars g_y=Tr(XY), E_y=Tr(XY^2), weights(1,1),(1,2), inverse mu=(1,2). At alpha=(5,3,3,0), L=floor(17N^2/12), shifted target=(43/12,1/6,3,0) still halfspace. Tube eta=1/20 gives local terminal cap1279/240<pi sqrt15/2. Gaussian squared chemical vector<910, so kappa>=512 terminal cap<5.774. All endpoints included.
* General theorem requested from torsion_sector: alpha=(a,b,c,0), a>c,b>0; choose integer k>=2 with k(a-c)>b. Actual scalars g_k=Tr(XY^{k-1}), E_k=Tr(XY^k) weights(1,k-1),(1,k), inverse mu=(1,k). L≈(b-delta)N^2/k leaves alpha_delta=(a-(b-delta)/k,delta,c,0), still halfspace; terminal cap O_alpha(delta log1/delta)->0 from signed tube. Finite signed segment transfer, not pointwise A entropy.
* finite_collision owns new work/divisor-local-window-transfer.md. Checks actual small-charge collision/normal ideal with M_coll=max(1,floor(N/1024)), Levi dim<=N^2/1024, normal R=floor(N^2/1024). At beta=1/10,z=1/4096,A=(8/9)zeta3<10/9, j(alpha)=2(1+2b), quotient cap <=4463/16875+5000/36864+9/1024<5/12. Full Gaussian adds21/(400kappa), remains<5/12 for kappa>=16. Exact fact follows from macroscopic-collision-geometry.md (14),(29),(35). Same bound uniformly along inverse segment since j decreases. Child also develops local pair transfer with F=A-x2G.

## Planned synthesis

At small alpha use the new N/1024 collision/normal ideal and its actual E=Tr X^2Y channel. Define B_N=(1-x2) sum_{r=0}^{L-1} X^{rmu} A^J_N=(1-X^{Lmu})F^J_N. Original c minus B consists of ordinary quotient at alpha plus shifted original c minus shifted quotient. Thus local error cap34/75 and full Gaussian cap7/15 for kappa>=32768. Both original equality tests at alpha are equivalent to those for B; target S>7/15. This is an actual signed segment of one completed divisor channel at previously uncontrolled density, not evaluation of its rate.

At benchmark use old fixed kernel M_coll=N/14, Levi dim<=N^2/24, normalR=N^2/10 with established quotient local cap27319/4500<6.071 and Gaussian cap27319/4500+21/(121kappa). Use E_y channel transport above. At kappa>=512 full error<6.072<gravity. Local error controlled by old quotient cap. New direction bypasses old E inverse halfspace endpoint(3,2,3,0), which remains uncontrolled.

General arbitrary-precision local transfer possible by selecting small positive collision/normal cutoffs: choose beta small then color/normal fractions small to make quotient cap arbitrary epsilon, choose delta small for terminal signed facet cap. Every such finite transport keeps all physical modes and endpoints. Do not claim it computes entropy.

## Other coordination

Root informed of small-charge kernel and general physical divisor family. collision_geometry asked about polynomial Gauss homotopies: replied eighth scalar-divisor-spectral-bound proves only one h2 with h lambda=Y(0)-Y(z), hX=Psi12,hZ=-Psi23,hPsi13=F, {Q,h}=-L_Y0 and {delta,h}=nu. No Phi^r companion theorem available here; matrix insertion requires cross-term and bracket checks.

## Completed synthesis

Created work/divisor-localized-entropy.md with final strongest constants. Small alpha uses full fine-nu>0 actual N/1024 collision/normal ideal and original E=Tr X^2Y. Choose delta=eta=1/128 and L=floor(66257N^2/432000), terminal=(1-2b+1/64,1/128,b,0). Terminal full-index local cap17/64 and Gaussian cap3275/8192 at kappa2048; actual quotient capC=7065737/17280000 dominates locally. Total local/fullGaussian error<5/12 for kappa>=2048, gravity gap>1/20.

Benchmark now retains original E globally on nu>0 (no need new E_y): L=floor(49N^2/20), endpoint=(1/10,11/20,3,0). Terminal signed localcap1271/400, Gaussian<21/4 at kappa128. Fine-zero planes at differences0 and49/10 are controlled by ordinary cochain dimension and are Gaussian-negative. Old actual quotient gives total localcap27319/4500<6.071 and Gaussiancap<6.072 for kappa>=256, targetgap>11/1000. Cross-plane corrections cancel only after complete signed telescope; never replace individual middle A terms by full I multiplier.

All three work/divisor-{localized-entropy,charge-transport,local-window-transfer}.md files exist and are untracked, root owns commit. Both children finished; no report changes. Main proof includes direct E/G segment-rate equivalence on S128 with clip5/12 and actual-to-analytic multiplier comparison. Original signed amplitudes at both tests remain unevaluated. Original local equality tests are equivalent to those of the finite completed E segments above. No new equality region or counterexample.

## Tenth batch completed after f1f8579

Root assigned actual retained E-segment amplitudes, not endpoint optimization. ENTRY and ninth continuation read fully. Children reused, no new agent. Main work/divisor-segment-asymptotic.md now exists; companions work/divisor-finite-cancellation.md and work/divisor-derived-component.md exist. All are untracked; no reports or commits changed.

Strong evaluated benchmark current: D=11N², P_D entire forbidden ordinary-Schur minimal-grade packet; every λ with ell>N and every cycle retained. Bounds 1/2 multinomial≤P_D≤p(D) multinomial give S_id=11log11−5log5−6log3>2995/256>35/3. Actual finite E current B=(1−z^L)F, z=x1²x2,L=floor49N²/20, decomposes P_E=−(1−z^L)P_D plus entire C_E=(1−z^L)[I∞−(T_N−P_D)−d_N]. Every mode, source degree, actual quotient/fine-zero term, and translate stays in C_E. These are Euler-current packets, NOT Q-stable cohomology components.

Full Gaussian packet rate Ψκ=max on simplex sumγ=11 of multinomial entropy−κ||γ−(5,3,3)||²; maximizer(11−2u,u,u), log((11−2u)/u)=6κ(u−3),3<u<11/3. ShiftedP_D rate≤11log3−3κ(49/20)²<0 forκ≥256, so full P_E rateΨκ. Fullsource Haar radius t1/4 gives raw cap5/8 and original Gaussian Uκ=5/8+6log4+3log²4/(4κ)<91/10 forκ≥256; actual B samecap by ninth error6.072. Hence entire C_E has same exactΨκ and relative cancellation gap>5/2. Saved LOCAL benchmarkcap8.133312 gives sharper local/point coefficient cancellation gap>7/2; no fixed-κ use of that inherited local cap. Both local P_E,C_E rates exactlyS_id. Residual B still unevaluated atgravity.

Independent actual-module cancellation: V=H(D_E K), bothH0/H1; g=P2,W=P4−g²/N,D=gW−P3²,T=gTrΨ12X²−P3TrΨ12X,Bscalar=g²TrXY. Full quadratic oddδ2 givesδ2T=D and commutesQ,δ, preservesnormalideals. Tangent locallynilpotent∇top Y=W X−P3(X²)^0, ∇topΨ23=WΨ13−P3{X,Ψ13}^0 preservesE and ∇topB=g²D. On Vbar=V/Tor_gD V, B,D regular, Lint=kerδ2, Z=B Lint⊕T Lint has identically zero signed array and same local ordinarydimension rates asVbar. Exactresidualchar V=Tor_gD V+R withE R=0 andBD R=0. Spectral (N−2,1,1) blockseed and fixed quasiinverse checkedagainst every normalideal prove Z nonzero forlargeN, but no quadraticchargewitness: denominatorclearing cancostN³ orworse. Main keeps this limitation explicit. Finite E-segment mayreplaceV bythese tworesiduals withnoerror.

Root and synthesis informed of completed benchmarkcomponent; phase_cover confirmed no duplication(they study small residual). collision_geometry has no controlledO(N²) denominator lift and was informed of moduleconstruction. Newnote includes no claims sourcedfrom exploratory websearch. No independentreview or numericalscan performed.
