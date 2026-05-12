import time
from nodo import Nodo
 
class ListaCircular:
 
    def __init__(self):
        self.ultimo = None    
        self.total  = 0       
 
    @property
    def primero(self):
        return self.ultimo.siguiente if self.ultimo else None
 
    @property
    def vacia(self):
        return self.ultimo is None
 
    # 1. REGISTRAR JUGADOR 
 
    def registrar(self, nombre):
        nuevo = Nodo(nombre)
 
        if self.vacia:
            nuevo.siguiente = nuevo
            nuevo.anterior  = nuevo
            self.ultimo = nuevo
        else:
            primero = self.ultimo.siguiente
 
            nuevo.siguiente       = primero      
            self.ultimo.siguiente = nuevo         
 
            nuevo.anterior        = self.ultimo   
            primero.anterior      = nuevo          
 
            self.ultimo = nuevo                    
 
        self.total += 1
        print(f"  Jugador '{nombre}' registrado correctamente.")
 
    # 2. MOSTRAR JUGADORES 
 
    def mostrar(self):
        if self.vacia:
            print("  La lista está vacía.")
            return
 
        print(f"\n  {'#':<4} {'Jugador':<20} {'Estado':<10} {'Turnos'}")
        print("  " + "-" * 50)
 
        actual = self.primero
        i = 1
        while True:
            estado_sym = "activo" if actual.estado == "activo" else "pausado"
            print(f"  {i:<4} {actual.nombre:<20} {estado_sym:<10}  {actual.turnos}")
            actual = actual.siguiente
            i += 1
            if actual is self.primero:
                break
        print()
 
    # 3. BUSCAR JUGADOR 
 
    def buscar(self, nombre):
        if self.vacia:
            return None
 
        actual = self.primero
        while True:
            if actual.nombre.lower() == nombre.lower():
                return actual
            actual = actual.siguiente
            if actual is self.primero:
                break
        return None
 
    #4. ELIMINAR JUGADOR
 
    def eliminar(self, nombre):
        if self.vacia:
            print("  La lista está vacía.")
            return False
 
        actual = self.primero
        while True:
            if actual.nombre.lower() == nombre.lower():
 
                if self.total == 1:
                    self.ultimo = None
                else:
                    ant = actual.anterior
                    sig = actual.siguiente
 
                    ant.siguiente = sig
                    sig.anterior  = ant
 
                    if actual is self.ultimo:
                        self.ultimo = ant
 
                self.total -= 1
                print(f"  Jugador '{actual.nombre}' eliminado.")
                return True
 
            actual = actual.siguiente
            if actual is self.primero:
                break
 
        print(f"  Jugador '{nombre}' no encontrado.")
        return False
 
    # 5. PAUSAR JUGADOR 
 
    def pausar(self, nombre):
        nodo = self.buscar(nombre)
        if nodo:
            if nodo.estado == "pausado":
                print(f"  '{nombre}' ya está pausado.")
            else:
                nodo.estado = "pausado"
                print(f"  '{nombre}' ha sido pausado.")
        else:
            print(f"  Jugador '{nombre}' no encontrado.")
 
    # 6. REACTIVAR JUGADOR 
 
    def reactivar(self, nombre):
        nodo = self.buscar(nombre)
        if nodo:
            if nodo.estado == "activo":
                print(f"  '{nombre}' ya está activo.")
            else:
                nodo.estado = "activo"
                print(f"  '{nombre}' ha sido reactivado.")
        else:
            print(f"  Jugador '{nombre}' no encontrado.")
 
    # 7. SIMULACIÓN DE TURNOS 
 
    def simular_turnos(self, cantidad=10, delay=0.5):
        if self.vacia:
            print("  No hay jugadores registrados.")
            return
 
        if self._contar_activos() == 0:
            print("  No hay jugadores activos para simular.")
            return
 
        print(f"\n  Iniciando simulación de {cantidad} turnos...\n")
        time.sleep(0.3)
 
        actual       = self.primero
        turnos_dados = 0
 
        while turnos_dados < cantidad:
            if actual.estado == "activo":
                actual.turnos += 1
                turnos_dados  += 1
                print(f"  Turno {turnos_dados:>3}/{cantidad} → {actual.nombre}")
 
                if self._contar_activos() == 1:
                    print(f"\n  {'='*46}")
                    print(f"  ¡GANADOR DEL TORNEO: {actual.nombre}!")
                    print(f"  {'='*46}\n")
                    return
 
                time.sleep(delay)
 
            actual = actual.siguiente
 
        print(f"\n  Simulación finalizada. {turnos_dados} turnos completados.\n")
 
    # 8. ESTADÍSTICAS
 
    def estadisticas(self):
        if self.vacia:
            print("  No hay jugadores registrados.")
            return
 
        activos  = 0
        pausados = 0
        lider    = None
 
        actual = self.primero
        while True:
            if actual.estado == "activo":
                activos += 1
            else:
                pausados += 1
            if lider is None or actual.turnos > lider.turnos:
                lider = actual
            actual = actual.siguiente
            if actual is self.primero:
                break
 
        print(f"\n     ESTADÍSTICAS DEL TORNEO")

        print(f"    Total de jugadores : {self.total:<14}")
        print(f"    Jugadores activos  : {activos:<14}")
        print(f"    Jugadores pausados : {pausados:<14}")
        print(f"    Líder de turnos    : {lider.nombre:<14}")
        print(f"    Turnos del líder   : {lider.turnos:<14}")
        print()
 
    def _contar_activos(self):
        if self.vacia:
            return 0
        count  = 0
        actual = self.primero
        while True:
            if actual.estado == "activo":
                count += 1
            actual = actual.siguiente
            if actual is self.primero:
                break
        return count