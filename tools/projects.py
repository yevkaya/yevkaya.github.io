"""Project dialog templates (copy + figure plates Fig. 7-11 from plates.py); spliced into index.html."""
import html, os, re
import plates

# ---------- copy for each project ----------
projects = {
    "msc": dict(meta=("M.Sc. thesis · LMU Munich", "2025—present"),
        title="QGP-Scope: Non-Abelian Gauge Dynamics in a (2+1)D SU(2) Honeycomb Quantum Link Model",
        abstract="The thesis investigates how the colour flux sourced by two static colour-charge impurities behaves, both in the "
                 "static ground-state regime and under real-time evolution. It uses a finite two-rishon SU(2) quantum link model "
                 "with dynamical fermions on open honeycomb patches, with its representations, conserved sectors and numerical "
                 "accuracy specified explicitly. The quark–gluon plasma motivates the questions; the thesis adds a gauge-aware "
                 "thermal framework and works out how the model could be realised with cold atoms, from an exact fermionic "
                 "encoding to the atomic controls it requires.",
        # key figures, all from the thesis: value (with unit markup), label, one-line context
        highlights=[('1.03 ± 0.01<span class="highlight-unit">J/a</span>', "Finite-distance force",
                     "Heavy-mass cost per link on C₂, 68–69% electric, within about 4% of a parameter-free strong-coupling estimate."),
                    ('−96%<span class="highlight-unit">P<sub>conn</sub></span>', "Connected flux after the quench",
                     "Mass quench m: 4 → 0.5: P<sub>conn</sub> falls from 0.932 to 0.034 by t = 1.75 ħ/J, and 74% of the weight moves to flux-free endpoint matter."),
                    ('23,955,559<span class="highlight-unit">states</span>', "Largest exact sector",
                     "Complete C₄ sectors of 4.5 to 24 million states, diagonalised without truncation by two independent eigensolvers."),
                    ('5 / 5', "Cold-atom control rank",
                     "A detuned molecular mediator generates all five target coefficients at second order, under stated control assumptions; ordinary tunnelling reaches three.")],
        facts=[("Research question", "How does a pair of static SU(2) colour charges organise electric flux on a loop-bearing honeycomb "
                                     "lattice, and how does dynamical matter screen it, in the ground state and in real time?"),
               ("Model", "Two-colour fermionic matter on the vertices, six-state links that always hold two rishons, and classical "
                         "sources q³ = ±1. The non-Abelian Gauss law and conserved vertex labels Dᵥ define the source and vacuum "
                         "sectors; the open patches C₂, C₄ and C₈ contain 2, 4 and 8 hexagons."),
               ("Methods", "Exact diagonalisation of complete gauge-invariant sectors; Gauss-exact DMRG and full-rank TDVP, which "
                           "reproduce the exact C₂ ground states and the mass protocols up to t = 2–4 ħ/J within 10⁻⁸ in every "
                           "observable; two "
                           "independent exact propagation codes; stochastic Gibbs traces and Davies/KMS generators; "
                           "Schrieffer–Wolff reductions of atomic Hamiltonians. Acceptance tests were predeclared, and "
                           "independent implementations re-derive the data.")],
        findings=[("Static response · C₂ and C₄",
                   "At heavy mass the source cost grows almost linearly with separation, at 1.03 ± 0.01 J/a per link, and 90–97% "
                   "of the source weight is connected: a confinement-like string. At light mass the force softens by 47–53%, "
                   "connected flux collapses and flux-free endpoint matter takes over: a screening-like response. Exact C₄ sectors "
                   "reproduce both signatures for two source placements; scans of the electric and plaquette couplings "
                   "(g² = 0.5–8, κ ≤ 4) test the energy competition behind them."),
                  ("Real-time response · C₂",
                   "A mass quench m: 4 → 0.5 produces a string-breaking-like rearrangement within t ≈ 1.75 ħ/J at conserved "
                   "energy; the reverse ramp rebuilds flux, but the formed configuration fails the persistence test in the hold. "
                   "Electric and plaquette driving is path-dependent, and a Landau–Zener estimate reproduces one electric-ramp "
                   "path within 0.005. Of 29 predictions fixed before the data, 18 were supported in the original evaluation "
                   "and 26 after a numerical re-run."),
                  ("Thermal framework · QGP motivation",
                   "QCD and the quark–gluon plasma motivate the questions; equilibrium and reservoir dynamics are kept as "
                   "separate layers. Complete-sector Gibbs references are computed at β = 0.5, 2 and 8, and a constructive "
                   "witness shows that the exact Kubo–Martin–Schwinger generator with positive rates has a unique stationary "
                   "Gibbs state in both C₂ sectors: conditional accessibility, not a measured mixing time."),
                  ("Cold-atom route",
                   "An exact local fermionic encoding (19 operator matrices, 82 relations at zero residual) fixes which atomic "
                   "controls the model needs. Ordinary tunnelling reaches 3 of the 5 target coefficients and incident-rishon "
                   "tunnelling 4; a detuned molecular mediator generates all five, checked on star and hexagon patches with "
                   "leakage of at most 0.053 for the tested probe states. ¹⁷³Yb is assessed as the most promising species.")],
        colophon=[("Scope", "Finite-sector results: no asymptotic string tension, continuum limit or thermodynamic phase is "
                            "claimed, and C₂–C₄–C₈ is a patch ladder at fixed length, not finite-size scaling."),
                  ("Software", "Julia with ITensors.jl and ITensorMPS.jl; Python with NumPy and SciPy; figures in Matplotlib "
                               "and TikZ."),
                  ("Supervision", "Prof. Dr. Fabian Grusdt; co-supervision M.Sc. Gaia De Paciani, LMU Munich.")],
        tags=["SU(2) lattice gauge theory", "Quantum link models", "Exact diagonalisation", "Gauss-exact DMRG / TDVP",
              "Cold-atom quantum simulation"],
        actions='<p class="dialog-note">Full text available on request.</p>',
        schem=plates.fig7()),
    "local": dict(meta=("Personal project · Local AI", "2026—present"),
        title="A Fully Local Language-Model Assistant for Research",
        abstract="The assistant is self-hosted and assembled from open components on an Arch Linux laptop. "
                 "It is the first stage of a local research and coding agent for theoretical physics, designed to stay free, "
                 "vendor-independent and portable to a larger workstation.",
        facts=[("Objective", "A research assistant that runs entirely on my own hardware: no data leaves the machine, and no cloud service, API key or subscription is needed."),
               ("System", "Ministral 3 3B Instruct, quantised to 4 bits (GGUF, Q4_K_M), runs through llama.cpp inside the Jan desktop app on an Intel i5-1340P with about 8 GB of RAM and no dedicated GPU; a custom system prompt defines the assistant."),
               ("Knowledge base", "An Obsidian vault of plain Markdown notes on the thesis and on papers I have read, curated so that answers can be grounded in these sources through retrieval."),
               ("Next steps", "Extending the retrieval prototype to the whole vault, persistent memory, terminal, Git and SSH tools for launching DMRG and Julia jobs on the LMU workstation, and LoRA fine-tuning at a later stage.")],
        tags=["Local LLM deployment", "llama.cpp · GGUF", "Model quantisation", "Retrieval-augmented generation", "Linux"],
        actions='<p class="dialog-note">Ongoing personal project.</p>',
        schem=plates.fig8()),
    "heat": dict(meta=("Peer-reviewed article · First author", "2023"),
        title="Quantum Heat Engine with Level Degeneracy for Oscillator-Shaped Potential Well",
        # Every sentence below is written for this page; nothing is quoted from the article.  Numbers that the article shows
        # only as curves are evaluated from its published formulas by tools/plates.py (he_cycle) with the article's parameters.
        markup=True,
        abstract="A single particle with position-dependent mass, held in an exactly solvable oscillator-shaped quantum well, is the working medium of a Szilard-like heat engine. A thin barrier inserted at the hot bath and withdrawn at the cold one makes the levels two-fold degenerate, and a Stirling-like cycle turns that degeneracy into work. The article derives work and efficiency in closed form for a well with one wall and evaluates them numerically for a well with two, following both up to the limiting work k<sub>B</sub>(T<sub>h</sub>~−~T<sub>c</sub>)~ln~2 and the Carnot efficiency.",
        highlights=[('k<sub>B</sub>~ln~2', "Entropy per isothermal stroke",
                     "For ħω~≫~k<sub>B</sub>T, inserting the barrier draws k<sub>B</sub>~ln~2 of entropy from the hot bath and withdrawing it returns the same amount to the cold one; the work tends to k<sub>B</sub>(T<sub>h</sub>~−~T<sub>c</sub>)~ln~2."),
                    ('96.6%<span class="highlight-unit">of Carnot</span>', "Share of Carnot efficiency",
                     "One-wall well between baths at 2~K and 1~K with ω~=~10<sup>12</sup>~s<sup>−1</sup>: η~=~0.483 against a Carnot value of 0.5, together with 94% of the limiting work."),
                    ('0.61<span class="highlight-unit">at 3.5~K</span>', "Efficiency maximum",
                     "With T<sub>c</sub>~=~1~K and ω~=~10<sup>12</sup>~s<sup>−1</sup> the one-wall efficiency is not monotonic in the hot temperature: it peaks at T<sub>h</sub>~≈~3.5~K, where Carnot allows 0.71, and declines beyond."),
                    ('0.31<span class="highlight-unit">k<sub>B</sub>T<sub>c</sub></span>', "Work without the oscillator",
                     "Two walls at a~=~10~nm and b~=~30~nm, baths at 2~K and 1~K: the work stays finite as ω~→~0, because the walls alone space the levels. With one wall it vanishes.")],
        facts=[("Research question", "Can the level degeneracy created by a barrier drive a heat engine when the working medium is a particle with position-dependent mass in an oscillator-shaped well, and how do the oscillator frequency, the wall positions and the bath temperatures set its work and efficiency?"),
               ("Model", "One particle whose mass M(x), of scale m, depends on position, in the potential V(x)~=~½~M(x)~ω²x², closed by one hard wall at x~=~a or by two at a and b; M(x) grows without bound at each wall. Both spectra are known exactly (Jafarov and Nagiyev): with one wall an oscillator ladder shifted by 2mω²a², with two walls a ladder with an additional term in n(n~+~1) that does not depend on~ω."),
               ("Cycle", "Four quasi-static strokes: the barrier is inserted at T<sub>h</sub>, the divided well is cooled to T<sub>c</sub> at fixed spectrum, the barrier is withdrawn at T<sub>c</sub>, and the open well is reheated. Insertion lifts each even level onto the odd level above it, so every level of the divided well is two-fold degenerate."),
               ("Methods", "Canonical partition functions of the open and the divided well; heat of each stroke from [[U = −∂ ln Z/∂β]]; work and efficiency in closed form for one wall and, for two walls, whose spectrum is quadratic in n, from numerically evaluated partition sums.")],
        findings=[("One wall · closed form",
                   "Work and efficiency depend on the confinement only through [[ħω/k<sub>B</sub>T]]: the wall position a shifts every level by the same amount and drops out of the cycle. Both vanish as ω~→~0 and rise towards their limits as ω grows; at ω~=~10<sup>12</sup>~s<sup>−1</sup> between baths at 2~K and 1~K the engine delivers 0.65~k<sub>B</sub>T<sub>c</sub> at η~=~0.483."),
                  ("Reversible limit",
                   "For ħω~≫~k<sub>B</sub>T the isothermal strokes exchange exactly ±k<sub>B</sub>~ln~2 of entropy and the isochoric strokes none. The total entropy change vanishes and the cycle becomes reversible: W~→~k<sub>B</sub>(T<sub>h</sub>~−~T<sub>c</sub>)~ln~2 and [[η → 1 − T<sub>c</sub>/T<sub>h</sub>]]."),
                  ("Two walls · numerical",
                   "A second wall adds a level spacing that survives without the oscillator, so the engine keeps working as ω~→~0. With b~=~30~nm and baths at 2~K and 1~K this residual work falls from 0.69 to 0.31~k<sub>B</sub>T<sub>c</sub> as the inner wall moves from a~=~1 to 10~nm, and a larger ω restores the limiting values. At fixed a, widening the well moves work and efficiency away from them."),
                  ("Temperature and materials",
                   "Low bath temperatures recover Carnot behaviour. As T<sub>h</sub> is raised, the work falls short of k<sub>B</sub>(T<sub>h</sub>~−~T<sub>c</sub>)~ln~2 and the efficiency passes through a maximum: 0.61 near 3.5~K with one wall and 0.83 near 7.4~K with two (a~=~10~nm, b~=~30~nm), for T<sub>c</sub>~=~1~K and ω~=~10<sup>12</sup>~s<sup>−1</sup>. Position-dependent effective masses occur in semiconductors, superlattices and heterostructures, which the article names as candidate platforms.")],
        colophon=[("Scope", "Quasi-static equilibrium analysis of a single particle; finite-time operation, power and dissipation lie outside the model. The two-fold degeneracy of the divided well is assigned by analogy with the harmonic oscillator, whose ladder is the leading term of both spectra."),
                  ("Publication", "Y. Evkaya, Ö. Ökcü and E. Aydiner, Int. J. Theor. Phys. 62, 237~(2023). Received 11 September, accepted 16 October, published 7 November 2023."),
                  ("Authorship", "First author; the three authors contributed equally. Written during the B.Sc. in the TEBİP High Performers Program, İstanbul University.")],
        tags=["Quantum thermodynamics", "Szilard engine", "Level degeneracy", "Position-dependent mass", "Exactly solvable models"],
        actions='<a class="button button-dialog" href="https://doi.org/10.1007/s10773-023-05498-3" target="_blank" rel="noopener">Journal article <span aria-hidden="true">↗</span></a>',
        schem=plates.fig9()),
    "bsc": dict(meta=("B.Sc. thesis · İstanbul University", "2023—2024"),
        title="Quantum Entanglement in the Non-Hermitian Frustrated Triangular Lattice",
        # Every sentence below is written for this page; nothing is quoted from the thesis.  All numbers are for the Hermitian
        # limit (delta = 0) and are evaluated by tools/plates.py (bs_entropy, bs_stationary, bs_band) with the thesis's coupling sets.
        markup=True,
        abstract="A spin-½ chain on a strip of triangles, with antiferromagnetic XY bonds along the zig-zag and ferromagnetic bonds along the legs, is made non-Hermitian by an imaginary coupling of strength~δ. The thesis shows that the chain remains exactly solvable: a Jordan–Wigner mapping, a Fourier transform and a Bogoliubov transformation with unequal pairing amplitudes reduce it to free quasi-particles with a closed-form dispersion. From this spectrum it evaluates a thermal entropy per site and the von Neumann entropy of a stationary state for XX and XY couplings, and relates both to the classical limit ln~2.",
        highlights=[('2~×~2', "Exact reduction",
                     "Jordan–Wigner fermions and a Fourier transform split the chain into independent blocks, one for each pair of modes k and −k; a Bogoliubov transformation diagonalises every block."),
                    ('γ²~−~δ²', "Where non-Hermiticity enters",
                     "The imaginary coupling makes pair creation and pair annihilation unequal, with amplitudes proportional to γ~+~δ and γ~−~δ. The dispersion contains them only as a product."),
                    ('ln~2', "High-temperature limit",
                     "The thermal entropy per site saturates at ln~2, the entropy of one free spin-½, for every coupling set. For decoupled spins without the imaginary coupling it equals ln~2 at all temperatures."),
                    ('0.44<span class="highlight-unit">at δ~=~0</span>', "XX chain, stationary state",
                     "Von Neumann entropy per site for the isotropic set (1,~1;~−1,~−1): 64% of ln~2. The two anisotropic sets of the thesis give 0.33 and 0.07.")],
        facts=[("Research question", "Does a spin chain on a strip of triangles stay exactly solvable when an imaginary coupling makes it non-Hermitian, and how do couplings and temperature set the entropies used to quantify its entanglement?"),
               ("Model", "Spin-½ sites on a strip of triangles, equivalent to a chain with nearest-neighbour XY couplings J<sub>1</sub>~&gt;~0 (zig-zag) and next-nearest-neighbour couplings J<sub>2</sub>~&lt;~0 (legs). Their product around every triangle is negative, the sign condition the thesis adopts for frustration. The leg bonds are three-spin terms, [[σ<sup>x</sup>σ<sup>z</sup>σ<sup>x</sup> + σ<sup>y</sup>σ<sup>z</sup>σ<sup>y</sup>]], which keeps the fermionic Hamiltonian quadratic. An anisotropy γ separates XY from XX; the non-Hermitian term, introduced as an imaginary field of strength~δ, is [[iδ(σ<sup>x</sup>σ<sup>y</sup> + σ<sup>y</sup>σ<sup>x</sup>)]] on neighbouring sites."),
               ("Solution", "Jordan–Wigner transformation to spinless fermions, Fourier transform to the pairs (k,~−k), and a Bogoliubov transformation whose coefficients carry the ratio (α<sub>2</sub>/α<sub>1</sub>)<sup>1/2</sup> of the two pairing amplitudes. In closed form: ε<sub>k</sub><sup>2</sup>~= [[(J<sub>1</sub> cos k + J<sub>2</sub> cos 2k)<sup>2</sup>]] + [[α<sub>1</sub>α<sub>2</sub> sin<sup>2</sup> k]]."),
               ("Entropies", "Thermal entropy per site, from the free energy of the quasi-particles, and the von Neumann entropy of a generalised-Gibbs stationary state. Both sum single-mode entropies over the Brillouin zone, with occupations [[1/(exp(ε<sub>k</sub>/T) + 1)]] and [[1/(exp ε<sub>k</sub> + 1)]] respectively.")],
        findings=[("Exact solution",
                   "The non-Hermitian chain is brought to free quasi-particles, [[H = Σ<sub>k</sub> ε<sub>k</sub>(η<sup>†</sup><sub>k</sub>η<sub>k</sub> + ½)]], without approximation. Non-Hermiticity is confined to the pairing sector: pair creation and pair annihilation carry different amplitudes, α<sub>1</sub>~∝~γ~+~δ and α<sub>2</sub>~∝~γ~−~δ, where the Hermitian XY chain has a single anisotropy. Setting δ~=~0 recovers that chain."),
                  ("Thermal entropy",
                   "Per site, S(T) is the Brillouin-zone average of the entropy of one fermionic mode. In the Hermitian limit decoupled spins hold ln~2 at every temperature. The isotropic XX set (1,~1;~−1,~−1) is gapless, so its entropy rises without a threshold and reaches 97% of ln~2 at T~=~5; the anisotropic set (3,~5;~−2,~−4), gapped by 2, is exponentially suppressed at low temperature and reaches 74%."),
                  ("Stationary state",
                   "The von Neumann entropy per site of the generalised-Gibbs state, at δ~=~0: ln~2 for decoupled spins, 0.44 for the XX set, 0.33 for the anisotropic set (½,~3/2;~−2,~−1) and 0.07 for (3,~5;~−2,~−4). The values track the spectrum: modes far above the unit energy scale are frozen out, and the set with the largest gap retains the least."),
                  ("Classical limit",
                   "ln~2 is the entropy of a spin-½ with no preferred direction. The thermal entropy approaches it for every coupling set as the temperature grows beyond the bandwidth, and the stationary-state entropy takes the same value when the couplings and the imaginary coupling are switched off. The thesis identifies this common value as the classical limit of both measures.")],
        colophon=[("Scope", "Entropies per site, evaluated from the quasi-particle spectrum in the thermodynamic limit; the entanglement between blocks of the chain is not computed. The numbers on this page are for the Hermitian limit δ~=~0, recomputed from the dispersion; they agree with the curves of the thesis within about 0.001."),
                  ("Conventions", "Coupling sets are written (J<sub>1</sub><sup>x</sup>, J<sub>1</sub><sup>y</sup>; J<sub>2</sub><sup>x</sup>, J<sub>2</sub><sup>y</sup>). Energies and temperatures are in the units of these sets with k<sub>B</sub>~=~1; entropies are per site, in units of k<sub>B</sub>."),
                  ("Supervision", "Prof. Dr. Ekrem Aydıner, İstanbul University.")],
        tags=["Non-Hermitian spin chains", "Frustrated triangular lattice", "Jordan–Wigner fermions", "Bogoliubov transformation", "Entanglement entropy"],
        actions='<p class="dialog-note">Full text available on request.</p>',
        schem=plates.fig10()),
    "cosmo": dict(meta=("Poster · YEFAK 2023, İstanbul University", "2023"),
        title="The Complexity of the Universe",
        # Every sentence below is written for this page; nothing is quoted from the poster and none of its figures is used.
        # All numbers are for normalised densities and are evaluated by tools/plates.py (cx_rho, cx_measures).
        markup=True,
        abstract="How much structure does the wave function of a universe carry? The poster applies the statistical complexity of López-Ruiz, Mancini and Calbet, an information entropy multiplied by a disequilibrium, to exact solutions of the Wheeler–DeWitt equation for a flat universe filled with phantom dark energy. The wave functions are Bessel functions of the scale factor; their entropy, disequilibrium and complexity are studied against the equation of state~ω and the amount of phantom energy~B.",
        highlights=[('S~·~D', "Statistical complexity",
                     "The measure of López-Ruiz, Mancini and Calbet: an information entropy S multiplied by a disequilibrium D, the distance from a uniform distribution. It is built to vanish for perfect order and for perfect randomness."),
                    ('ω~&lt;~−1', "Phantom universe",
                     "A flat universe whose dark energy grows denser as it expands. Its Wheeler–DeWitt equation, with ordering parameter q, is solved exactly by Bessel functions of the scale factor."),
                    ('1.16<span class="highlight-unit">q~=~1</span>', "Density peaked at the origin",
                     "Scale-free complexity e<sup>S</sup>D of the q~=~1 wave function at ω~=~−3/2, within 1% of the value of a Gaussian, 1.17. Entropy 0.70 and disequilibrium 0.58 for B~=~1."),
                    ('1.55<span class="highlight-unit">q~=~0</span>', "Density peaked at a finite size",
                     "The q~=~0 wave function vanishes at the origin and is most probable at a finite scale factor. Entropy 1.06 and disequilibrium 0.54: more spread out, less concentrated and more complex.")],
        facts=[("Question", "What does a statistical measure of complexity say about the wave function of the universe, and how does it respond to the equation of state of dark energy and to the amount of phantom energy?"),
               ("Measure", "Shannon information entropy [[S = −∫ρ ln ρ da]] and disequilibrium [[D = ∫ρ<sup>2</sup> da]] of the density [[ρ = |ψ|<sup>2</sup>]], combined as [[C = S·D]] (López-Ruiz, Mancini and Calbet, 1995)."),
               ("Model", "Wheeler–DeWitt equation in the minisuperspace of a Friedmann–Robertson–Walker universe: flat geometry, one phantom perfect fluid with ω~&lt;~−1 and factor-ordering parameter q, [[ψ″ + (q/a)ψ′ + B a<sup>1−3ω</sup>ψ = 0]]. B is proportional to the constant that sets the phantom energy density. Equation and solutions follow Muniz, Christiansen, Cunha and Vieira."),
               ("Wave functions", "Regular solutions [[ψ ∝ a<sup>(1−q)/2</sup> J<sub>ν</sub>(z)]] with [[z ∝ √B a<sup>3(1−ω)/2</sup>]] and [[ν = (1−q)/[3(1−ω)]]]. For ω~=~−3/2 these are J<sub>0</sub> for q~=~1 and [[√a J<sub>2/15</sub>]] for q~=~0, both normalisable on a~&gt;~0.")],
        findings=[("Two orderings",
                   "For q~=~1 the density is largest at vanishing size, ρ(0)~=~0.66 for B~=~1. For q~=~0 it vanishes there and peaks at a~≈~1.32. Muniz and co-authors read the first as a universe likely to evolve from the initial singularity and the second as one that most probably begins with a finite size."),
                  ("Entropy and disequilibrium",
                   "With normalised densities at ω~=~−3/2 and B~=~1: S~=~0.70 and D~=~0.58 for q~=~1, S~=~1.06 and D~=~0.54 for q~=~0. Their product C~=~S·D is 0.40 and 0.57."),
                  ("Role of the phantom energy",
                   "B only sets the length scale of a. The entropy shifts by [[−ln B/[3(1−ω)]]], the disequilibrium scales as [[B<sup>1/[3(1−ω)]</sup>]], and the scale-free product e<sup>S</sup>D of Catalán, Garay and López-Ruiz does not depend on B at all: it is fixed by ω and q."),
                  ("Equation of state",
                   "From ω~=~−1.5 to −1.05 the entropy rises, from 0.70 to 0.83 for q~=~1 and from 1.06 to 1.66 for q~=~0, while the disequilibrium falls. The scale-free complexity grows from 1.16 to 1.22 and from 1.55 to 1.95 towards the cosmological-constant boundary ω~=~−1.")],
        colophon=[("Scope", "One minisuperspace model: flat geometry, a single phantom fluid, the regular solution. The values quoted here were recomputed for this page with normalised densities and are not taken from the plots of the poster."),
                  ("Poster", "Y.~Evkaya, <i>Evrenin Kompleksitesi</i> (The Complexity of the Universe), poster in Turkish, YEFAK~2023, İstanbul University, 27~May and 3~June~2023. Prepared in the TEBİP High Performers Program."),
                  ("Sources", "R.~López-Ruiz, H.~L.~Mancini and X.~Calbet, Phys. Lett. A 209, 321 (1995). C.~R.~Muniz, H.~R.~Christiansen, M.~S.~Cunha and H.~S.~Vieira, Phys. Dark Univ. 28, 100547 (2020), arXiv:1906.03790. R.~G.~Catalán, J.~Garay and R.~López-Ruiz, Phys. Rev. E 66, 011102 (2002).")],
        tags=["Quantum cosmology", "Wheeler–DeWitt equation", "Statistical complexity", "Information entropy", "Dark energy"],
        actions='<p class="dialog-note">Poster available on request.</p>',
        schem=plates.fig11()),
    "muon": dict(meta=("Experimental project · İstanbul University", "2020—2022"),
        title="Cosmic-Muon Scintillation Detector",
        # Every sentence below is written for this page; nothing is quoted from the report and none of its figures or
        # photographs is used.  Pulse values were read off the oscilloscope record in the report, the timer range follows
        # from the component values of its schematic (tools/plates.py: MU_*, mu_timer_f), the flux is the PDG value.
        markup=True,
        abstract="<i>Doğanın Senfonisi</i> (Nature’s Symphony) set out to make cosmic muons audible. A plastic-scintillator counter was prepared by hand, polished, wrapped and made light-tight, then coupled to a photomultiplier and run at 800~V in a dark enclosure. Its pulses, a few volts high and about ten nanoseconds long, were recorded on a fast oscilloscope; a rectangular pulse of almost half a microsecond derived from each of them feeds an LM555 timer stage that drives a loudspeaker.",
        highlights=[('800~V', "Photomultiplier supply",
                     "Operating voltage of the tube behind the light guide. Its dynode chain multiplies every photoelectron about a million-fold."),
                    ('2.7~V<span class="highlight-unit">in 12~ns</span>', "Detector pulse",
                     "Negative pulse into 50~Ω, about 12~ns wide at half height, recorded at 10~GS/s on 25~May~2022."),
                    ('447~ns', "Stretched pulse",
                     "A rectangular pulse of about −0.8~V follows every detector pulse and ends 447~ns later: the scale at which the timer stage responds, about 1~V and 500~ns."),
                    ('1<span class="highlight-unit">cm<sup>−2</sup>~min<sup>−1</sup></span>', "Sea-level muon flux",
                     "Through a horizontal surface (Particle Data Group). A 10~cm~×~10~cm tile is crossed about a hundred times a minute, once every 0.6~s on average.")],
        facts=[("Objective", "Make cosmic muons observable with table-top means, first as electrical pulses and then as sound, using natural radiation in place of a costly accelerator set-up."),
               ("Detector", "A 10~cm plastic scintillator tile with a tapered light guide. The surfaces were ground with graded abrasives and polished, wrapped tightly in aluminium foil as a reflector and sealed with light-tight tape. The guide funnels the scintillation light onto the photocathode of a photomultiplier with a resistive divider base."),
               ("Readout", "The tube runs at 800~V inside a dark enclosure. Its anode signal travels over a LEMO cable to a LeCroy digital oscilloscope: 50~Ω input, 10~GS/s, trigger on the negative edge."),
               ("Sonification", "An LM555 timer circuit, described in the report as a voltage-to-frequency converter, connected to a loudspeaker. It responds to pulses of about 1~V and 500~ns; the detector pulses are brought to that scale through the oscilloscope, so no separate pre-amplifier is needed. The stage was tested with a signal generator.")],
        findings=[("Why muons arrive",
                   "Cosmic protons strike air nuclei and produce pions, which decay within about 26~ns into muons and neutrinos. A lifetime of 2.2~µs corresponds to only 0.66~km at the speed of light, so the muons seen at the ground are relativistic ones whose lifetime is stretched by time dilation; they lose about 2~GeV on the way down."),
                  ("Detector pulse",
                   "The recorded pulse is negative, about 2.7~V high into 50~Ω and about 12~ns wide at half height, with a fall time near 9~ns. This is consistent with a plastic scintillator whose light decays in 2 to 3~ns, read by a photomultiplier."),
                  ("Stretched pulse",
                   "Each detector pulse is followed by a rectangular pulse of about −0.8~V that ends 447~ns later. It carries the event from the nanosecond scale of the tube to the scale at which the LM555 stage responds, without a separate pre-amplifier."),
                  ("Timer stage and sound",
                   "The schematic in the report wires the LM555 as an astable multivibrator: 4.7~kΩ, 1~kΩ in series with a 100~kΩ potentiometer, and 10~µF. With these values the repetition rate is adjustable from 0.7 to 21.5~Hz, so the loudspeaker gives separate clicks, not a tone. The report records an audible signal in the laboratory.")],
        colophon=[("Scope", "A single counter without coincidence: muons are not separated from ambient background or tube noise, and neither a flux nor an energy spectrum is measured. Pulse values were read for this page from the oscilloscope record and are approximate; the flux is a literature value."),
                  ("Report", "Y.~Evkaya, <i>Doğanın Senfonisi</i> (Nature’s Symphony), project report in Turkish, Department of Physics, İstanbul University. Oscilloscope record dated 25~May~2022."),
                  ("Supervision", "Prof. Dr. Suat Özkorucuklu, İstanbul University.")],
        tags=["Particle detection", "Plastic scintillator", "Photomultiplier readout", "Pulse electronics", "Cosmic rays"],
        actions='<p class="dialog-note">Full text available on request.</p>',
        schem=plates.fig12()),
}

