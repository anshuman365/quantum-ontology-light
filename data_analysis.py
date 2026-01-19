"""
Data Analysis and Visualization for Quantum Optics Simulations
Author: Anshuman Singh
Date: 2026-01-16
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import rcParams
import seaborn as sns
from scipy import optimize, stats
import warnings
warnings.filterwarnings('ignore')

# Set plot style for publication quality
plt.style.use('seaborn-v0_8-paper')
rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman'],
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'legend.fontsize': 10,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.figsize': (8, 6),
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.1
})

class QuantumDataAnalyzer:
    """Analyze and visualize quantum optics data"""
    
    def __init__(self, data_dir='data'):
        self.data_dir = data_dir
        
    def load_all_data(self):
        """Load all simulation data"""
        try:
            self.double_slit = pd.read_csv(f'{self.data_dir}/double_slit_data.csv')
            self.hom_dip = pd.read_csv(f'{self.data_dir}/hom_dip_data.csv')
            self.photon_stats = pd.read_csv(f'{self.data_dir}/photon_statistics.csv')
            self.casimir = pd.read_csv(f'{self.data_dir}/casimir_force.csv')
            print("All data loaded successfully!")
        except FileNotFoundError as e:
            print(f"Error loading data: {e}")
            print("Please run quantum_simulations.py first to generate data.")
    
    # ================== FIGURE 1: DOUBLE-SLIT ==================
    
    def plot_double_slit(self, save_path='figures/double_slit.png'):
        """Plot double-slit interference pattern"""
        fig, ax = plt.subplots(1, 2, figsize=(12, 5))
        
        # Left: Pattern
        ax[0].plot(self.double_slit['x_position']*1000, 
                  self.double_slit['intensity'], 
                  'b-', linewidth=2, label='Interference')
        ax[0].set_xlabel('Screen Position (mm)')
        ax[0].set_ylabel('Normalized Intensity')
        ax[0].set_title('Double-Slit Interference Pattern')
        ax[0].grid(True, alpha=0.3)
        ax[0].legend()
        
        # Right: Fourier transform
        intensity = self.double_slit['intensity'].values
        x = self.double_slit['x_position'].values
        fft_result = np.fft.fft(intensity)
        freqs = np.fft.fftfreq(len(x), x[1]-x[0])
        
        # Plot positive frequencies only
        positive_freqs = freqs > 0
        ax[1].plot(freqs[positive_freqs]*1e-3, 
                  np.abs(fft_result[positive_freqs]), 
                  'r-', linewidth=2)
        ax[1].set_xlabel('Spatial Frequency (mm$^{-1}$)')
        ax[1].set_ylabel('FFT Magnitude')
        ax[1].set_title('Fourier Analysis')
        ax[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300)
        plt.show()
        print(f"Figure saved: {save_path}")
    
    # ================== FIGURE 2: HOM DIP ==================
    
    def plot_hom_dip(self, save_path='figures/hom_dip.png'):
        """Plot Hong-Ou-Mandel dip"""
        fig, ax = plt.subplots(figsize=(8, 6))
        
        tau_ps = self.hom_dip['time_delay'] * 1e12  # Convert to picoseconds
        
        ax.plot(tau_ps, self.hom_dip['coincidence_prob'], 
               'b-', linewidth=3, label='Theory')
        
        # Add experimental points with error bars
        np.random.seed(42)  # For reproducibility
        n_points = 20
        sample_indices = np.linspace(0, len(tau_ps)-1, n_points, dtype=int)
        sample_tau = tau_ps[sample_indices]
        sample_prob = self.hom_dip['coincidence_prob'].values[sample_indices]
        
        # Add simulated experimental noise
        noise = np.random.normal(0, 0.02, n_points)
        sample_prob_noisy = sample_prob + noise
        sample_prob_noisy = np.clip(sample_prob_noisy, 0, 0.5)
        
        ax.errorbar(sample_tau, sample_prob_noisy, 
                   yerr=0.03, fmt='ro', 
                   capsize=5, label='Simulated Data', 
                   markersize=8)
        
        # Fit Gaussian to extract coherence time
        def gaussian(x, A, mu, sigma, offset):
            return A * np.exp(-(x - mu)**2 / (2 * sigma**2)) + offset
        
        try:
            popt, _ = optimize.curve_fit(gaussian, tau_ps, 
                                        self.hom_dip['coincidence_prob'],
                                        p0=[0.5, 0, 2, 0])
            ax.plot(tau_ps, gaussian(tau_ps, *popt), 
                   'g--', linewidth=2, 
                   label=f'Gaussian Fit\nσ = {abs(popt[2]):.2f} ps')
        except:
            pass
        
        ax.set_xlabel('Time Delay τ (ps)')
        ax.set_ylabel('Coincidence Probability')
        ax.set_title('Hong-Ou-Mandel Dip')
        ax.grid(True, alpha=0.3)
        ax.legend()
        ax.set_ylim(0, 0.55)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300)
        plt.show()
        print(f"Figure saved: {save_path}")
    
    # ================== FIGURE 3: PHOTON STATISTICS ==================
    
    def plot_photon_statistics(self, save_path='figures/photon_statistics.png'):
        """Plot photon number distributions"""
        fig, ax = plt.subplots(2, 2, figsize=(12, 10))
        
        n = self.photon_stats['n'].values
        coherent = self.photon_stats['coherent'].values
        thermal = self.photon_stats['thermal'].values
        squeezed = self.photon_stats['squeezed_vacuum'].values
        
        # Top-left: Coherent state
        ax[0,0].bar(n, coherent, alpha=0.7, color='blue', label='Coherent')
        ax[0,0].set_xlabel('Photon Number n')
        ax[0,0].set_ylabel('Probability P(n)')
        ax[0,0].set_title('Coherent State (Poissonian)')
        ax[0,0].legend()
        ax[0,0].grid(True, alpha=0.3)
        
        # Top-right: Thermal state
        ax[0,1].bar(n, thermal, alpha=0.7, color='red', label='Thermal')
        ax[0,1].set_xlabel('Photon Number n')
        ax[0,1].set_ylabel('Probability P(n)')
        ax[0,1].set_title('Thermal State (Bose-Einstein)')
        ax[0,1].legend()
        ax[0,1].grid(True, alpha=0.3)
        
        # Bottom-left: Squeezed vacuum
        ax[1,0].bar(n, squeezed, alpha=0.7, color='green', label='Squeezed Vacuum')
        ax[1,0].set_xlabel('Photon Number n')
        ax[1,0].set_ylabel('Probability P(n)')
        ax[1,0].set_title('Squeezed Vacuum State')
        ax[1,0].legend()
        ax[1,0].grid(True, alpha=0.3)
        
        # Bottom-right: Comparison
        ax[1,1].plot(n, coherent, 'b-', linewidth=2, label='Coherent')
        ax[1,1].plot(n, thermal, 'r--', linewidth=2, label='Thermal')
        ax[1,1].plot(n, squeezed, 'g-.', linewidth=2, label='Squeezed')
        ax[1,1].set_xlabel('Photon Number n')
        ax[1,1].set_ylabel('Probability P(n)')
        ax[1,1].set_title('Comparison of Photon Statistics')
        ax[1,1].legend()
        ax[1,1].grid(True, alpha=0.3)
        ax[1,1].set_yscale('log')
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300)
        plt.show()
        print(f"Figure saved: {save_path}")
    
    # ================== FIGURE 4: CASIMIR EFFECT ==================
    
    def plot_casimir_effect(self, save_path='figures/casimir_effect.png'):
        """Plot Casimir force"""
        fig, ax = plt.subplots(1, 2, figsize=(12, 5))
        
        d_nm = self.casimir['plate_separation'] * 1e9  # Convert to nm
        force_nN = self.casimir['force'] * 1e9  # Convert to nN
        
        # Left: Linear scale
        ax[0].loglog(d_nm, -force_nN, 'b-', linewidth=3)
        ax[0].set_xlabel('Plate Separation (nm)')
        ax[0].set_ylabel('Casimir Force (nN)')
        ax[0].set_title('Casimir Force vs. Separation')
        ax[0].grid(True, alpha=0.3, which='both')
        ax[0].annotate('F ∝ 1/d$^4$', xy=(100, 10), 
                      xytext=(200, 1),
                      arrowprops=dict(arrowstyle='->', color='red'),
                      fontsize=12, color='red')
        
        # Right: Power law verification
        log_d = np.log10(d_nm)
        log_F = np.log10(-force_nN)
        
        # Linear fit to verify power law
        slope, intercept, r_value, _, _ = stats.linregress(log_d, log_F)
        
        ax[1].plot(log_d, log_F, 'bo', label='Data', markersize=8)
        ax[1].plot(log_d, slope*log_d + intercept, 
                  'r--', linewidth=2, 
                  label=f'Fit: slope = {slope:.2f}\nR² = {r_value**2:.4f}')
        ax[1].set_xlabel('log₁₀(Separation / nm)')
        ax[1].set_ylabel('log₁₀(Force / nN)')
        ax[1].set_title('Power Law Verification')
        ax[1].legend()
        ax[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300)
        plt.show()
        print(f"Figure saved: {save_path}")
        print(f"Power law exponent: {slope:.4f} (theoretical: -4.0000)")
    
    # ================== FIGURE 5: COMPOSITE FIGURE ==================
    
    def create_composite_figure(self, save_path='figures/composite_figure.png'):
        """Create a composite figure with all key results"""
        fig = plt.figure(figsize=(16, 12))
        
        # Create subplot grid
        gs = fig.add_gridspec(3, 3)
        
        # 1. Double-slit (top-left)
        ax1 = fig.add_subplot(gs[0, 0])
        ax1.plot(self.double_slit['x_position']*1000, 
                self.double_slit['intensity'], 'b-', linewidth=2)
        ax1.set_xlabel('Position (mm)')
        ax1.set_ylabel('Intensity')
        ax1.set_title('(a) Double-Slit Interference')
        ax1.grid(True, alpha=0.3)
        
        # 2. HOM dip (top-middle)
        ax2 = fig.add_subplot(gs[0, 1])
        tau_ps = self.hom_dip['time_delay'] * 1e12
        ax2.plot(tau_ps, self.hom_dip['coincidence_prob'], 
                'r-', linewidth=2)
        ax2.set_xlabel('Time Delay (ps)')
        ax2.set_ylabel('Coincidence Prob.')
        ax2.set_title('(b) Hong-Ou-Mandel Dip')
        ax2.grid(True, alpha=0.3)
        
        # 3. Photon statistics (top-right)
        ax3 = fig.add_subplot(gs[0, 2])
        n = self.photon_stats['n'].values[:15]
        coherent = self.photon_stats['coherent'].values[:15]
        thermal = self.photon_stats['thermal'].values[:15]
        ax3.bar(n - 0.2, coherent, width=0.4, alpha=0.7, label='Coherent')
        ax3.bar(n + 0.2, thermal, width=0.4, alpha=0.7, label='Thermal')
        ax3.set_xlabel('Photon Number n')
        ax3.set_ylabel('Probability')
        ax3.set_title('(c) Photon Statistics')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # 4. Casimir effect (middle-left)
        ax4 = fig.add_subplot(gs[1, 0])
        d_nm = self.casimir['plate_separation'] * 1e9
        force_nN = self.casimir['force'] * 1e9
        ax4.loglog(d_nm, -force_nN, 'g-', linewidth=2)
        ax4.set_xlabel('Separation (nm)')
        ax4.set_ylabel('Force (nN)')
        ax4.set_title('(d) Casimir Force')
        ax4.grid(True, alpha=0.3)
        
        # 5. Vacuum fluctuations (middle-middle)
        ax5 = fig.add_subplot(gs[1, 1])
        # Generate vacuum fluctuations data
        hbar = 1.0545718e-34
        omega = np.linspace(1e14, 1e16, 100) * 2 * np.pi
        energy = 0.5 * hbar * omega
        ax5.loglog(omega/(2*np.pi), energy, 'purple', linewidth=2)
        ax5.set_xlabel('Frequency (Hz)')
        ax5.set_ylabel('Zero-point Energy (J)')
        ax5.set_title('(e) Vacuum Fluctuations')
        ax5.grid(True, alpha=0.3)
        
        # 6. Quantum eraser (middle-right)
        ax6 = fig.add_subplot(gs[1, 2])
        x = np.linspace(-0.01, 0.01, 500)
        wavelength = 632e-9
        k = 2 * np.pi / wavelength
        slit_sep = 1e-3
        screen_dist = 1.0
        r1 = np.sqrt((x - slit_sep/2)**2 + screen_dist**2)
        r2 = np.sqrt((x + slit_sep/2)**2 + screen_dist**2)
        pattern = np.cos(k * (r1 - r2))**2
        ax6.plot(x*1000, pattern, 'orange', linewidth=2)
        ax6.set_xlabel('Position (mm)')
        ax6.set_ylabel('Intensity')
        ax6.set_title('(f) Quantum Eraser Pattern')
        ax6.grid(True, alpha=0.3)
        
        # 7. Text box with conclusions (bottom row)
        ax7 = fig.add_subplot(gs[2, :])
        ax7.axis('off')
        conclusions = """
        Key Results from Quantum Optics Simulations:
        
        1. Wave-Particle Duality: Double-slit interference demonstrates wave-like behavior
        2. Particle Nature: HOM dip shows photon indistinguishability and particle-like behavior
        3. Quantum Statistics: Different light sources exhibit distinct photon number distributions
        4. Vacuum Effects: Casimir force arises from zero-point energy of vacuum fluctuations
        5. Quantum Eraser: Which-path information controls interference pattern visibility
        
        These simulations confirm that QED provides a complete, paradox-free description of light,
        with wave and particle aspects emerging as complementary experimental manifestations.
        """
        ax7.text(0.05, 0.95, conclusions, 
                fontsize=11, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300)
        plt.show()
        print(f"Composite figure saved: {save_path}")
    
    # ================== STATISTICAL ANALYSIS ==================
    
    def statistical_analysis(self):
        """Perform statistical analysis on the data"""
        print("\n" + "="*50)
        print("STATISTICAL ANALYSIS")
        print("="*50)
        
        # 1. Double-slit statistics
        intensity = self.double_slit['intensity']
        print(f"\n1. Double-Slit Pattern:")
        print(f"   Mean intensity: {intensity.mean():.4f}")
        print(f"   Standard deviation: {intensity.std():.4f}")
        print(f"   Visibility: {(intensity.max() - intensity.min()) / (intensity.max() + intensity.min()):.4f}")
        
        # 2. HOM dip statistics
        coincidence = self.hom_dip['coincidence_prob']
        min_coincidence = coincidence.min()
        max_coincidence = coincidence.max()
        print(f"\n2. HOM Dip:")
        print(f"   Minimum coincidence: {min_coincidence:.4f} (theoretical: 0)")
        print(f"   Dip visibility: {(max_coincidence - min_coincidence)/max_coincidence:.4f}")
        
        # 3. Photon statistics
        coherent = self.photon_stats['coherent'].dropna()
        thermal = self.photon_stats['thermal'].dropna()
        print(f"\n3. Photon Statistics:")
        print(f"   Coherent state mean: {np.sum(coherent.index.values * coherent):.4f}")
        print(f"   Thermal state mean: {np.sum(thermal.index.values * thermal):.4f}")
        print(f"   Coherent state variance: {np.sum((coherent.index.values**2) * coherent) - np.sum(coherent.index.values * coherent)**2:.4f}")
        print(f"   Thermal state variance: {np.sum((thermal.index.values**2) * thermal) - np.sum(thermal.index.values * thermal)**2:.4f}")
        
        # 4. Casimir force power law
        log_d = np.log10(self.casimir['plate_separation'].values)
        log_F = np.log10(-self.casimir['force'].values)
        slope, intercept, r_value, _, _ = stats.linregress(log_d, log_F)
        print(f"\n4. Casimir Force Power Law:")
        print(f"   Exponent: {slope:.4f} (theoretical: -4.0000)")
        print(f"   R² value: {r_value**2:.6f}")
        print(f"   Standard error: {np.sqrt(1 - r_value**2):.6f}")

# ================== MAIN EXECUTION ==================

def main():
    """Main analysis function"""
    print("Quantum Optics Data Analysis")
    print("="*50)
    
    # Create analyzer instance
    analyzer = QuantumDataAnalyzer()
    
    # Load data
    analyzer.load_all_data()
    
    # Create figures directory
    import os
    os.makedirs('figures', exist_ok=True)
    
    # Generate all figures
    analyzer.plot_double_slit()
    analyzer.plot_hom_dip()
    analyzer.plot_photon_statistics()
    analyzer.plot_casimir_effect()
    analyzer.create_composite_figure()
    
    # Perform statistical analysis
    analyzer.statistical_analysis()
    
    print("\n" + "="*50)
    print("ANALYSIS COMPLETE")
    print("="*50)
    print("All figures saved to 'figures/' directory")
    print("Statistical analysis printed above")

if __name__ == "__main__":
    main()