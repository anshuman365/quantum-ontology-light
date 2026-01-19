# Makefile for Quantum Ontology of Light Paper
# Author: Anshuman Singh
# Date: 2026-01-16

# Configuration
TEX = pdflatex
BIBTEX = bibtex
MAIN = main
TEXDIR = paper
BUILDDIR = build
FIGUREDIR = figures
DATADIR = data

# Default target
all: paper figures

# Compile LaTeX paper
paper: $(TEXDIR)/$(MAIN).tex $(TEXDIR)/references.bib
	@echo "Compiling LaTeX document..."
	@mkdir -p $(BUILDDIR)
	cd $(TEXDIR) && \
	$(TEX) -output-directory=../$(BUILDDIR) $(MAIN).tex && \
	cd ../$(BUILDDIR) && \
	$(BIBTEX) $(MAIN) && \
	cd ../$(TEXDIR) && \
	$(TEX) -output-directory=../$(BUILDDIR) $(MAIN).tex && \
	$(TEX) -output-directory=../$(BUILDDIR) $(MAIN).tex
	@echo "PDF generated: $(BUILDDIR)/$(MAIN).pdf"

# Generate all figures
figures: data
	@echo "Generating figures..."
	python code/data_analysis.py
	@echo "Figures saved to $(FIGUREDIR)/"

# Generate simulation data
data:
	@echo "Generating simulation data..."
	python code/quantum_simulations.py
	@echo "Data saved to $(DATADIR)/"

# Clean build files
clean:
	@echo "Cleaning build files..."
	rm -rf $(BUILDDIR)/*.aux $(BUILDDIR)/*.bbl $(BUILDDIR)/*.blg
	rm -rf $(BUILDDIR)/*.log $(BUILDDIR)/*.out $(BUILDDIR)/*.toc
	rm -rf $(BUILDDIR)/*.lof $(BUILDDIR)/*.lot
	rm -rf __pycache__ */__pycache__

# Clean everything (including generated data and figures)
clean-all: clean
	@echo "Cleaning all generated files..."
	rm -rf $(DATADIR)/*.csv
	rm -rf $(FIGUREDIR)/*.png
	rm -rf $(BUILDDIR)/$(MAIN).pdf

# Install Python dependencies
install:
	@echo "Installing Python dependencies..."
	pip install -r requirements.txt

# Run tests
test:
	@echo "Running tests..."
	python -m pytest tests/ -v

# Create distribution archive
dist: all
	@echo "Creating distribution archive..."
	@mkdir -p dist
	zip -r dist/quantum-ontology-light-$(shell date +%Y%m%d).zip \
		paper/ code/ data/ figures/ \
		README.md requirements.txt Makefile LICENSE \
		-x "*.pyc" "*.aux" "*.log"

# Open the PDF (MacOS)
open:
	open $(BUILDDIR)/$(MAIN).pdf

# Open the PDF (Linux)
open-linux:
	xdg-open $(BUILDDIR)/$(MAIN).pdf

# Help message
help:
	@echo "Available commands:"
	@echo "  make all        - Generate paper and figures (default)"
	@echo "  make paper      - Compile LaTeX paper"
	@echo "  make figures    - Generate all figures"
	@echo "  make data       - Generate simulation data"
	@echo "  make install    - Install Python dependencies"
	@echo "  make clean      - Remove build files"
	@echo "  make clean-all  - Remove all generated files"
	@echo "  make test       - Run tests"
	@echo "  make dist       - Create distribution archive"
	@echo "  make open       - Open PDF (MacOS)"
	@echo "  make open-linux - Open PDF (Linux)"
	@echo "  make help       - Show this help message"

.PHONY: all paper figures data clean clean-all install test dist open open-linux help