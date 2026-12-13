# ==========================================
# Programa principal
# Sistema de mascotas usando POO
# ==========================================

from mascota import Mascota


if __name__ == "__main__":
    # Crear objetos a partir de la clase Mascota
    mascota1 = Mascota("Firulais", "Perro", 4)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Ejecutar los metodos de cada objeto
    mascota1.mostrar_informacion()
    print(f"Sonido: {mascota1.hacer_sonido()}")

    mascota2.mostrar_informacion()
    print(f"Sonido: {mascota2.hacer_sonido()}")
