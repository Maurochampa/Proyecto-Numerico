
#imports
import numpy as np
import matplotlib.pyplot as plt

#pedir datos

vo = float(input("Ingrese velocidad inicial(V0) en m/s: "))
ang = float(input("Ingrese angulo theta(0) en grados sexagesimales: "))
g = 9.8
rad = ang*np.pi/180 #pasamos de angulo sexagesimal a radianes

#grafica caso friccion del aire

def graficarEulerFriccion(dt, p, m, r, nombre): #funcion que grafica por metodo de Euler con un dt dado
    xe = 0 # posicion inicial en x
    ye = 0 # posicion inicial en y
    vx = vo*np.cos(rad) #velocidad inicial en x
    vy = vo*np.sin(rad) #velocidad inicial en y
    v = np.sqrt((vx**2)+(vy**2))
    r = r/100
    listax = []
    listay = []
    while ye >= 0:
        listax.append(xe)
        listay.append(ye)
        xe = xe + vx*dt #nueva posicion en x por intervalo dt
        ye = ye + vy*dt #nueva posicion en y por intervalo dt
        vx = vx -((p*np.pi*(r**2)*v*vx)/(m*2))*dt
        vy = vy -(((p*np.pi*(r**2)*v*vy)/(m*2))+g)*dt  #nueva velocidad correspondiente a el nuevo y para calcular el proximo y
        v = np.sqrt((vx**2)+(vy**2))
    plt.plot(listax, listay, label=f"Trayectoria usando el metodo de Euler con friccion de {nombre}({m}kg y radio de {r} centimetros)")

graficarEulerFriccion(0.001, 1.2,0.4, 11, "pelota tipica")
graficarEulerFriccion(0.001, 1.2,0.03, 1, "piedra esferica")

#armar la grafica

plt.xlabel("Distancia (m)")
plt.ylabel("Altura (m)")
plt.title("Trayectoria del proyectil")
plt.grid()
plt.legend()
plt.show()
