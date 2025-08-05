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