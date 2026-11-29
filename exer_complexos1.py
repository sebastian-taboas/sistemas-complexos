import matplotlib.pyplot as plt
import numpy as np

T0 = 298.15
z = 630
g = 9.81
R = 287
gamma = 6.5*10**(-3)

P0 = (1 - gamma*z/T0)**(-g/(R*gamma))*95000 # en Pa

def exp(x):
    return P0 * np.exp(-x*g/(R*T0))
def gam(x):
    return P0 * (1 - gamma*x/T0)**(g/(R*gamma))
def rho(x):
    return (P0) * (1 - gamma*x/T0)**(g/(R*gamma) - 1)
def alturas(presion):
    return (T0/gamma) * (1 - (presion/P0)**(gamma*R/g))

x = np.linspace(0, 100000)


fig = plt.figure()


plt.plot(x,exp(x),'red')
plt.plot(x,gam(x),'green')

plt.plot(x,rho(x),'blue')


####### Ex. 6 Datos #######
P0 = 101325 # en Pa
T0 = 288

Z1 = alturas(100000); Z2 = alturas(50000) # está en m
delta_Z = (Z2 - Z1)/1000 # en km

####### Ex. 7 Datos #######
P0 = P0 + 800; P7 = gam(2000)
print('P(ej.7) =', P7)
P0 = P0 - 800
print('Z(ej.7) =', alturas(P7))
