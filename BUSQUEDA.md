# Aplicación de búsqueda de caminos al grafo del Metro

## Objetivos

1. Aplicar Dijkstra al grafo del Metro de la Ciudad de México construido en la actividad anterior.
2. Encontrar una ruta con el menor número de tramos entre dos estaciones e identificar sus transbordos.
3. Verificar el costo de las rutas mediante una búsqueda en anchura independiente en NetworkX.

[Ver el programa en Python](busqueda_metro.py) · [Consultar las estaciones por línea](datos.py)

## Modelo y criterio de búsqueda

Las 12 líneas forman un grafo no dirigido de 163 estaciones y 183 conexiones. Cada arista une dos estaciones consecutivas y tiene peso 1. Una estación de correspondencia es un solo vértice compartido. Por ello, el costo de un camino es su número de tramos. Se cuenta un transbordo cuando cambia la línea utilizada entre dos tramos consecutivos.

## Algoritmo

Dijkstra asigna costo cero al origen y guarda en una cola de prioridad las estaciones que puede alcanzar. En cada paso extrae la de menor costo acumulado. Si pasar por ella mejora el costo conocido de un vecino, actualiza su distancia y guarda la estación anterior. Una entrada de la cola se descarta si ya hay un costo menor para esa estación.

Como todos los pesos son positivos, cuando se extrae el destino con su mejor costo, esa distancia es definitiva. Al recorrer los predecesores desde el destino hasta el origen se obtiene el camino en orden inverso. Si varias rutas tienen el mismo costo mínimo, el programa devuelve una de ellas.

## Ejecución

Desde la carpeta del proyecto, con Python 3.11 o posterior, instala NetworkX y ejecuta la consulta de ejemplo.

```shell
python -m pip install networkx
python busqueda_metro.py
```

Para consultar otras estaciones puedes omitir las tildes y usar mayúsculas o minúsculas. La opción `--estaciones` muestra los nombres completos.

```shell
python busqueda_metro.py --origen "Ciudad Azteca" --destino "Tláhuac"
python busqueda_metro.py --estaciones
```

## Resultado de ejemplo

```text
Cuatro Caminos -> Auditorio
Costo mínimo: 5 tramos
Estaciones en la ruta: 6
Transbordos: 1 (Tacuba)
Línea 2: Cuatro Caminos -> Panteones -> Tacuba
Línea 7: Tacuba -> San Joaquín -> Polanco -> Auditorio
```

Los dos primeros tramos llegan a Tacuba por la línea 2. Allí cambia la línea y los tres tramos siguientes llegan a Auditorio por la línea 7. Tacuba aparece en ambas líneas y se cuenta una sola vez entre las seis estaciones del recorrido.

## Comprobación

Para cada una de las 163 estaciones de origen, una búsqueda en anchura de NetworkX calcula las distancias a los 163 destinos. En los 26,569 pares, Dijkstra devolvió el mismo mínimo y una secuencia de estaciones conectadas. Las pruebas también cubren pesos distintos, un destino inalcanzable y el recorrido de cero tramos cuando el origen coincide con el destino.

```shell
python -m unittest -v test_busqueda_metro
```

[Ver las pruebas en Python](test_busqueda_metro.py)
