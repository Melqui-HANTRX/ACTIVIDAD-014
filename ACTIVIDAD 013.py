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
