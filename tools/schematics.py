"""Researcher-profile dialogs (Fig. 3–6) in the layout of the project dialogs: header, abstract, four key items, facts beside
the plate, four findings, colophon and keywords.  The plates are drawn by tools/plates.py (fig3 … fig6).

  python3 tools/schematics.py      writes the four <template id="profile-…"> blocks into index.html

Sources: the CV and the research statement of December 2026 and the M.Sc. thesis.  No personal details beyond the name and the
yevkaya.com address, no application targets and no figures of others."""
import html, os, re
import plates

NB = " "
def nb(x):
    """"~" marks a no-break space and [[...]] a formula that must not break, as in tools/projects.py"""
    if isinstance(x, str):
        return x.replace("~", NB).replace("[[", '<span class="nw">').replace("]]]", "]</span>").replace("]]", "</span>")
    if isinstance(x, (list, tuple)):
        return type(x)(nb(i) for i in x)
    return x

CV = ('<a class="button button-dialog" href="assets/documents/Yaman-Evkaya-CV.pdf" target="_blank" rel="noopener">'
      'Curriculum vitae <span aria-hidden="true">↗</span></a>')

areas = {
    "theory": dict(sec="theoretical-profile", meta=("Researcher profile · Theory", "01 / 04"),
        title="Theoretical Profile",
        abstract="I study gauge theories, the theories behind the forces of nature, on a lattice, where they can be solved exactly on a computer. My M.Sc. thesis at LMU Munich asks how quarks are confined and how the string between them breaks. Next, I want to take these questions to lattice QCD, instantons, holography and quantum gravity.",
        highlights=[("SU(2)", "Non-Abelian quantum links",
                     "The model of my M.Sc. thesis: quarks on a honeycomb lattice, with colour flux on its links."),
                    ('1.03<span class="highlight-unit">J/a</span>', "Confinement-like string",
                     "With heavy quarks the energy grows almost linearly with distance; light quarks weaken it by about half."),
                    ('e<sup>−S₀</sup>', "Topology and instantons",
                     "Tunnelling between vacua: the simplest example of topology in quantum field theory."),
                    ('spin~2', "Gravity as a field theory",
                     "A seminar talk at LMU on the quantisation of the massless spin-2 field, the graviton.")],
        facts=[("Focus", "Confinement, screening and string breaking in gauge theories, beyond perturbation theory."),
               ("Established", "SU(2) quantum-link models with dynamical matter; earlier, non-Hermitian spin chains and quantum heat engines."),
               ("Developing", "Lattice QCD and instantons, supersymmetric gauge theories, holography and quantum gravity."),
               ("Training", "Quantum field theory, QCD and the Standard Model, particle physics; additional courses in supersymmetry, string theory and quantum gravity.")],
        findings=[("In short",
                   "Heavy quarks are held together by a string whose energy grows with distance. Light quarks screen them and the string breaks, and the thesis follows this in real time. Every result is stated through gauge-invariant quantities and as a finite-lattice result. The same questions lead on to Euclidean lattice simulations, holography and quantum simulation, with instantons as a common thread.")],
        colophon=[("Supervision", "M.Sc. thesis in the Quantum Many-Body Theory group of Prof. Fabian Grusdt, LMU Munich (MCQST); B.Sc. thesis with Prof. Ekrem Aydıner, İstanbul University."),
                  ("Talks", "Gravity as a field theory (massless spin-2 field), seminar talk, LMU Munich, July~2025; poster on SU(2) lattice gauge dynamics, Istanbul QG Workshop, Boğaziçi University, September~2026."),
                  ("Schools", "International Congress on Mathematical Physics, Strasbourg (2024); QMATH16, TU Munich (2025); TRR~352 winter schools, LMU Munich (2025, 2026); Sarajevo School of High Energy Physics (2025); summer schools on current topics in mathematical physics, Zurich (2024) and Warsaw (2023).")],
        tags=["Lattice gauge theory", "Quantum link models", "Confinement", "Instantons", "Gauge–gravity duality", "Quantum gravity"],
        actions=CV, schem=plates.fig3()),
    "computation": dict(sec="computational-profile", meta=("Researcher profile · Computation", "02 / 04"),
        title="Computational Profile",
        abstract="I write the numerical codes that solve these models: exact calculations in very large Hilbert spaces, real-time simulations and tensor networks. Every result is checked by a second, independent code, and the tests are fixed before the calculations run.",
        highlights=[('24<span class="highlight-unit">million states</span>', "Largest exact sector",
                     "Solved without any approximation, with two independent eigensolvers."),
                    ('4~×~10<sup>−12</sup>', "Tensor networks against exact",
                     "Tensor-network ground states match the exact ones to this precision."),
                    ('10<sup>−12</sup>', "Independent re-derivation",
                     "A second code, written separately, reproduces the exact data."),
                    ('18<span class="highlight-unit">of 29</span>', "Predictions fixed in advance",
                     "18 confirmed and one rejected; the rest are reported as exploratory or not evaluable.")],
        facts=[("Methods", "Exact diagonalisation, real-time evolution, DMRG and TDVP tensor networks, Krylov methods."),
               ("Stack", "Python (NumPy, SciPy), Julia (ITensors, KrylovKit) and basic C++."),
               ("Infrastructure", "Linux, Bash, SLURM clusters, Git and LaTeX.")],
        findings=[("Why the numbers hold",
                   "Each exact result is reproduced by a second code written from scratch. Tests and tolerances are fixed before the runs, and a run that fails a test is reported as such instead of being tuned until it passes.")],
        colophon=[("Scope", "All numbers come from the M.Sc. thesis (LMU Munich, 2026); the real-time data are shown in Fig.~1 and Fig.~7."),
                  ("Units", "Energies in J~=~t<sub>h</sub>, electric response in J/a with a~=~one link, times in ħ/J.")],
        tags=["Exact diagonalisation", "Tensor networks", "DMRG and TDVP", "Krylov methods", "HPC", "Reproducibility"],
        actions=CV, schem=plates.fig4()),
    "ai": dict(sec="ai-augmented-research", meta=("Researcher profile · AI", "03 / 04"),
        title="AI-Augmented Research",
        abstract="I use AI tools to write, debug and review research code faster, but the physics, the tests and the conclusions stay mine. I am also building a fully local research assistant on open-weight models, and I am interested in machine learning inside physics simulations.",
        highlights=[("Local", "Open-weight models",
                     "Models run on my own computer: no cloud, and no data leaves the machine."),
                    ("Cited", "Traceable answers",
                     "Answers grounded in my notes and in the physics literature, with their sources."),
                    ("Exact", "Learned proposals",
                     "A learned sampler can speed up a simulation without changing its result."),
                    ("Human", "Physics stays mine",
                     "AI helps with code and literature; models, tests and conclusions are mine.")],
        facts=[("Agentic development", "Claude Code and OpenAI Codex for implementing, debugging and refactoring Python and Julia code."),
               ("Local deployment", "llama.cpp and Jan with open-weight models, and a retrieval prototype over my notes (Fig.~8)."),
               ("Verification", "Generated code is tested against identities, constraints and exact results before use."),
               ("Next steps", "Agents that can run code on clusters, and fine-tuning on physics literature.")],
        findings=[("How I use AI",
                   "AI speeds up the routine work: writing, debugging and reviewing code and searching the literature. It does not choose models, tests or conclusions, and its output has to pass the same checks as my own code. In the toy example of Fig.~5, a learned proposal decorrelates a sampler within one step, where a local random walk needs about 300, and both give the exact result.")],
        colophon=[("Scope", "The sampler comparison of Fig.~5 is a toy example computed for this page, not a result of the thesis.")],
        tags=["Agentic coding", "Local language models", "Retrieval", "Machine learning for sampling", "Verification"],
        actions='<p class="dialog-note">Local assistant: see Fig.~8 under Research Projects.</p>'.replace("~", NB), schem=plates.fig5()),
    "industry": dict(sec="industrial-interests", meta=("Researcher profile · Industry", "04 / 04"),
        title="Industrial Interests",
        abstract="I am looking for research and engineering roles that turn quantum modelling into working algorithms and reliable software. My base is quantum simulation; I am developing quantum algorithms, error correction and quantum machine learning.",
        highlights=[("QEC", "Error correction",
                     "A seminar talk at LMU on stabiliser codes and fault-tolerant gates."),
                    ('2nd<span class="highlight-unit">order</span>', "Hardware mapping",
                     "Mapping the lattice model of my thesis onto a cold-atom quantum simulator."),
                    ("HPC", "Engineering practice",
                     "Reproducible runs on clusters, version control and tests fixed in advance."),
                    ('C1<span class="highlight-unit">· B2</span>', "Working languages",
                     "Turkish native, English C1, German B2 and Russian A1; based in Munich.")],
        facts=[("Objective", "Research and engineering roles in quantum technology and scientific software."),
               ("Established base", "Exact and tensor-network simulation of quantum many-body systems."),
               ("Developing", "Quantum algorithms, quantum error correction, quantum machine learning and quantum simulators."),
               ("Practice", "Python, Julia, Linux and HPC; independent checks and complete reporting.")],
        findings=[("What I bring",
                   "I can take a model from equations to hardware: in my thesis, effective couplings map the lattice model onto a cold-atom setup. Error correction is the next step, trading more qubits for fewer errors, as the repetition code in Fig.~6 shows. Every result comes with its checks, so that it can be trusted for engineering decisions.")],
        colophon=[("Scope", "Panels (b) and (c) of Fig.~6 are textbook models computed for this page: the bit-flip repetition code with independent errors, and three levels coupled through one detuned mediator."),
                  ("Seminar", "Quantum error correction: stabiliser formalism, error-correcting codes and fault-tolerant gates, LMU Munich, February~2025.")],
        tags=["Quantum simulation", "Quantum algorithms", "Quantum error correction", "Quantum machine learning", "Scientific software"],
        actions=CV, schem=plates.fig6()),
}

