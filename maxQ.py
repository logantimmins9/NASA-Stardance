#MaxQ - Step 1: Calculate dynmaic pressure at max velocity

#Air density at sea level (kg/m^3)
air_density = 1.225

#My rockets max velocity - convert 349 mph to m/s
max_velocity_mph = 349 
velocity_mps = max_velocity_mph * 0.44704  # Conversion factor from mph to m/s

#Calculate dynamic pressure (Pa)
dynamic_pressure = 0.5 * air_density * velocity_mps**2  

#print so we can see the result
print("Dynamic Pressure (PA):", dynamic_pressure)
print("Velocity in m/s:", velocity_mps)