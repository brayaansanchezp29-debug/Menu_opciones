# declaracion de variables
afirmacion = True
mensaje = '''
_________________________________
|                               |
|  Mi primer menu de opciones   |
|          en Python            |
|_______________________________|
|                               |
| 1. programa de suma           |
| 2. programa de notas          |
| 3. programa de retiro cajero  |
| 4. gestor de tareas           |
| 5. salir                      |
|_______________________________|
'''

while afirmacion:
    print(mensaje)
    
    opt = int(input('seleccione una opcion: '))

    if opt == 1:
        print("programa de suma")
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        resultado = num1 + num2
        print(f"La suma es: {resultado}")
    
    elif opt == 2:
        print("programa de notas")
        notas = []
        cantidad = int(input("ingrese 10 notas: "))
        for i in range(cantidad):
            nota = float(input(f"Ingrese la nota {i + 1}: "))
            notas.append(nota)
        promedio = sum(notas) / len(notas)
        print(f"El promedio de las notas es: {promedio}")

    elif opt == 3:
        print("programa de retiro cajero")
        saldo = 100000
        print(f"Saldo actual: ${saldo}")
        retiro = float(input("Ingrese el monto a retirar: $"))
        if retiro <= saldo:
            saldo -= retiro
            print(f"Retiro exitoso. Nuevo saldo: ${saldo}")
        else:
            print("Fondos insuficientes para el retiro.")
            
    elif opt == 4:
        print("gestor de tareas")
        tareas = []
        
        def crear_tarea():
            print('--- Crear tarea doméstica ---')
            nombre = input("Nombre de la tarea (ej: Lavar baño): ")
            hora_inicio = input("Hora de inicio (HH:MM): ")
            hora_fin = input("Hora de fin (HH:MM): ")
            detalle = input("Detalle de la tarea: ")
            estado = "pendiente"  # Estado inicial
            tarea = {
                "nombre": nombre,
                "hora_inicio": hora_inicio,
                "hora_fin": hora_fin,
                "detalle": detalle,
                "estado": estado
            }
            tareas.append(tarea)
            print("Tarea creada correctamente.")

        def ver_tareas():
            print('--- Lista de tareas domésticas ---')
            if not tareas:
                print("No hay tareas registradas.")
            else:
                for i, t in enumerate(tareas, 1):
                    print(f"\nTarea {i}:")
                    for clave, valor in t.items():
                        print(f"  {clave.capitalize()}: {valor}")

        def cambiar_estado():
            ver_tareas()
            if tareas:
                num = int(input("¿Qué número de tarea desea marcar como 'completada'? "))
                if 1 <= num <= len(tareas):
                    tareas[num-1]["estado"] = "completada"
                    print("Estado de la tarea actualizado a 'completada'.")

        def eliminar_tarea():
            ver_tareas()
            if tareas:
                num = int(input("¿Qué tarea desea eliminar? (número): "))
                if 1 <= num <= len(tareas):
                    tareas.pop(num-1)
                    print("Tarea eliminada.")
        def gestionar_tareas():
            while True:
                print('--- Menú Gestor de Tareas ---')
                print('1. Crear tarea')
                print('2. Ver tareas')
                print('3. Cambiar estado de tarea')
                print('4. Eliminar tarea')
                print('5. Volver al menú principal')
                opcion = input("Seleccione una opción: ")
                if opcion == '1':
                    crear_tarea()
                elif opcion == '2':
                    ver_tareas()
                elif opcion == '3':
                    cambiar_estado()
                elif opcion == '4':
                    eliminar_tarea()
                elif opcion == '5':
                    break
                else:
                    print("Opción no válida. Intente nuevamente.")

    elif opt == 5:
        print("salir")
        afirmacion = False
    else:
        print("opcion no valida. por favor, elige una opcion del 1 al 5.")