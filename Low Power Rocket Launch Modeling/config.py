import math

import numpy as np

### Given parameters ###

gravity= 9.81 #m/s^2
gravity_vec= np.array([0,0,-gravity])
mass_initial= 1.24738 +(194/1000) #kg of rocket + kg of propellant & its motor casing
fluid_density= 1.225 #kg/m^3
Co_eff_Drag= 0.4  # drag coefficient
radius_of_rocket= 2/39.37 # 2inch to m radius outer
## Cross sectional Area ##
Area_axial=math.pi*radius_of_rocket**2
length_of_rocket=56.4/39.37 #56.9 inch to meters
Area_normal=radius_of_rocket*2*length_of_rocket


mass_final= 1.24738 +(132.5/1000) #kg +kg of of motor casing
time_final= 2.0 #seconds
thrust_avg = 110.5 / time_final  #  N

### FOR ANGLES Follow RIGHT HAND RULE, +X out of the page, +Y to the right, +Z upwards. ###
launch_angle_phi= math.radians(90) #degrees to rads (z,y or z,x plane)
launch_angle_theta=math.radians(0) #degrees to rads (x,y plane)

### Wind Condition ###
wind = np.array([5.0, 0.0, 0.0])  # 5 m/s in +X direction