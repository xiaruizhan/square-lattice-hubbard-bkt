# Submission title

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

Each nearest-neighbor and diagonal next-nearest-neighbor bond is counted once. Work canonically at fixed \(N_e\), so no chemical-potential term is included. The density is \(n=N_e/N_s=1-\delta\), with hole doping \(0.05\le\delta\le0.25\) and \(-0.25\le t'/t\le0.25\). Finite systems are periodic square tori. There are no long-range interactions, disorder, phonons, or additional orbitals. This is a model question, not a fit to one compound.

For nearest-neighbor singlet pairing, define

\[
\Delta_d(i)=\frac{1}{2}\sum_{\eta=\pm\hat x,\pm\hat y}s_\eta
\big(c_{i\uparrow}c_{i+\eta,\downarrow}-c_{i\downarrow}c_{i+\eta,\uparrow}\big),
\qquad s_{\pm\hat x}=+1,\quad s_{\pm\hat y}=-1,
\]

For the radial shell \(\mathcal R_r=\{\mathbf r:|\mathbf r|=r\}\), define the thermodynamic-limit site- and shell-averaged correlation

\[
P_d(r)=\lim_{N_s\to\infty}\frac{1}{N_s|\mathcal R_r|}\sum_i\sum_{\mathbf r\in\mathcal R_r}
\langle\Delta_d^\dagger(i+\mathbf r)\Delta_d(i)\rangle .
\]

On an \(L_x\times L_y\) torus, let \(\Theta\) be the total twist of the pair-field phase across the x boundary and define the helicity modulus by

\[
F(\Theta)-F(0)=\tfrac12\rho_s\frac{L_y}{L_x}\Theta^2+o(\Theta^2),
\]

where \(F\) is the total free energy. This convention gives the BKT jump \(\rho_s(T_{\rm BKT}^-)=2T_{\rm BKT}/\pi\). Define \(T_{\rm BKT}(t',\delta)\) as the transition below which the thermodynamic-limit pair correlation is algebraic, with exponent tending to \(\eta_d=1/4\) at the transition; set it to zero if no such phase exists. Coexisting charge or spin stripe order does not by itself exclude a superconducting phase and must be diagnosed alongside pairing.

Define

\[
T_{\max}=\sup_{\substack{-0.25\le t'/t\le0.25\\0.05\le\delta\le0.25}}
T_{\rm BKT}(t',\delta).
\]

Determine whether \(T_{\max}\ge0.05t\). A complete positive answer must locate a nonzero-area region in \((t'/t,\delta)\) with \(T_{\rm BKT}\ge0.05t\) and give a controlled interval for \(T_{\max}/t\). A complete negative answer must give a controlled upper bound \(T_{\max}<0.05t\) over the entire continuous parameter box. An isolated point at the threshold or an uncertainty interval crossing it is a boundary/partial result. A result at one isolated cluster size, a divergent finite-cluster pairing susceptibility, or a mean-field transition temperature alone does not decide the question. Partial results should state their scope.

The threshold \(0.05t\) is fixed as part of this problem. Arovas et al. use it to illustrate a high-temperature scale for bandwidth \(W\simeq8t\); it is not a material-specific estimate.

## Best known result

At \(U/t=8,t'=0,\delta=1/8\), multi-method ground-state studies support filled stripes without uniform long-range \(d\)-wave superconductivity. With nonzero \(t'\), Xu et al. combined DMRG and constrained-path AFQMC and found a dome-like thermodynamic-limit ground-state pairing order parameter coexisting with partially filled stripes on the hole-doped side. They explicitly state that they did not predict transition temperatures. The 2026 eight-leg-cylinder MPS study finds charge-density-wave order dominant in the studied \(t'\le0\) cases, while the \(t'>0\) results are more boundary-condition sensitive; it does not determine a two-dimensional finite-temperature transition. A 2025 finite-temperature DQMC preprint reports pairing tendencies on the electron-doped side but says the sign problem prevents reliable Kosterlitz–Thouless temperature extraction below \(T/t=0.2\); it is a methodological neighbor, not a direct benchmark for this hole-doped parameter box.

The reviews by Arovas et al. and Qin et al. identify high-temperature superconductivity in the repulsive Hubbard model, the location of the \(d\)-wave region, and the finite-temperature competition with stripe order as open problems. The present question fixes one model and a numerical threshold so that the requested result is unambiguous.

## Why it matters

The repulsive square-lattice Hubbard model is a minimal many-body theory of electrons with local interactions. Establishing whether it supports a robust high-temperature superconducting phase after thermodynamic extrapolation and competition with charge and spin order would answer a basic question about what local electronic correlations alone can produce and provide a quantitative benchmark for numerical many-body methods.

## How an answer can be checked

The public materials repository contains a Python 3 checker and synthetic calibration/red-team tests. A submission supplies raw finite-size free energies under multiple pair-phase twists, \(d\)-wave pair correlations and uncertainties, charge/spin structure factors, canonical particle counts, density/energy data, model provenance, code revision, and commands. The checker independently recomputes a \(2\times2\) open-cluster exact-diagonalization reference, derives stiffness from multiple symmetric twist pairs, fits \(\eta_d\), and joins jump and exponent diagnostics only at identical \((t',\delta,T,L_x,L_y)\). It scores package completeness and internal consistency; it does not certify superconductivity, a thermodynamic-limit extrapolation, or a continuous-domain bound. Those claims require independent reproduction and expert review. The full input schema and limits are in the repository.

## Sources

1. D. P. Arovas, E. Berg, S. A. Kivelson, and S. Raghu, “The Hubbard Model,” *Annual Review of Condensed Matter Physics* **13**, 239–274 (2022), Sec. 9.1, https://doi.org/10.1146/annurev-conmatphys-031620-102024, arXiv:2103.12097. Explicitly states that high-temperature superconductivity at intermediate coupling remains unsettled and gives $0.05t$ as a representative scale.
2. M. Qin, T. Schäfer, S. Andergassen, P. Corboz, and E. Gull, “The Hubbard Model: A Computational Perspective,” *Annual Review of Condensed Matter Physics* **13**, 275–302 (2022), https://doi.org/10.1146/annurev-conmatphys-090921-033948. Reviews the open challenges of locating $d$-wave superconductivity and resolving intertwined and finite-temperature competing orders.
3. J. P. F. LeBlanc et al., “Solutions of the Two-Dimensional Hubbard Model: Benchmarks and Results from a Wide Range of Numerical Algorithms,” *Physical Review X* **5**, 041041 (2015), https://doi.org/10.1103/PhysRevX.5.041041.
4. M. Qin et al., “Absence of Superconductivity in the Pure Two-Dimensional Hubbard Model,” *Physical Review X* **10**, 031016 (2020), https://doi.org/10.1103/PhysRevX.10.031016.
5. H. Xu, C.-M. Chung, M. Qin, U. Schollwöck, S. R. White, and S. Zhang, “Coexistence of superconductivity with partially filled stripes in the Hubbard model,” *Science* **384**, eadh7691 (2024), https://doi.org/10.1126/science.adh7691.
6. H.-C. Jiang, T. P. Devereaux, and S. A. Kivelson, “Competition between charge-density-wave and superconducting orders on eight-leg square Hubbard cylinders,” *npj Quantum Materials* **11**, 80 (2026), https://doi.org/10.1038/s41535-026-00910-7; arXiv:2511.18644 (2025).
7. W. O. Wang and T. P. Devereaux, “Finite-temperature signatures of underlying superconductivity in the electron-doped Hubbard model,” arXiv:2510.16616 (2025 preprint). Included as neighboring method context; this work concerns electron doping.

## Materials

https://github.com/xiaruizhan/square-lattice-hubbard-bkt

## Tools used

OpenAI Codex; Python 3 standard library; GitHub; the OpenRSI Physics Commons templates and contributor instructions.

## AI trajectory

Redacted preparation record: https://github.com/xiaruizhan/square-lattice-hubbard-bkt/blob/main/trace/trajectory.md. This is a dated ordered work log, not a raw session transcript export; the Codex session is retained.

## Contributors

Xiarui Zhan | Peking University | | xiaruizhan | proposer

## Confirmation

- [x] The statement is written in my own words (or quotations are attributed), and every source is real and supports the associated claim.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

## Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
