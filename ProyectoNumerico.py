import numpy as np
import matplotlib.pyplot as plt
vo = float(input("Ingrese velocidad inicial(V0) en m/s: "))
ang = float(input("Ingrese angulo theta(0) en grados sexagesimales: "))
g = 9.8
rad = ang*np.pi/180 #pasamos de angulo sexagesimal a radianes
#1.a
rango = (vo**2)*np.sin(2*rad)/g #hasta donde llega la grafica en el eje x
x = np.linspace(0, rango, 500) #creamos 500 valores de x entre 0 y rango
y = x*(np.tan(rad)-((g*x)/(2*(vo*np.cos(rad))**2))) #calcula y con respecto a x: y(x)
#1.b
dt = 0.001
xe = 0
ye = 0
vx = vo*np.cos(rad)
vy = vo*np.sin(rad)
listax = [xe]
listay = [ye]
while ye >= 0:
    xev = xe
    yev = ye
    vyv = vy
    vy = vyv - g*dt
    xe = xev + vx*dt
    ye = yev + vy*dt
    listax.append(xe)
    listay.append(ye)

plt.plot(x, y)
plt.plot(listax, listay)
plt.show()
