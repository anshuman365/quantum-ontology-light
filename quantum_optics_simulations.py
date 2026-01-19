"""
Quantum Optics Simulations for "The Quantum Ontology of Light"
Author: Anshuman Singh
Date: 2026-01-16
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate

class QuantumOpticsSimulator:
    """Simulate quantum optical phenomena"""
    
    def __init__(self):
        self.hbar = 1.0545718e-34  # Reduced Planck constant
        self.c = 299792458  # Speed of light
        
    def hong_ou_mandel_effect(self, delta_tau_max=5e-12, points=1000):
        """Simulate Hong-Ou-Mandel dip"""
        delta_tau = np.linspace(-delta_tau_max, delta_tau_max, points)
        coherence_time = 1e-12  # 1 ps coherence time
        
        # Probability of coincidence
        P_coincidence = 0.5 * (1 - np.exp(-(delta_tau/coherence_time)**2))
        
        return delta_tau, P_coincidence
    
    def photon_statistics(self, mean_photon_number=10, max_photons=30):
        """Calculate photon number distributions"""
        n = np.arange(0, max_photons + 1)
        
        # Poissonian (coherent state)
        poissonian = (mean_photon_number**n * np.exp(-mean_photon_number)) / np.math.factorial(n)
        
        # Bose-Einstein (thermal)
        bose_einstein = (mean_photon_number**n) / ((1 + mean_photon_number)**(n + 1))
        
        return n, poissonian, bose_einstein
    
    def double_slit_interference(self, wavelength=632e-9, slit_separation=1e-3, 
                                 screen_distance=1.0, screen_width=0.02):
        """Simulate double-slit interference pattern"""
        x = np.linspace(-screen_width/2, screen_width/2, 1000)
        k = 2 * np.pi / wavelength
        
        # Path differences
        r1 = np.sqrt((x - slit_separation/2)**2 + screen_distance**2)
        r2 = np.sqrt((x + slit_separation/2)**2 + screen_distance**2)
        
        # Intensity pattern
        intensity = np.cos(k * (r1 - r2))**2
        
        return x, intensity

# Example usage
if __name__ == "__main__":
    sim = QuantumOpticsSimulator()
    
    # Generate HOM dip data
    tau, P = sim.hong_ou_mandel_effect()
    np.savetxt('hom_dip_data.csv', np.column_stack([tau, P]), 
               delimiter=',', header='tau,P_coincidence')
    
    print("Quantum optics simulations completed!")
    print("Data saved to CSV files.")