# Misión Órbita — Simulador de exploración espacial en Python

Proyecto final (Sistema integrado) — **SOFT-01 Principios de Programación 1, Sección SCP0, C3-2026**
Universidad CENFOTEC · Docente: Álvaro Cordero Peña

## Integrantes
- Andrés Benavides Zeledón
- Daniel Festa Mendieta

## Repositorio
https://github.com/abenavidesz-collab/proyecto_SOFT-01

## Descripción
Sistema que administra el ciclo completo de una misión espacial:
preparación → autorización → viaje → llegada → exploración → evaluación del regreso → resultado final.
Si el combustible no alcanza para regresar, la tripulación queda varada y se estiman sus días de supervivencia.
Todo funciona por consola, con un único punto de ejecución (`main()`), sin variables globales modificables
y sin `sort()`, `sorted()`, `min()`, `max()`, `sum()`, `in` ni `index()` en las operaciones restringidas.

## Cómo ejecutarlo
Requisito: **Python 3.10 o superior** (usa `match-case`). No requiere bibliotecas externas.

```
python final/mision_orbita.py
```

El menú se repite hasta elegir la opción 11 (Finalizar programa).

## Estructura
```
mision-orbita/
├── README.md
├── avance1/                 (ejercicios 1 a 4: copiar aquí los avances anteriores del repositorio)
├── avance2/                 (ejercicios 5 a 8)
├── final/
│   └── mision_orbita.py     Sistema integrado
└── documentacion/
    └── final/
        ├── Mision_Orbita_Documentacion.pdf   Documento principal (estructuras, variables, diagramas, 18 casos de prueba con capturas)
        ├── Mision_Orbita_Diagramas_Final.drawio   Diagramas editables (37: main + cada función)
        ├── Mision_Orbita_Diagramas_Final.pdf
        ├── Tabla_de_Variables.xlsx
        ├── diagramas_png/                     Un PNG por diagrama
        └── capturas_adicionales/              Capturas de ejecuciones extra en consola
```
