import numpy as np
import json

def simulate_mobile_fusion_reactor_no_ai(time_steps=20000000, dt=0.01, test_condition="cost_optimized_runtime_test"):
    """
    Simulates cost-optimized durability, plasma stability, and energy output of a mobile fusion reactor
    without AI intervention, incorporating modular energy settings, enhanced material selection, and scalable manufacturing refinements.
    Now includes optimizations for commercial deployment.
    """
    
    # Reactor parameters (Cost-Optimized & Modular Design)
    reactor_params = {
        "temperature": 150e6,  # Plasma temperature in Kelvin
        "density": 1.5e20,  # Plasma density (particles per cubic meter)
        "magnetic_field": 7.5,  # Tesla (optimized for cost & efficiency balance)
        "confinement_time": 3.5,  # Improved plasma retention time
        "efficiency": 0.99,  # Maximized energy extraction efficiency
        "energy_input": 95,  # MW (slightly reduced for optimization)
        "cooling_capacity": 185,  # MW (Enhanced for reliability & modular settings)
        "reactor_size": [2.5, 2.5, 4.0],  # Further miniaturization for market deployment
        "material_durability": 1.0,  # Factor representing cost-optimized material durability
        "component_lifetime": {  # Individual component durability tracking
            "vacuum_chamber": 1.0,
            "magnetic_coils": 1.0,
            "plasma_containment": 1.0,
            "heat_exchangers": 1.0
        },
        "modular_power_output": [500, 750, 950]  # Adjustable MW settings for different use cases
    }
    
    # Introduce cost-effective material refinements & modular settings
    modular_scenarios = {
        "adjustable_power_mode": np.random.choice(reactor_params["modular_power_output"]),
        "low_cost_material_test": False,
        "scalability_test": False
    }
    
    # Initialize variables
    extracted_energy = 0
    temperature = reactor_params["temperature"]
    density = reactor_params["density"]
    magnetic_field = reactor_params["magnetic_field"]
    efficiency = reactor_params["efficiency"]
    cooling_capacity = reactor_params["cooling_capacity"]
    material_degradation = reactor_params["material_durability"]
    component_degradation = reactor_params["component_lifetime"].copy()
    
    # Simulation data storage
    data_log = []
    
    for t in range(time_steps):
        # Plasma fluctuations over long durations
        fluctuation_factor = np.random.uniform(0.99985, 1.00015)
        temperature *= fluctuation_factor
        density *= fluctuation_factor
        
        # Hybrid energy extraction with modular output optimization
        direct_conversion_factor = 1.24
        power_output = (efficiency * direct_conversion_factor * density * temperature * reactor_params["confinement_time"] * 1e-20)
        power_output = min(power_output, modular_scenarios["adjustable_power_mode"])  # Apply modular power cap
        extracted_energy += power_output * dt
        net_energy = power_output - reactor_params["energy_input"]
        
        # Cost-effective material degradation resistance per component
        if t % 100000 == 0:
            material_degradation *= 0.99998
            cooling_capacity *= 0.9999
            component_degradation["vacuum_chamber"] *= 0.99997
            component_degradation["magnetic_coils"] *= 0.99996
            component_degradation["plasma_containment"] *= 0.99994
            component_degradation["heat_exchangers"] *= 0.99993
        
        # Scalable Manufacturing & Cost Optimization Testing
        if t == int(time_steps * 0.50):
            modular_scenarios["low_cost_material_test"] = np.random.choice([True, False], p=[0.10, 0.90])
            modular_scenarios["scalability_test"] = np.random.choice([True, False], p=[0.15, 0.85])
        
        if modular_scenarios["low_cost_material_test"]:
            material_degradation *= 0.995  # Simulate slightly faster degradation with cheaper materials
            print(f"Low-cost material test triggered at {t * dt} seconds! Increasing degradation rate.")
            modular_scenarios["low_cost_material_test"] = False
        
        if modular_scenarios["scalability_test"]:
            reactor_params["reactor_size"] = [2.3, 2.3, 3.8]  # Further reduce reactor size for mass production
            print(f"Scalability test triggered at {t * dt} seconds! Adjusting reactor size for manufacturability.")
            modular_scenarios["scalability_test"] = False
        
        # Cooling & Stability Adjustments
        heat_dissipated = np.random.uniform(0.98, 1.09) * cooling_capacity
        if heat_dissipated < power_output:
            temperature *= 1.00025
        else:
            temperature *= 0.99975
        
        # Store data
        data_log.append({
            "time": t * dt,
            "temperature": temperature,
            "density": density,
            "magnetic_field": magnetic_field,
            "power_output": power_output,
            "total_extracted_energy": extracted_energy,
            "net_energy": net_energy,
            "cooling_efficiency": heat_dissipated / power_output if power_output > 0 else 1.0,
            "reactor_size": reactor_params["reactor_size"],
            "material_degradation": material_degradation,
            "component_degradation": component_degradation,
            "test_condition": test_condition,
            "modular_scenarios_triggered": modular_scenarios
        })
        
        # Stop early if plasma conditions become unstable or material integrity falls below 95%
        if temperature < 0.9 * reactor_params["temperature"] or temperature > 1.1 * reactor_params["temperature"]:
            print(f"Instability detected at {t * dt} seconds under {test_condition} conditions. Stopping simulation.")
            break
        if material_degradation < 0.95:
            print(f"Material degradation threshold reached at {t * dt} seconds. Stopping simulation.")
            break
        if any(value < 0.92 for value in component_degradation.values()):
            print(f"Critical component failure at {t * dt} seconds. Stopping simulation.")
            break
    
    # Save results
    output_file = f"mobile_fusion_simulation_no_ai_{test_condition}.json"
    with open(output_file, "w") as f:
        json.dump(data_log, f, indent=4)
    
    print(f"Cost-optimized runtime test complete with modular settings and material refinements. Results saved to {output_file}")

# Run the cost-optimized runtime test
simulate_mobile_fusion_reactor_no_ai()
