# Alejandro Alonso
# 20231215

import threading, Temporizador

class GestorDespegue:
    def __init__(self):
        self.lock = threading.Lock()
        self.vip_condition = threading.Condition(self.lock)
        self.normal_condition = threading.Condition(self.lock)
        self.vip_waiting = 0
        self.normal_waiting = 0
        self.last_vip = False

    def despegarAvion(self, id):
        with self.lock:
            while self.vip_waiting > 0 or self.last_vip:
                self.normal_waiting += 1
                self.normal_condition.wait()
                self.normal_waiting -= 1
            print(f"Avion {id} despegando...")
            self.last_vip = False
            if self.normal_waiting > 0:
                self.normal_condition.notify()
            elif self.vip_waiting > 0:
                self.vip_condition.notify()

    def despegarAvionVIP(self, id):
        with self.lock:
            while self.last_vip:
                self.vip_waiting += 1
                self.vip_condition.wait()
                self.vip_waiting -= 1
            print(f"Avion VIP {id} despegando...")
            self.last_vip = True
            if self.normal_waiting > 0:
                self.normal_condition.notify()
            elif self.vip_waiting > 0:
                self.vip_condition.notify()

    def finTemporizador(self):
        with self.lock:
            if self.normal_waiting > 0:
                self.normal_condition.notify()
            elif self.vip_waiting > 0:
                self.vip_condition.notify()