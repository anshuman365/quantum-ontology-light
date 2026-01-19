"""
Quantum Simulations for "The Quantum Ontology of Light" Paper
Author: Anshuman Singh
Date: 2026-01-16
Repository: https://github.com/anshuman365/quantum-ontology-light

This module contains comprehensive quantum optics simulations:
1. Double-slit interference patterns
2. Hong-Ou-Mandel dip calculations
3. Photon statistics for various states
4. Vacuum fluctuations and Casimir effect
5. Quantum eraser simulations
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import special, integrate
from typing import Tuple, List
import pandas as pd

class QuantumLightSimulations:
    """Main class for quantum light simulations"""
    
    def __init__(self):
        # Fundamental constants
        self.h = 6.62607015e-34  # Planck's constant
        self.hbar = self.h / (2 * np.pi)
        self.c = 299792458  # Speed of light
        self.epsilon_0 = 8.854187817e-12  # Vacuum permittivity
        self.mu_0 = 4 * np.pi * 1e-7  # Vacuum permeability
        
    # ================== DOUBLE-SLIT INTERFERENCE ==================
    
    def double_slit_pattern(self, wavelength=632e-9, slit_separation=1e-3,
                           screen_distance=1.0, slit_width=0.1e-3,
                           points=1000) -> Tuple[np.ndarray, np.ndarray]:
        """
        Calculate double-slit interference pattern with finite slit width.
        
        Parameters:
        -----------
        wavelength : float
            Light wavelength in meters
        slit_separation : float
            Distance between slit centers in meters
        screen_distance : float
            Distance from slits to screen in meters
        slit_width : float
            Width of each slit in meters
        points : int
            Number of points on screen
            
        Returns:
        --------
        x : np.ndarray
            Screen positions (meters)
        intensity : np.ndarray
            Normalized intensity pattern
        """
        x = np.linspace(-0.01, 0.01, points)  # Screen positions
        k = 2 * np.pi / wavelength
        
        # Single slit diffraction pattern
        beta = (np.pi * slit_width * x) / (wavelength * screen_distance)
        single_slit = (np.sin(beta) / beta)**2
        single_slit[np.isnan(single_slit)] = 1
        
        # Double slit interference
        alpha = (np.pi * slit_separation * x) / (wavelength * screen_distance)
        interference = np.cos(alpha)**2
        
        # Combined pattern
        intensity = single_slit * interference
        
        return x, intensity / intensity.max()
    
    # ================== HONG-OU-MANDEL EFFECT ==================
    
    def hom_dip(self, coherence_time=1e-12, max_tau=5e-12,
               points=500) -> Tuple[np.ndarray, np.ndarray]:
        """
        Calculate Hong-Ou-Mandel dip for indistinguishable photons.
        
        Parameters:
        -----------
        coherence_time : float
            Photon coherence time in seconds
        max_tau : float
            Maximum time delay in seconds
        points : int
            Number of points
            
        Returns:
        --------
        tau : np.ndarray
            Time delays
        coincidence_prob : np.ndarray
            Coincidence probability
        """
        tau = np.linspace(-max_tau, max_tau, points)
        
        # Gaussian wavepacket overlap
        overlap = np.exp(-(tau/coherence_time)**2)
        coincidence_prob = 0.5 * (1 - overlap)
        
        return tau, coincidence_prob
    
    # ================== PHOTON STATISTICS ==================
    
    def photon_statistics(self, mean_n=5, max_n=20) -> dict:
        """
        Calculate photon number distributions for different states.
        
        Parameters:
        -----------
        mean_n : float
            Mean photon number
        max_n : int
            Maximum photon number to calculate
            
        Returns:
        --------
        dict: Dictionary containing distributions
        """
        n = np.arange(0, max_n + 1)
        
        # Coherent state (Poisson)
        poisson = (mean_n**n * np.exp(-mean_n)) / special.factorial(n)
        
        # Thermal state (Bose-Einstein)
        thermal = (mean_n**n) / ((1 + mean_n)**(n + 1))
        
        # Squeezed vacuum (for reference)
        # Simplified approximation
        r = 0.5  # Squeezing parameter
        squeezed = np.zeros_like(n, dtype=float)
        for i, n_val in enumerate(n):
            if n_val % 2 == 0:  # Only even photon numbers
                squeezed[i] = (np.tanh(r)**(n_val) / 
                             np.cosh(r) * np.sqrt(special.factorial(n_val)) /
                             (2**(n_val/2) * special.factorial(n_val//2))**2)
        
        return {
            'n': n,
            'coherent': poisson,
            'thermal': thermal,
            'squeezed_vacuum': squeezed
        }
    
    # ================== SECOND-ORDER CORRELATION ==================
    
    def g2_function(self, state_type='coherent', mean_n=5, 
                   tau_max=5e-9, points=200) -> Tuple[np.ndarray, np.ndarray]:
        """
        Calculate second-order correlation function g^(2)(τ).
        
        Parameters:
        -----------
        state_type : str
            Type of state: 'coherent', 'thermal', 'single_photon'
        mean_n : float
            Mean photon number
        tau_max : float
            Maximum time delay
        points : int
            Number of points
            
        Returns:
        --------
        tau : np.ndarray
            Time delays
        g2 : np.ndarray
            Second-order correlation function
        """
        tau = np.linspace(0, tau_max, points)
        
        if state_type == 'coherent':
            g2 = np.ones_like(tau)  # Coherent state: g^(2)(0) = 1
            
        elif state_type == 'thermal':
            # Thermal state: g^(2)(τ) = 1 + |g^(1)(τ)|^2
            coherence_time = 1e-9
            g1 = np.exp(-np.abs(tau)/coherence_time)
            g2 = 1 + g1**2
            
        elif state_type == 'single_photon':
            # Single photon: g^(2)(0) = 0
            g2 = np.zeros_like(tau)
            g2[tau > 0] = 1  # For τ > 0, approaches 1
            
        else:
            raise ValueError(f"Unknown state type: {state_type}")
        
        return tau, g2
    
    # ================== CASIMIR EFFECT ==================
    
    def casimir_force(self, plate_separation=1e-6, area=1e-4,
                     max_mode=1000) -> Tuple[np.ndarray, np.ndarray]:
        """
        Calculate Casimir force between parallel plates.
        
        Parameters:
        -----------
        plate_separation : float
            Distance between plates in meters
        area : float
            Plate area in m^2
        max_mode : int
            Maximum mode number to include
            
        Returns:
        --------
        d : np.ndarray
            Plate separations
        force : np.ndarray
            Casimir force in Newtons
        """
        d = np.logspace(-9, -6, 50)  # 1nm to 1μm
        
        # Casimir force formula: F = -(π^2 ħ c A) / (240 d^4)
        force = - (np.pi**2 * self.hbar * self.c * area) / (240 * d**4)
        
        return d, force
    
    # ================== QUANTUM ERASER ==================
    
    def quantum_eraser_pattern(self, which_path_info=0.5, points=500):
        """
        Simulate quantum eraser interference pattern recovery.
        
        Parameters:
        -----------
        which_path_info : float
            Degree of which-path information (0 to 1)
            0 = no which-path info (full interference)
            1 = full which-path info (no interference)
        points : int
            Number of screen points
            
        Returns:
        --------
        x : np.ndarray
            Screen positions
        pattern_with : np.ndarray
            Pattern with which-path info
        pattern_without : np.ndarray
            Pattern without which-path info
        """
        x = np.linspace(-0.01, 0.01, points)
        wavelength = 632e-9
        slit_separation = 1e-3
        screen_distance = 1.0
        
        k = 2 * np.pi / wavelength
        r1 = np.sqrt((x - slit_separation/2)**2 + screen_distance**2)
        r2 = np.sqrt((x + slit_separation/2)**2 + screen_distance**2)
        
        # Full interference pattern (no which-path info)
        pattern_without = np.cos(k * (r1 - r2))**2
        
        # Pattern with which-path info (reduced visibility)
        visibility = 1 - which_path_info
        pattern_with = 0.5 + 0.5 * visibility * np.cos(k * (r1 - r2))
        
        return x, pattern_with, pattern_without
    
    # ================== VACUUM FLUCTUATIONS ==================
    
    def vacuum_fluctuations(self, frequency=1e15, bandwidth=1e13, points=100):
        """
        Calculate vacuum fluctuation energy density.
        
        Parameters:
        -----------
        frequency : float
            Central frequency
        bandwidth : float
            Frequency bandwidth
        points : int
            Number of frequency points
            
        Returns:
        --------
        omega : np.ndarray
            Angular frequencies
        energy_density : np.ndarray
            Vacuum energy density per mode
        """
        omega = np.linspace(frequency - bandwidth/2, 
                           frequency + bandwidth/2, points) * 2 * np.pi
        
        # Zero-point energy: E = ħω/2 per mode
        energy_density = 0.5 * self.hbar * omega
        
        return omega, energy_density

# ================== UTILITY FUNCTIONS ==================

def save_all_data(simulator: QuantumLightSimulations, output_dir='data'):
    """
    Generate and save all simulation data.
    
    Parameters:
    -----------
    simulator : QuantumLightSimulations
        Instance of simulator class
    output_dir : str
        Directory to save data files
    """
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Double-slit data
    x, intensity = simulator.double_slit_pattern()
    df_double = pd.DataFrame({'x_position': x, 'intensity': intensity})
    df_double.to_csv(f'{output_dir}/double_slit_data.csv', index=False)
    
    # 2. HOM dip data
    tau, coincidence = simulator.hom_dip()
    df_hom = pd.DataFrame({'time_delay': tau, 'coincidence_prob': coincidence})
    df_hom.to_csv(f'{output_dir}/hom_dip_data.csv', index=False)
    
    # 3. Photon statistics
    stats = simulator.photon_statistics()
    df_stats = pd.DataFrame(stats)
    df_stats.to_csv(f'{output_dir}/photon_statistics.csv', index=False)
    
    # 4. Casimir force
    d, force = simulator.casimir_force()
    df_casimir = pd.DataFrame({'plate_separation': d, 'force': force})
    df_casimir.to_csv(f'{output_dir}/casimir_force.csv', index=False)
    
    print(f"All data saved to '{output_dir}/' directory")

# ================== MAIN EXECUTION ==================

if __name__ == "__main__":
    print("Quantum Light Simulations v1.0")
    print("==============================")
    
    # Create simulator instance
    sim = QuantumLightSimulations()
    
    # Generate and save data
    save_all_data(sim)
    
    print("\nSimulations completed successfully!")
    print("Available methods:")
    print("1. double_slit_pattern() - Double-slit interference")
    print("2. hom_dip() - Hong-Ou-Mandel effect")
    print("3. photon_statistics() - Photon number distributions")
    print("4. g2_function() - Second-order correlation")
    print("5. casimir_force() - Casimir effect")
    print("6. quantum_eraser_pattern() - Quantum eraser")
    print("7. vacuum_fluctuations() - Vacuum fluctuations")