NB = "\u00a0"
def nb(x):
    """"~" in the copy marks a no-break space and [[...]] a formula that must not break (number-unit pairs and
    formulas stay on one line)"""
    if isinstance(x, str):
        return x.replace("~", NB).replace("[[", '<span class="nw">').replace("]]]", "]</span>").replace("]]", "</span>")
    if isinstance(x, (list, tuple)):
        return type(x)(nb(i) for i in x)
    return x

def template(key, p):
    """dialog copy: header (meta, title, abstract, optional key figures), facts beside the figure plate, then the optional
    findings and colophon, and a closing line with the note or link and the keywords.  Highlight values, highlight texts
    and findings may carry inline markup (sub, span); facts and colophon only with markup=True; the rest is plain text."""
    p = {k: (v if k in ("schem", "actions") else nb(v)) for k, v in p.items()}
    esc = (lambda t: t) if p.get("markup") else html.escape     # markup=True: facts and colophon carry inline sub/sup
    facts = "".join(f"<div><dt>{html.escape(dt)}</dt><dd>{esc(dd)}</dd></div>" for dt, dd in p["facts"])
    tags = "".join(f"<span>{html.escape(t)}</span>" for t in p["tags"])
    hl = ""
    if p.get("highlights"):
        hl = ('<div class="project-highlights">' + "".join(
              f'<div class="highlight"><p class="highlight-value">{v}</p><p class="highlight-label">{html.escape(lab)}</p>'
              f'<p class="highlight-text">{txt}</p></div>' for v, lab, txt in p["highlights"]) + '</div>')
    fd = ""
    if p.get("findings"):
        fd = ('\n            <section class="project-findings" aria-label="Principal results">' + "".join(
              f'<article class="finding"><h3>{html.escape(h)}</h3><p>{txt}</p></article>' for h, txt in p["findings"])
              + '</section>')
    co = ""
    if p.get("colophon"):
        co = ('\n            <dl class="project-colophon">' + "".join(
              f"<div><dt>{html.escape(dt)}</dt><dd>{esc(dd)}</dd></div>" for dt, dd in p["colophon"]) + '</dl>')
    return f'''      <template id="project-{key}">
        <article class="dialog-project area section section-dark" data-key="{key}">
          <div class="shell area-grid">
            <div class="dialog-copy area-copy">
              <div class="project-meta"><span>{p["meta"][0]}</span><span>{p["meta"][1]}</span></div>
              <h2 id="project-{key}-title">{p["title"]}</h2>
              <p class="dialog-abstract">{p["abstract"]}</p>{hl}
              <dl class="project-facts">{facts}</dl>
            </div>
            {p["schem"]}{fd}{co}
            <div class="dialog-foot"><div class="dialog-actions">{p["actions"]}</div><div class="tags">{tags}</div></div>
          </div>
        </article>
      </template>
'''

def splice(site_dir):
    p = os.path.join(site_dir, "index.html")
    h = open(p, encoding="utf-8").read()
    for k, pr in projects.items():
        h, n = re.subn(r'[ \t]*<template id="project-%s">.*?</template>\n?' % k, lambda m: template(k, pr), h, count=1, flags=re.S)
        assert n == 1, k
    open(p, "w", encoding="utf-8").write(h)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    site = os.path.join(here, "..") if os.path.exists(os.path.join(here, "..", "index.html")) else os.path.join(here, "..", "Portfolio")
    splice(site)
    plates.splice_cards(site)
    print("project templates and card thumbnails spliced:", ", ".join(projects))
