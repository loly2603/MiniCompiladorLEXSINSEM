# Mini Compilador en Python

Este proyecto implementa un compilador básico con interfaz web, desarrollado en Python, que interpreta un subconjunto de instrucciones tipo asignación. El compilador realiza todas las fases fundamentales:

- Analizador Léxico  
- Analizador Sintáctico  
- Analizador Semántico  
- Tabla de Símbolos  
- Generador de Código Intermedio

## Características del Lenguaje

El lenguaje soporta:

- Asignaciones simples: `x = 5;`
- Uso de variables: `y = x;`
- Operaciones aritméticas: `z = x + y;`
- Identificadores con letras latinas extendidas: `niño = 10; café = niño + 5;`
- Operaciones encadenadas: `a = b + c + d;`

Reglas básicas:

- Cada instrucción termina con `;`
- Los nombres de variables pueden contener letras como `ñ`, `á`, `é`, etc.
- Se permiten operaciones con `+`, `-`, `*`, `/`

## Cómo ejecutar el compilador

### Opción 1: Desde consola

1. Coloca tu código fuente en el archivo `test_input.txt`
2. Ejecuta el compilador con:

```bash
python compiler.py