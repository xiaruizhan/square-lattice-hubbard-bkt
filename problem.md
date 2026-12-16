# OpenRSI Physics Commons candidate

## Title

`[New problem] Can the repulsive square-lattice Hubbard model sustain a high-temperature d-wave BKT phase?`

## Field

Condensed-matter theory; strongly correlated electrons; computational many-body physics.

## Statement

Use units \(\hbar=k_{\mathrm B}=t=1\). Consider the repulsive single-band Hubbard Hamiltonian on the infinite square lattice,

\[
H=-t\sum_{\langle ij\rangle,\sigma}(c^\dagger_{i\sigma}c_{j\sigma}+\mathrm{h.c.})
-t'\sum_{\langle\langle ij\rangle\rangle,\sigma}(c^\dagger_{i\sigma}c_{j\sigma}+\mathrm{h.c.})
+8t\sum_i n_{i\uparrow}n_{i\downarrow} .
\]

Use \(t>0\) as the energy unit. Each nearest-neighbor and diagonal next-nearest-neighbor bond is counted once. Work canonically at fixed \(N_e\), so no chemical-potential term is included. The density is \(n=N_e/N_s=1-\delta\), with hole doping \(0.05\le\delta\le0.25\) and \(-0.25\le t'/t\le0.25\). Finite systems are periodic square tori. There are no long-range interactions, disorder, phonons, or additional orbitals. The Hamiltonian and parameter box above define the problem; it concerns this model, not a fit to any particular compound.

For nearest-neighbor singlet pairing, define

\[
\Delta_d(i)=\frac{1}{2}\sum_{\eta=\pm\hat x,\pm\hat y}s_\eta
\big(c_{i\uparrow}c_{i+\eta,\downarrow}-c_{i\downarrow}c_{i+\eta,\uparrow}\big),
\qquad s_{\pm\hat x}=+1,\quad s_{\pm\hat y}=-1,
\]

For a radial shell \(\mathcal R_r=\{\mathbf r:|\mathbf r|=r\}\), define the site- and shell-averaged pair correlation

\[
P_d(r)=\lim_{N_s\to\infty}\frac{1}{N_s|\mathcal R_r|}\sum_i\sum_{\mathbf r\in\mathcal R_r}
\langle\Delta_d^\dagger(i+\mathbf r)\Delta_d(i)\rangle .
\]

On an \(L_x\times L_y\) torus, let \(\Theta\) be the total twist of the pair-field phase across the x boundary and define the helicity modulus by

\[
F(\Theta)-F(0)=\tfrac12\rho_s\frac{L_y}{L_x}\Theta^2+o(\Theta^2),
\]

where \(F\) is the total free energy. This fixes the normalization: the BKT jump is \(\rho_s(T_{\rm BKT}^-)=2T_{\rm BKT}/\pi\). Define \(T_{\rm BKT}(t',\delta)\) as the transition below which the thermodynamic-limit pair correlation has algebraic order, with exponent approaching \(\eta_d=1/4\) at the transition. Set \(T_{\rm BKT}=0\) if no such phase exists. Coexisting charge or spin stripe order does not by itself exclude a superconducting phase; it must be resolved through the pair and competing-order correlations.

Define

\[
T_{\max}=\sup_{\substack{-0.25\le t'/t\le0.25\\0.05\le\delta\le0.25}}
T_{\rm BKT}(t',\delta)
\]

and determine whether it reaches or exceeds \(0.05t\). A complete positive answer must also locate a nonzero-area region in \((t'/t,\delta)\) with \(T_{\rm BKT}\ge0.05t\) and give a controlled interval for \(T_{\max}/t\). A complete negative answer must give a controlled upper bound \(T_{\max}<0.05t\) over the entire parameter box. An isolated point at the threshold, or a result whose uncertainty overlaps it, is a boundary/partial result and must be identified as such. A result at one isolated cluster size, a divergent finite-cluster pairing susceptibility, or a mean-field transition temperature alone does not decide the question. Partial results that narrow a parameter interval, establish a controlled lower bound at a specific point, or exclude a subregion are useful and should report the claimed scope explicitly.

The numerical threshold \(0.05t\) is fixed as part of this question. It is the scale used by Arovas et al. to illustrate “high-temperature” superconductivity for bandwidth \(W\simeq8t\); it is not a material-specific estimate.

## Best known result

There is compelling numerical evidence for strong pairing tendencies and superconducting ground states in parts of the doped Hubbard phase diagram, but the finite-temperature transition scale in the thermodynamic limit is not determined across the parameter box above. At \(U/t=8\), \(t'=0\), and \(\delta=1/8\), multi-method ground-state studies support filled stripes without uniform long-range \(d\)-wave superconductivity. With nonzero \(t'\), Xu et al. combined DMRG and constrained-path AFQMC and found a dome-like thermodynamic-limit ground-state pairing order parameter coexisting with partially filled stripes on the hole-doped side. They explicitly state that they did not predict transition temperatures. The 2026 eight-leg-cylinder study finds strong charge-density-wave correlations for the studied \(t'\le0\) cases, while results for \(t'>0\) are more boundary-condition sensitive; it does not determine the two-dimensional finite-temperature transition. A 2025 finite-temperature DQMC preprint reports pairing tendencies on the electron-doped side but states that the sign problem prevents a reliable Kosterlitz–Thouless temperature extraction below \(T/t=0.2\); it is a methodological neighbor, not direct evidence for the hole-doped parameter box posed here.

The best known results therefore establish finite-size and ground-state constraints, not the requested \(T_{\rm BKT}\) or a uniform upper bound on \(T_{\max}\). See [sources.md](sources.md) for source-by-source scope and caveats.

## Why it matters

The repulsive square-lattice Hubbard model is a minimal many-body theory of electrons with local interactions. Establishing whether it generates a robust high-temperature superconducting phase—after thermodynamic extrapolation and competition with charge and spin order—would answer a basic question about what local electronic correlations alone can do. It would also set a quantitative benchmark for methods intended to explain correlated quantum matter more broadly. The proposal does not claim that this model alone quantitatively describes any one material.

## How an answer can be checked

The accompanying checker assigns a reproducible 100-point completeness score to the evidence package. A submission gives raw data, not only a plotted curve or a fitted transition temperature: finite-size free energies under multiple boundary twists, \(d\)-wave pair correlations with uncertainties, charge and spin structure factors, and density/energy data over a stated \((t',\delta,T)\) mesh, together with integer particle counts, system sizes, numerical errors, parameter provenance, code revisions, and executable commands.

The Python checker validates the model and input schema, independently recomputes the \(2\times2\) open-cluster exact-diagonalization reference, checks twist-curvature stability, fits \(\eta_d\) with the submitted uncertainties, and only pairs the BKT jump and pair-exponent diagnostics when \((t',\delta,T,L_x,L_y)\) match exactly. It also checks raw charge/spin structure-factor coverage and reports each completeness component separately. Passing is a package-structure result only: it cannot certify a thermodynamic-limit extrapolation, the independence of numerical methods, or a uniform upper bound over a continuous parameter box. Those claims require reproducible calculations and independent expert review.

A positive result must establish both BKT diagnostics in a region with nonzero width in \(t'\) and \(\delta\), with uncertainty small enough to resolve the \(0.05t\) threshold. A negative result must bound the whole parameter box; absence of a signal on a finite grid is not a negative solution. A strong claim should include at least two methodologically distinct calculations, such as DMRG/tensor networks and AFQMC/diagrammatic Monte Carlo, with a shared parameter point and biases stated. Raw finite-size data and the claimed extrapolation must be reviewable together.

## Sources

See [sources.md](sources.md).

## Materials

Checker source, tests, frozen exact-diagonalization reference, input contract, and red-team fixtures are in this directory; the public materials repository will be linked here once published.

## AI trajectory

OpenAI Codex assisted with literature search, deduplication, formulation, checker implementation, and red-team calibration. The dated preparation record is in [trace/trajectory.md](trace/trajectory.md); keep this Codex session for audit. The record is a redacted work log, not a raw transcript export.

## Contributors

Xiarui Zhan | Peking University | | xiaruizhan | proposer

## Confirmation

- [ ] I confirm that the statement is in my own words and every source is real and supports the associated claim.
- [ ] I agree that the issue text is published under CC BY 4.0 and that linked code/data retain their stated licenses.

## Credit consent

- [ ] I agree to be credited on follow-up work according to contribution, and the website may display my name and affiliation.

