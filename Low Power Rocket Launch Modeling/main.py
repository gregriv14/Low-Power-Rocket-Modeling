import config
import physics

import math
import numpy as np
import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d import Axes3D


mass=config.mass_initial
position=[0,0,1] #x,y,z in m
velocity=[0,0,0]
acceleration=[0,0,0]
thrust=config.thrust_avg
time=0


acceleration_mag_array=[]
velocity_mag_array=[]
position_array=[]
time_array=[]



Rocket= physics.Rocket(mass,position,velocity,acceleration,thrust,time)
while Rocket.position[2] >= 0:
    acceleration_mag_array.append(np.linalg.norm(Rocket.acceleration))
    velocity_mag_array.append(np.linalg.norm(Rocket.velocity))

    position_array.append(Rocket.position.copy())

    time_array.append(Rocket.time)
    Rocket.update(0.1)


## Position Plot in 3D ###
fig1 = plt.figure()
ax1 = fig1.add_subplot(projection='3d')

pos_x = [p[0] for p in position_array]
pos_y = [p[1] for p in position_array]
pos_z = [p[2] for p in position_array]

Apogee=max(pos_z)
apogee_index= pos_z.index(Apogee)
Apogee_time=time_array[apogee_index]

ax1.plot(pos_x, pos_y, pos_z)
ax1.scatter(pos_x[apogee_index], pos_y[apogee_index], pos_z[apogee_index], color='red', s=50)
ax1.set_xlabel('X (m)')
ax1.set_ylabel('Y (m)')
ax1.set_zlabel('Z (m)')
ax1.set_title('3D Trajectory of Position')


fig, (ax2, ax3) = plt.subplots(2,1)

## Velocity Plot ###
ax2.plot(time_array, velocity_mag_array)
ax2.set_xlabel('Time (s)')
ax2.set_ylabel('Velocity Mag (m/s)')
ax2.set_title('Time vs Velocity (Magnitude)')

## Acceleration Plot ###
ax3.plot(time_array, acceleration_mag_array)
ax3.set_xlabel('Time (s)')
ax3.set_ylabel('Acceleration Mag (m/s)')
ax3.set_title('Time vs Acceleration (Magnitude)')

plt.tight_layout()
plt.show()


plt.show()