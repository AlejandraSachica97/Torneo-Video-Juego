import os
from lista_circular import ListaCircular
 
def limpiar():
    os.system("cls" if os.name == "nt" else "clear")
 
def encabezado():
    print(" TORNEO DE VIDEOJUEGOS")

def menu():
    print("\n  1. Registrar jugadores")
    print("  2. Mostrar jugadores")
    print("  3. Buscar jugador")
    print("  4. Eliminar jugador")
    print("  5. Pausar jugador")
    print("  6. Reactivar jugador")
    print("  7. Simular turnos automáticos")
    print("  8. Ver estadísticas")
    print("  9. Cargar jugadores de ejemplo")
    print("  0. Salir")
    print()
    return input("  Seleccione una opción: ")
 
def cargar_demo(lista):
    nombres = ["Diana", "Carlos", "Samuel",
               "Patricia", "Rocio", "Teresa"]
    for n in nombres:
        lista.registrar(n)
    print(f"\n  {len(nombres)} jugadores de ejemplo cargados.")
 
def main():
    lista = ListaCircular()
 
    while True:
        limpiar()
        encabezado()
        opcion = menu()
 
        if opcion == "1":
            print()
            ya_registrados = lista.total
            minimo = max(1, 6 - ya_registrados)
 
            if ya_registrados > 0:
                print(f"  Jugadores actuales: {ya_registrados}  "
                      f"|  Faltan para llegar a 6: {max(0, 6 - ya_registrados)}")
 
            while True:
                try:
                    cantidad_reg = int(input(
                        f"  ¿Cuántos jugadores desea registrar? (mínimo {minimo}): "))
                    if cantidad_reg < minimo:
                        print(f"  Debe registrar al menos {minimo} jugador(es).")
                    else:
                        break
                except ValueError:
                    print("  Ingrese un número válido.")
 
            print(f"\n  Registrando {cantidad_reg} jugador(es)...\n")
            registrados = 0
 
            for i in range(1, cantidad_reg + 1):
                while True:
                    nombre = input(f"  Jugador {i}/{cantidad_reg} - Nombre: ")
                    if not nombre:
                        print("  El nombre no puede estar vacío. Intente de nuevo.")
                    elif lista.buscar(nombre):
                        print(f"  '{nombre}' ya está registrado. Use otro nombre.")
                    else:
                        lista.registrar(nombre)
                        registrados += 1
                        break
 
            print(f"\n  {registrados} jugador(es) registrado(s) exitosamente.")
            print()
            lista.mostrar()
            input("  [Enter para continuar]")
 
        elif opcion == "2":
            print()
            lista.mostrar()
            input("  [Enter para continuar]")
 
        elif opcion == "3":
            nombre = input("\n  Nombre a buscar: ")
            nodo = lista.buscar(nombre)
            if nodo:
                print(f"\n  Jugador encontrado:")
                print(f"  {nodo}")
            else:
                print(f"\n  Jugador no encontrado.")
            input("\n  [Enter para continuar]")
 
        elif opcion == "4":
            nombre = input("\n  Nombre a eliminar: ")
            lista.eliminar(nombre)
            print()
            lista.mostrar()
            input("  [Enter para continuar]")
 
        elif opcion == "5":
            nombre = input("\n  Nombre a pausar: ")
            lista.pausar(nombre)
            input("\n  [Enter para continuar]")
 
        elif opcion == "6":
            nombre = input("\n  Nombre a reactivar: ").strip()
            lista.reactivar(nombre)
            input("\n  [Enter para continuar]")
 

        elif opcion == "7":
            try:
                n = input("\n  ¿Cuántos turnos simular? (mínimo 10, Enter=10): ")
                cantidad = int(n) if n else 10
                cantidad = max(10, cantidad)
            except ValueError:
                cantidad = 10
            lista.simular_turnos(cantidad=cantidad, delay=0.4)
            input("  [Enter para continuar]")
 
        elif opcion == "8":
            lista.estadisticas()
            input("  [Enter para continuar]")
 
        elif opcion == "9":
            cargar_demo(lista)
            input("\n  [Enter para continuar]")
 
        elif opcion == "0":
            print("\n  ¡Hasta luego!\n")
            break
 
        else:
            print("\n  Opción inválida.")
            input("  [Enter para continuar]")
 
if __name__ == "__main__":
    main()