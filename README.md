# The Quantum Ontology of Light

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18206807.svg)](https://doi.org/10.5281/zenodo.18206807)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**Complete repository for the review paper:**  
*"The Quantum Ontology of Light: From Wave-Particle Duality to Quantum Field Theory and Beyond"*

## 📖 Overview

This repository contains all code, data, and LaTeX source files for the comprehensive review paper on the quantum nature of light. The project demonstrates how quantum electrodynamics (QED) provides a complete and paradox-free description of light's behavior, resolving the historical wave-particle duality through the framework of quantum field theory.

## 🗂️ Repository Structure

```

quantum-ontology-light/
│
├── main.tex                    # Main LaTeX document
├── references.bib              # Bibliography (BibTeX)
├── The_Quantum_Ontology_of_Light.pdf  # Compiled PDF
│
├── quantum_simulations.py      # Main quantum optics simulations
├── data_analysis.py            # Data analysis and visualization
├── quantum_optics_simulations.py  # Additional simulations
│
├── images/                     # All figures used in paper
│   ├── banner_image.png
│   ├── double_slit_quantum.png
│   ├── feynman_diagram.png
│   ├── historical_development.png
│   ├── photoelectric_modern.png
│   ├── photon_localization.png
│   ├── qft_photon.png
│   ├── quantum_eraser.png
│   └── squeezed_light.png
│
├── data/                       # Generated simulation data
│   ├── double_slit_data.csv
│   ├── hom_dip_data.csv
│   ├── photon_statistics.csv
│   └── casimir_force.csv
│
├── figures/                    # Generated analysis figures
│   ├── double_slit.png
│   ├── hom_dip.png
│   ├── photon_statistics.png
│   ├── casimir_effect.png
│   └── composite_figure.png
│
├── requirements.txt            # Python dependencies
├── Makefile                    # LaTeX compilation automation
├── README.md                   # This file
└── .gitignore                  # Git ignore file

```

*Note: `data/` and `figures/` directories will be created when you run the simulations.*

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
python quantum_simulations.py
```

This will create CSV files in the data/ directory.

4. Run Analysis and Generate Figures

```bash
python data_analysis.py
```

This will generate publication-quality figures in the figures/ directory.

5. Compile the LaTeX Paper

```bash
make paper
```

Or manually:

```bash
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

```bash
numpy>=1.21.0
scipy>=1.7.0
matplotlib>=3.5.0
pandas>=1.3.0
seaborn>=0.11.0
```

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

· Paper PDF: [The_Quantum_Ontology_of_Light.pdf](https://anshuman365.github.io/research/paper/assets/research/paper/46753/The_Quantum_Ontology_of_Light.pdf)

· Zenodo Record: [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18206807.svg)](https://doi.org/10.5281/zenodo.18206807)

· GitHub Repository: [github.com/anshuman365/quantum-ontology-light](https://github.com/anshuman365/quantum-ontology-light)


---

"The photon is not a 'little ball of light' nor a 'vibration in a medium,' but rather an irreducible entity described completely by its transformation properties under the Poincaré group and gauge group U(1)."
