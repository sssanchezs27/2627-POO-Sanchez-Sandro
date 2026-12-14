# Sistema de gestión de restaurante

**Autor:** Sandro Sanchez

## Descripción

Proyecto académico en Python que aplica conceptos básicos de Programación Orientada a Objetos. Permite registrar productos y clientes en un restaurante y mostrar la información en consola. Los modelos y las operaciones de gestión están separados en módulos para facilitar su comprensión.

## Estructura

```text
semana 04/
├── README.md
└── restaurante_app/
    ├── modelos/
    │   ├── __init__.py
    │   ├── cliente.py
    │   └── producto.py
    ├── servicios/
    │   ├── __init__.py
    │   └── restaurante.py
    └── main.py
```

- `modelos`: define las clases `Producto` y `Cliente`, con sus atributos y representación de texto.
- `servicios`: contiene `Restaurante`, que mantiene y muestra los registros.
- `main.py`: crea los objetos, los registra y ejecuta la demostración.

## Ejecución

Desde la carpeta `restaurante_app`, ejecutar:

```bash
python main.py
```

## Reflexión

La modularización separa las responsabilidades y hace que el código sea más fácil de leer, mantener y ampliar. Al tener cada clase y operación en su módulo, también se facilita reutilizar las partes del programa y trabajar en ellas de forma independiente.
