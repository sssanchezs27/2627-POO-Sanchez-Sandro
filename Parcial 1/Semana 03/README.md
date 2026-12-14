# Comparacion entre Programacion Tradicional y Programacion Orientada a Objetos

## Autor

Sandro Sanchez

## Descripcion

Este proyecto contiene dos soluciones para el problema de registrar y mostrar la informacion basica de una mascota:

- `programacion_tradicional/tradicional.py` utiliza variables y funciones sin clases ni objetos.
- `programacion_poo/mascota.py` define la clase `Mascota` con los atributos nombre, especie y edad.
- `programacion_poo/main.py` crea dos objetos y ejecuta sus metodos.

## Ejecucion

```powershell
python ".\programacion_tradicional\tradicional.py"
python ".\programacion_poo\main.py"
```

## Reflexion

La Programacion Tradicional organiza la solucion mediante variables y funciones que reciben o devuelven datos. Este enfoque es sencillo para problemas pequenos, pero puede volverse menos organizado a medida que crece el numero de datos y operaciones relacionadas.

La Programacion Orientada a Objetos agrupa atributos y metodos dentro de una clase. De esta manera, cada objeto representa una mascota y mantiene su propia informacion. La POO facilita la abstraccion, reutilizacion y organizacion del codigo, especialmente cuando se crean varias entidades similares.
