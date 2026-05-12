import time
import os
 
class Nodo:
 
    def __init__(self, nombre):
        self.nombre    = nombre
        self.estado    = "activo"   
        self.turnos    = 0
        self.siguiente = None       
        self.anterior  = None      
 
    def __str__(self):
        estado_sym = "▶" if self.estado == "activo" else "⏸"
        return f"{estado_sym} {self.nombre:20s} | Estado: {self.estado:7s} | Turnos: {self.turnos}"