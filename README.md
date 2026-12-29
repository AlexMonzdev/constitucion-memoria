# Constitución de memoria

App para memorizar los artículos 1 a 65 de la Constitución Española rellenando huecos.

- Cinco niveles por artículo: título, palabras clave, más huecos, casi todo y entero.
- Cada día se empieza de cero y se suman puntos: 5 a la primera, 3 a la segunda y 1 a partir de la tercera (el doble en «Entero»).
- Cinco grupos de 13 artículos, con la estructura de títulos, capítulos y secciones a la vista.

## Usarla

Abre `index.html` en el navegador. No hay que instalar nada. Fuera de Claude, el progreso se guarda solo en ese navegador.

## Cambiarla

| Fichero | Qué contiene |
|---|---|
| `plantilla.html` | Diseño y código de la app |
| `datos.py` | Palabras clave, reglas mnemotécnicas y estructura |
| `notes.py` | Explicaciones y avisos de examen |
| `textos-boe.json` | Texto literal de los artículos y sus títulos |
| `build.py` | Junta todo en `index.html` |

Después de un cambio, regenera la app:

```
python3 build.py textos-boe.json
```

El texto de los artículos procede del [BOE consolidado](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229), con las reformas de 1992 y 2024. Los títulos de los artículos no son oficiales.
