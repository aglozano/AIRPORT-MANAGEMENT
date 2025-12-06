import threading, time, random, datetime
import Gestor_Despegar, Avion, AvionVIP

nAviones     =  3
nAvionesVIP  =  2
retardo      =  0.5
retardoVip   =  1
numTimes     =  2

second = datetime.datetime.now().second
random.seed(second)

monitor  =  Gestor_Despegar.GestorDespegue()

# Crear hebras del la clase Avion
aviones = []
for i in range(nAviones):
    avion = Avion.Avion(i, retardo, numTimes, monitor)
    aviones.append(avion)
    avion.start()

# Crear hebras del la clase AvionVIP
aviones_vip = []
for i in range(nAvionesVIP):
    avion_vip = AvionVIP.AvionVIP(i, retardoVip, numTimes, monitor)
    aviones_vip.append(avion_vip)
    avion_vip.start()

# Esperar hebras de la clase Avion
for avion in aviones:          
    avion.join()

# Esperar hebras de la clase AvionVIP
for avion_vip in aviones_vip:          
    avion_vip.join()