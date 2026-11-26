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
dt = 0.001 #intervalo de tiempo tomado en cuenta
xe = 0 # posicion inicial en x
ye = 0 # posicion inicial en y
vx = vo*np.cos(rad) #velocidad inicial en x, constante durante todo el recorrido ax=0
vy = vo*np.sin(rad) #velocidad inicial en y
listax = []
listay = [] 
while ye >= 0:
    listax.append(xe)
    listay.append(ye)
    xe = xe + vx*dt #nueva posicion en x por intervalo dt
    ye = ye + vy*dt #nueva posicion en y por intervalo dt
    vy = vy - g*dt #nueva velocidad correspondiente a el nuevo y para calcular el proximo y
    

plt.plot(x, y)
plt.plot(listax, listay)
plt.xlabel("Distancia (m)")
plt.ylabel("Altura (m)")
plt.title("Trayectoria del proyectil")
plt.grid()  
plt.plot()
plt.show()
