# ==========================================
# Programacion Tradicional
# Sistema basico de gestion de mascotas
# ==========================================


def registrar_mascota():
    """Solicita por teclado los datos de una mascota."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad valida en numeros enteros.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organizada la informacion registrada."""
    print("\n===== INFORMACION DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} anos")


if __name__ == "__main__":
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
    mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)
