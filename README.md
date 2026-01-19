# The Quantum Ontology of Light

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18206807.svg)](https://doi.org/10.5281/zenodo.18206807)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![arXiv](https://img.shields.io/badge/arXiv-2501.XXXXX-b31b1b.svg)](https://arxiv.org/abs/2501.XXXXX)

**Complete repository for the review paper:**  
*"The Quantum Ontology of Light: From Wave-Particle Duality to Quantum Field Theory and Beyond"*

## 📖 Overview

This repository contains all code, data, and LaTeX source files for the comprehensive review paper on the quantum nature of light. The project demonstrates how quantum electrodynamics (QED) provides a complete and paradox-free description of light's behavior, resolving the historical wave-particle duality through the framework of quantum field theory.

## 🗂️ Repository Structure

```

quantum-ontology-light/
│
├── paper/                          # LaTeX source files
│   ├── main.tex                    # Main LaTeX document
│   ├── references.bib              # Bibliography (BibTeX)
│   ├── figures/                    # All figures (PDF, PNG)
│   └── quantum_ontology_light.pdf  # Compiled PDF
│
├── code/                           # Python simulation code
│   ├── quantum_simulations.py      # Main quantum optics simulations
│   ├── data_analysis.py            # Data analysis and visualization
│   └── quantum_optics_simulations.py  # Additional simulations
│
├── data/                           # Generated simulation data
│   ├── double_slit_data.csv        # Double-slit interference
│   ├── hom_dip_data.csv            # Hong-Ou-Mandel dip
│   ├── photon_statistics.csv       # Photon number distributions
│   └── casimir_force.csv           # Casimir force calculations
│
├── figures/                        # Generated figures
│   ├── double_slit.png             # Interference pattern
│   ├── hom_dip.png                 # HOM dip visualization
│   ├── photon_statistics.png       # Statistics comparison
│   ├── casimir_effect.png          # Casimir force plot
│   └── composite_figure.png        # All results combined
│
├── docs/                           # Documentation
│   └── zenodo_metadata.md          # Zenodo metadata description
│
├── requirements.txt                # Python dependencies
├── Makefile                        # LaTeX compilation
├── README.md                       # This file
└── LICENSE                         # License file

```

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/anshuman365/quantum-ontology-light.git
cd quantum-ontology-light
```

2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

3. Generate Simulation Data

```bash
python code/quantum_simulations.py
```

This will create CSV files in the data/ directory.

4. Run Analysis and Generate Figures

```bash
python code/data_analysis.py
```

This will generate publication-quality figures in the figures/ directory.

5. Compile the LaTeX Paper

```bash
make paper
```

Or manually:

```bash
cd paper
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

📊 Features

Quantum Simulations Include:

· Double-slit interference with finite slit width effects
· Hong-Ou-Mandel dip for indistinguishable photons
· Photon statistics for coherent, thermal, and squeezed states
· Casimir force calculations between parallel plates
· Quantum eraser interference pattern recovery
· Vacuum fluctuation energy density calculations
· Second-order correlation functions g²(τ)

Data Analysis Features:

· Publication-quality figure generation
· Statistical analysis of simulation results
· Fourier analysis of interference patterns
· Power law verification for Casimir force
· Comparative visualization of quantum states

🔬 Scientific Content

The paper and simulations cover:

1. Historical Development: From Newton's corpuscles to Maxwell's waves
2. Quantum Revolution: Planck's quantization to Einstein's photons
3. QED Framework: Complete mathematical formulation of quantum electrodynamics
4. Modern Quantum Optics: Non-classical states, interference, and statistics
5. Photon Localization: Wavefunction representations and position operators
6. Advanced Topics: Curved spacetime, quantum gravity, and topological photonics
7. Quantum Information: Photons as flying qubits for quantum computing

📈 Results

Key findings from simulations:

1. Wave-Particle Synthesis: Interference and particle detection emerge naturally from QED
2. Photon Statistics: Different quantum states yield distinct statistical signatures
3. Vacuum Effects: Casimir force demonstrates reality of zero-point energy
4. Quantum Eraser: Which-path information controls interference visibility
5. HOM Dip: Photon indistinguishability leads to quantum interference in detection

🧪 Dependencies

Python Packages:

· numpy >= 1.21.0
· scipy >= 1.7.0
· matplotlib >= 3.5.0
· pandas >= 1.3.0
· seaborn >= 0.11.0

LaTeX Distribution:

· TeX Live 2023 or later
· Required packages: amsmath, graphicx, hyperref, cite, siunitx

📄 Citation

If you use this code or paper in your research, please cite:

```bibtex
@software{singh2026quantum,
  author = {Singh, Anshuman},
  title = {The Quantum Ontology of Light: Complete Code and Data Repository},
  year = {2026},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.18206807},
  url = {https://doi.org/10.5281/zenodo.18206807}
}

@article{singh2026quantum,
  title = {The Quantum Ontology of Light: From Wave-Particle Duality to Quantum Field Theory and Beyond},
  author = {Singh, Anshuman},
  year = {2026},
  journal = {Zenodo},
  doi = {10.5281/zenodo.18206807}
}
```

📝 License

This work is licensed under a Creative Commons Attribution 4.0 International License.

👨‍🔬 Author

Anshuman Singh
Independent Physics Research Aspirant
Email: anshumansingh3697@gmail.com
GitHub: anshuman365
ORCID: 0009-0000-0000-0000

🙏 Acknowledgments

· The open physics community and arXiv.org
· Developers of Python scientific computing libraries
· Foundational work by Dirac, Feynman, Glauber, and others
· Zenodo for open research data preservation

🔗 Links

· Paper PDF: Download
· Zenodo Record: 10.5281/zenodo.18206807
· arXiv: 2501.XXXXX [quant-ph]
· GitHub Repository: anshuman365/quantum-ontology-light

---

"The photon is not a 'little ball of light' nor a 'vibration in a medium,' but rather an irreducible entity described completely by its transformation properties under the Poincaré group and gauge group U(1)."
