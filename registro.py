

def main():
    print("=" * 30)
    print("REGISTRO DE ESTUDIANTE")
    print("=" * 30)
    
    # Solicitar datos al usuario
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    carrera = input("Carrera: ")
    
    # Guardar en un diccionario
    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "carrera": carrera
    }
    
    # Mostrar la informacion
    print("\n" + "=" * 30)
    print("DATOS DEL ESTUDIANTE")
    print("=" * 30)
    print("Nombre: " + estudiante["nombre"])
    print("Edad: " + estudiante["edad"] + " años")
    print("Carrera: " + estudiante["carrera"])
    print("=" * 30)

# Ejecutar el programa
if __name__ == "__main__":
    main()