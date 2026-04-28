import config
import math
import numpy as np

class Rocket:
    def __init__(self, mass,position, velocity,acceleration, thrust,time):
        self.mass=mass
        self.position = np.array(position, dtype=float)
        self.velocity = np.array(velocity, dtype=float)
        self.acceleration = np.array(acceleration, dtype=float)
        self.thrust = thrust
        self.time = time


    def update(self,dt):
        v_rel = self.velocity - config.wind
        v_mag = np.linalg.norm(v_rel)

        rocket_axis = np.array([
            math.cos(config.launch_angle_theta) * math.cos(config.launch_angle_phi),
            math.sin(config.launch_angle_theta) * math.cos(config.launch_angle_phi),
            math.sin(config.launch_angle_phi)
        ])
        if v_mag == 0:
            drag = np.zeros(3)
        else:
            angle_of_attack = np.arccos(np.dot(v_rel, rocket_axis) / (v_mag * 1))
            Area_eff = config.Area_axial * abs(math.cos(angle_of_attack)) + config.Area_normal * abs(math.sin(angle_of_attack))
            drag_total=0.5*config.fluid_density*v_mag**2*config.Co_eff_Drag*Area_eff
            drag = -drag_total * (v_rel / v_mag)

        if self.time <= config.time_final:
            self.thrust = config.thrust_avg
            self.mass = config.mass_initial - (config.mass_initial - config.mass_final) * (
                        self.time / config.time_final)
        else:
            self.thrust = 0
            self.mass = config.mass_final
        self.time += dt

        thrust_vec = np.array([
            self.thrust*math.cos(config.launch_angle_theta)*math.cos(config.launch_angle_phi),
            self.thrust * math.sin(config.launch_angle_theta)*math.cos(config.launch_angle_phi),
            self.thrust*math.sin(config.launch_angle_phi)
        ])

        self.acceleration = (thrust_vec + drag + config.gravity_vec) / self.mass
        self.velocity += self.acceleration * dt
        self.position += self.velocity * dt


