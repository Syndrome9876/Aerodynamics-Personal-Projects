import math as m
import numpy as np
import matplotlib.pyplot as plt
#  Inputs
L = 170  #  Lift for C_L_max,N
v = 65  #  Freestream velocity, ft/s
k = 1.48*(10**-5)  #  kinematic viscosity, m^2 /s
rho = 1.225  #  density of air, kg/m^3
theta = 70  #  bank angle
b = 5  #  span in feet
point = 2.5
def ft_to_m(x):
    x_converted = x*0.3048
    return x_converted


#  Conversions and base equations
v_con = ft_to_m(v)
b_con = ft_to_m(b)
point_con = ft_to_m(point)
theta_con = m.radians(theta)
n = 1/(m.cos(theta_con))
Gamma_0 = (4*L)/(rho*v_con*b_con*n)
b_range = b_con/2
b_range_plt = np.linspace(-b_range, b_range, 100)
def gamma(y):
    '''
    Input: y - a point on the span of the wing ranging from b/2 to -b/2

    return: Circulation at a given point on the wing
    '''
    if -b_range <= y <= b_range:
        gamma = Gamma_0 * m.sqrt(1 - ((2 * y) / b) ** 2)
    else:
        gamma = 0
    return gamma

def lift(y):
    lift = rho*v_con*gamma(y)
    return lift

print("The lift at", point_con, "m is", lift(point_con), "N.")

def lift_plt(y):
    lift_plot = np.zeros(len(b_range_plt))
    for i in range(len(b_range_plt)):
        lift_plot[i] = lift(y[i])
    return lift_plot


print(np.shape(b_range_plt))
print(np.shape(lift_plt(b_range_plt)))

#  plotting
plt.plot(b_range_plt, lift_plt(b_range_plt))
plt.xlim(-b_range, b_range)
plt.xlabel("Location on Wing (m)")
plt.ylabel("Lift (N)")
plt.title("Lift Force Along the Span of a Wing")
plt.show()
