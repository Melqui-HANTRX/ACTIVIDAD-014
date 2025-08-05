estudiantes = {}

def agregar_estudiante():
    try:
        id_est = input("Ingrese ID del estudiante: ").strip()
        if id_est in estudiantes:
            print("El ID ya está registrado.")
            return
        nombre = input("Ingrese nombre completo: ").strip()
        carrera = input("Ingrese carrera o programa académico: ").strip()
        estudiantes[id_est] = {
            "nombre": nombre,
            "carrera": carrera,
            "cursos": {}
        }
        print("Estudiante agregado correctamente.")
    except Exception as e:
        print("Error al agregar estudiante:", e)

def agregar_curso():
    try:
        id_est = input("Ingrese ID del estudiante: ").strip()
        if id_est not in estudiantes:
            print("Estudiante no encontrado.")
            return
        curso = input("Ingrese nombre del curso: ").strip()
        nota = float(input("Ingrese nota final (0 a 100): ").strip())
        if nota < 0 or nota > 100:
            print("La nota debe estar entre 0 y 100.")
            return
        estudiantes[id_est]["cursos"][curso] = nota
        print("Curso agregado correctamente.")
    except ValueError:
        print("La nota debe ser un número.")
    except Exception as e:
        print("Error al agregar curso:", e)

def consultar_estudiante():
    id_est = input("Ingrese ID del estudiante: ").strip()
    if id_est in estudiantes:
        est = estudiantes[id_est]
        print(f"\nNombre: {est['nombre']}")
        print(f"Carrera: {est['carrera']}")
        if est["cursos"]:
            print("Cursos y notas:")
            for curso, nota in est["cursos"].items():
                print(f"  {curso}: {nota}")
        else:
            print("Este estudiante no tiene cursos registrados.")
    else:
        print("Estudiante no encontrado.")
ef calcular_promedio():
    id_est = input("Ingrese ID del estudiante: ").strip()
    if id_est in estudiantes:
        cursos = estudiantes[id_est]["cursos"]
        if cursos:
            promedio = sum(cursos.values()) / len(cursos)
            print(f"Promedio de {estudiantes[id_est]['nombre']}: {promedio:.2f}")
        else:
            print("Este estudiante no tiene cursos.")
    else:
        print("Estudiante no encontrado.")

def verificar_aprobacion():
    id_est = input("Ingrese ID del estudiante: ").strip()
    if id_est in estudiantes:
        cursos = estudiantes[id_est]["cursos"]
        if not cursos:
            print("Este estudiante no tiene cursos.")
            return
        no_aprobados = [curso for curso, nota in cursos.items() if nota < 61]
        if no_aprobados:
            print("El estudiante NO aprueba todos los cursos. Cursos reprobados:")
            for curso in no_aprobados:
                print(f"  {curso}: {cursos[curso]}")
        else:
            print("El estudiante aprueba todos los cursos.")
    else:
        print("Estudiante no encontrado.")

def mostrar_todos():
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return
    for id_est, datos in estudiantes.items():
        print(f"\nID: {id_est}")
        print(f"Nombre: {datos['nombre']}")
        print(f"Carrera: {datos['carrera']}")
        if datos["cursos"]:
            print(" Cursos:")
            for curso, nota in datos["cursos"].items():
                print(f"    {curso}: {nota}")
        else:
            print("Sin cursos registrados.")
def menu():
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Agregar estudiante")
        print("2. Agregar curso con nota")
        print("3. Consultar estudiante")
        print("4. Calcular promedio de estudiante")
        print("5. Verificar si aprueba")
        print("6. Mostrar todos los estudiantes")
        print("7. Salir del programa")

        try:
            opcion = int(input("Seleccione una opción: ").strip())
            match opcion:
                case 1:
                    agregar_estudiante()
                case 2:
                    agregar_curso()
                case 3:
                    consultar_estudiante()
                case 4:
                    calcular_promedio()
                case 5:
                    verificar_aprobacion()
                case 6:
                    mostrar_todos()
                case 7:
                    print("Saliendo del programa...")
                    break
                case _:
                    print("Opción no válida.")
        except ValueError:
            print("Por favor, ingrese un número del 1 al 7.")

if __name__ == "__main__":
    menu()

