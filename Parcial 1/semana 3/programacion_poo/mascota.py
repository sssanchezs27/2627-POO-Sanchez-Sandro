# ==========================================
# Clase Mascota
# ==========================================


class Mascota:
    """Representa una mascota con sus datos y comportamientos basicos."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los atributos de la mascota."""
        print("\n===== INFORMACION DE LA MASCOTA =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} anos")

    def hacer_sonido(self):
        """Devuelve un sonido asociado a la especie de la mascota."""
        sonidos = {
            "perro": "Guau, guau",
            "gato": "Miau",
            "ave": "Pio, pio",
            "conejo": "Chirrido",
        }
        return sonidos.get(self.especie.lower(), "La mascota hace un sonido")