def template(key, a):
    """the project-dialog layout (tools/projects.py) for a profile area; facts and colophon may carry inline sub/sup"""
    a = {k: (v if k in ("schem", "actions") else nb(v)) for k, v in a.items()}
    facts = "".join(f"<div><dt>{html.escape(dt)}</dt><dd>{dd}</dd></div>" for dt, dd in a["facts"])
    tags = "".join(f"<span>{html.escape(t)}</span>" for t in a["tags"])
    hl = ('<div class="project-highlights">' + "".join(
          f'<div class="highlight"><p class="highlight-value">{v}</p><p class="highlight-label">{html.escape(lab)}</p>'
          f'<p class="highlight-text">{txt}</p></div>' for v, lab, txt in a["highlights"]) + '</div>')
    fd = ('\n            <section class="project-findings" aria-label="Principal points">' + "".join(
          f'<article class="finding"><h3>{html.escape(h)}</h3><p>{txt}</p></article>' for h, txt in a["findings"]) + '</section>')
    co = ('\n            <dl class="project-colophon">' + "".join(
          f"<div><dt>{html.escape(dt)}</dt><dd>{dd}</dd></div>" for dt, dd in a["colophon"]) + '</dl>')
    return f'''      <template id="profile-{key}">
        <article class="dialog-project dialog-profile area section section-dark" id="{a["sec"]}" data-key="{key}">
          <div class="shell area-grid">
            <div class="dialog-copy area-copy">
              <div class="project-meta"><span>{a["meta"][0]}</span><span>{a["meta"][1]}</span></div>
              <h2 id="{a["sec"]}-title">{a["title"]}</h2>
              <p class="dialog-abstract">{a["abstract"]}</p>{hl}
              <dl class="project-facts">{facts}</dl>
            </div>
            {a["schem"]}{fd}{co}
            <div class="dialog-foot"><div class="dialog-actions">{a["actions"]}</div><div class="tags">{tags}</div></div>
          </div>
        </article>
      </template>
'''

def splice(site_dir):
    p = os.path.join(site_dir, "index.html")
    h = open(p, encoding="utf-8").read()
    for k, a in areas.items():
        h, n = re.subn(r'[ \t]*<template id="profile-%s">.*?</template>\n?' % k, lambda m: template(k, a), h, count=1, flags=re.S)
        assert n == 1, k
    open(p, "w", encoding="utf-8").write(h)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    site = os.path.join(here, "..") if os.path.exists(os.path.join(here, "..", "index.html")) else os.path.join(here, "..", "Portfolio")
    splice(site)
    plates.splice_cards(site)
    print("profile templates spliced:", ", ".join(areas))
