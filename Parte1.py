
#imports
import numpy as np
import matplotlib.pyplot as plt

#parte 1

#pedir datos

vo = float(input("Ingrese velocidad inicial(V0) en m/s: "))
ang = float(input("Ingrese angulo theta(0) en grados sexagesimales: "))
g = 9.8
rad = ang*np.pi/180 #pasamos de angulo sexagesimal a radianes

#trayectoria analitica

rango = (vo**2)*np.sin(2*rad)/g #hasta donde llega la grafica en el eje x
x = np.linspace(0, rango, 500) #creamos 500 valores de x entre 0 y rango
y = x*(np.tan(rad)-((g*x)/(2*(vo*np.cos(rad))**2))) #calcula y con respecto a x: y(x)
plt.plot(x, y, label="Trayectoria analítica")

#trayectoria con metodo de Euler

def graficarEuler(dt): #funcion que grafica por metodo de Euler con un dt dado
    xe = 0 # posicion inicial en x
    ye = 0 # posicion inicial en y
    vx = vo*np.cos(rad) #velocidad inicial en x, constante durante toda la trayectoria ax=0
    vy = vo*np.sin(rad) #velocidad inicial en y
    listax = []
    listay = [] 
    while ye >= 0:
        listax.append(xe)
        listay.append(ye)
        xe = xe + vx*dt #nueva posicion en x por intervalo dt
        ye = ye + vy*dt #nueva posicion en y por intervalo dt
        vy = vy - g*dt #nueva velocidad correspondiente a el nuevo y para calcular el proximo y
    plt.plot(listax, listay, label=f"Metodo de Euler con dt = {dt}.")

graficarEuler(0.001) #intervalo de tiempo tomado en cuenta (dt)
graficarEuler(0.2)

#armar la grafica

plt.xlabel("Distancia (m)")
plt.ylabel("Altura (m)")
plt.title("Trayectoria del proyectil")
plt.grid()  
plt.legend()
plt.show()
