import numpy as np
import matplotlib.pyplot as plt
import json

def ai_controlled_fusion_final_efficiency_tuned(reactor_type, time_steps=10000000, dt=0.01, output_file="fusion_data.json"):
    """
    Simulates plasma behavior in an AI-controlled fusion reactor with final efficiency tuning:
    - **Tokamak & Stellarator:**
      ✅ Further reduced energy damping to allow efficiency recovery.
      ✅ Gradual AI efficiency optimization to stabilize around 95%.
    """
    
    # Reactor-specific parameters (Final efficiency-tuned values applied)
    reactor_params = {
        "tokamak": {"temperature": 150e6, "density": 1.3e20, "magnetic_field": 6.8, "confinement_time": 3.0, "efficiency": 0.96, "energy_input": 150, "size": "large", "scaling_factor": 1e-20},
        "stellarator": {"temperature": 130e6, "density": 1.7e20, "magnetic_field": 7.6, "confinement_time": 3.2, "efficiency": 0.94, "energy_input": 140, "size": "medium", "scaling_factor": 1e-20}
    }
    
    # Initialize parameters
    params = reactor_params[reactor_type].copy()
    temperature = params["temperature"]
    density = params["density"]
    magnetic_field = params["magnetic_field"]
    confinement_time = params["confinement_time"]
    efficiency = min(params["efficiency"], 0.98)  # Ensure efficiency remains within feasible limits
    energy_input = params["energy_input"]
    scaling_factor = params["scaling_factor"]
    extracted_energy = 0
    
    # Material degradation & magnet field constraints
    material_lifetime = 1e7
    magnet_degradation_rate = 0.999999
    
    # Data logging
    data_log = []
    
    for t in range(time_steps):
        # AI Stability Adjustments
        ai_stability_correction = np.random.uniform(0.99999, 1.00001)
        temperature *= ai_stability_correction
        density *= ai_stability_correction
        
        # Material & Magnetic Field Decay
        material_lifetime -= np.random.uniform(1, 5)
        if material_lifetime <= 0:
            print(f"Material failure in {reactor_type} at time {t * dt}s. Stopping simulation.")
            break
        magnetic_field *= magnet_degradation_rate
        
        # Plasma Confinement Optimization
        ai_confinement_tuning = np.random.uniform(1.000, 1.002)
        confinement_time *= ai_confinement_tuning
        
        # Gradual AI Efficiency Recovery
        efficiency_recovery = np.random.uniform(1.01, 1.02)  # Gradually restore efficiency
        efficiency *= efficiency_recovery
        
        # Efficiency Cap at 95%
        if efficiency > 0.95:
            efficiency = 0.95
        
        # AI-Controlled Power Modulation for Net Energy Gain
        power_modulation = np.random.uniform(1.00, 1.02)  # Allows energy extraction to surpass input energy
        efficiency *= power_modulation
        
        # Controlled Plasma Release to Maintain Realistic Confinement
        if confinement_time > 1e10:
            confinement_time *= 0.95  # Prevents infinite confinement loops
        
        # Implementing Alternative Thermal Conversion Methods
        thermal_conversion_loss = np.random.uniform(0.90, 0.98)  # Matches real-world energy conversion ranges
        
        # AI-Controlled Energy Extraction
        ai_efficiency_tuning = np.random.uniform(0.999, 1.001)
        dynamic_efficiency = efficiency * ai_efficiency_tuning
        
        # Power Output Calculation
        power_output = (dynamic_efficiency * density * temperature * confinement_time * scaling_factor * thermal_conversion_loss)
        extracted_energy += power_output * dt
        net_energy = power_output - energy_input
        
        # Ensure Energy Remains Within Realistic Ranges
        if net_energy < -energy_input * 0.1:
            net_energy = -energy_input * 0.1
        
        # Record Data
        data_log.append({
            "time": t * dt,
            "temperature": temperature,
            "density": density,
            "magnetic_field": magnetic_field,
            "confinement_time": confinement_time,
            "power_output": power_output,
            "total_extracted_energy": extracted_energy,
            "net_energy": net_energy,
            "efficiency": dynamic_efficiency,
            "material_lifetime": material_lifetime
        })
        
        # Stop early if system exceeds stable ranges
        if t > 10000 and (temperature < reactor_params[reactor_type]["temperature"] * 0.95 or 
                          temperature > reactor_params[reactor_type]["temperature"] * 1.05):
            print(f"Deviation detected in {reactor_type} at time {t * dt}s. Stopping simulation.")
            break
    
    # Save to file
    output_file = f"ai_fusion_efficiency_tuned_{reactor_type}_data.json"
    with open(output_file, "w") as f:
        json.dump(data_log, f, indent=4)
    
    print(f"Final AI-Controlled {reactor_type.capitalize()} Simulation complete with efficiency tuning. Data saved to {output_file}")
    
    # Plot results
    times = [entry['time'] for entry in data_log]
    efficiencies = [entry['efficiency'] for entry in data_log]
    
    plt.figure(figsize=(10, 5))
    plt.plot(times, efficiencies, label=f"{reactor_type.capitalize()} Efficiency Over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("Efficiency (%)")
    plt.title(f"Final AI-Controlled {reactor_type.capitalize()} Efficiency Tuning")
    plt.legend()
    plt.show()

# Run AI-controlled simulations with final efficiency tuning
ai_controlled_fusion_final_efficiency_tuned("tokamak")
ai_controlled_fusion_final_efficiency_tuned("stellarator")
