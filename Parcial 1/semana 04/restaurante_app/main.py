from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    # Se crean el restaurante y algunos objetos para demostrar el sistema.
    restaurante = Restaurante("Sabores de Casa")
    producto1 = Producto("Locro de papa", "Plato principal", 4.50)
    producto2 = Producto("Jugo de naranjilla", "Bebida", 1.75)
    cliente1 = Cliente("Ana Torres", "ana@example.com")
    cliente2 = Cliente("Luis Vega", "luis@example.com")

    # El servicio centraliza el registro y la presentación de la información.
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    print(f"=== {restaurante.nombre.upper()} ===")
    restaurante.mostrar_productos()
    print()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
