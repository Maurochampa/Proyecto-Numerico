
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

# =====================================================================
# PARTE 2c - INICIO DEL CODIGO GENERADO POR IA (Claude, de Anthropic)
# Calcula el trabajo de la friccion del aire integrando con Euler
# y lo compara con la variacion de energia mecanica.
# =====================================================================

def trabajoFriccion(dt, p, m, r, nombre):
    r = r/100 # radio de cm a m
    A = np.pi*r**2 # area efectiva (m^2)
    ye = 0 # posicion inicial en y (x no hace falta para el trabajo ni la energia)
    vx = vo*np.cos(rad) # velocidad inicial en x
    vy = vo*np.sin(rad) # velocidad inicial en y
    W = 0 # trabajo acumulado de la friccion (J)
    while ye >= 0:
        v = np.sqrt(vx**2 + vy**2) # rapidez al principio del paso
        Fx = -0.5*p*A*v*vx # componente x de la friccion (N)
        Fy = -0.5*p*A*v*vy # componente y de la friccion (N)
        W = W + (Fx*vx + Fy*vy)*dt # dW = F.dr, con dr = (vx*dt, vy*dt)
        ye = ye + vy*dt # nueva posicion en y (con la velocidad vieja)
        vx = vx + (Fx/m)*dt # nueva velocidad en x: ax = Fx/m
        vy = vy + (Fy/m - g)*dt # nueva velocidad en y: ay = Fy/m - g
    v = np.sqrt(vx**2 + vy**2) # rapidez final
    Ei = 0.5*m*vo**2 # energia inicial: solo cinetica, porque sale de y = 0
    Ef = 0.5*m*v**2 + m*g*ye # energia final: cinetica + potencial en el ultimo paso calculado
    print(f"{nombre}: W aire = {W:.3f} J | Ef - Ei = {Ef-Ei:.3f} J | diferencia = {abs(W-(Ef-Ei)):.4f} J")

trabajoFriccion(0.001, 1.2, 0.4, 11, "pelota tipica")
trabajoFriccion(0.001, 1.2, 0.03, 1, "piedra esferica")

# =====================================================================
# PARTE 2c - FIN DEL CODIGO GENERADO POR IA
# =====================================================================

#armar la grafica

plt.xlabel("Distancia (m)")
plt.ylabel("Altura (m)")
plt.title("Trayectoria del proyectil")
plt.grid()
plt.legend()
plt.show()
