"""Encuentra un camino de costo mínimo entre dos estaciones del Metro de la CDMX."""

import argparse
from heapq import heappop, heappush
from itertools import pairwise
from math import inf

import networkx as nx

from datos import LINEAS
from metro import crear_grafo, resolver_estacion


def dijkstra(grafo, origen, destino):
    """Devuelve el costo y el camino para estaciones con pesos de arista no negativos."""
    if origen not in grafo or destino not in grafo:
        raise nx.NodeNotFound("El origen y el destino deben pertenecer al grafo.")

    distancias = {origen: 0}
    anterior = {}
    pendientes = [(0, origen)]

    while pendientes:
        costo, estacion = heappop(pendientes)
        if costo != distancias[estacion]:
            continue
        if estacion == destino:
            camino = [destino]
            while camino[-1] != origen:
                camino.append(anterior[camino[-1]])
            camino.reverse()
            return costo, camino

        for vecina, conexion in grafo[estacion].items():
            nuevo_costo = costo + conexion["peso"]
            if nuevo_costo < distancias.get(vecina, inf):
                distancias[vecina] = nuevo_costo
                anterior[vecina] = estacion
                heappush(pendientes, (nuevo_costo, vecina))

    raise nx.NetworkXNoPath(f"No hay conexión entre {origen} y {destino}.")


def itinerario(grafo, costo, camino):
    """Agrupa las estaciones consecutivas que se recorren en la misma línea."""
    resumen = [
        f"{camino[0]} -> {camino[-1]}",
        f"Costo mínimo: {costo} {'tramo' if costo == 1 else 'tramos'}",
        f"Estaciones en la ruta: {len(camino)}",
    ]
    trayectos = []
    for salida, llegada in pairwise(camino):
        linea = grafo.edges[salida, llegada]["linea"]
        if not trayectos or linea != trayectos[-1][0]:
            trayectos.append((linea, [salida]))
        trayectos[-1][1].append(llegada)

    cambios = [estaciones[0] for _, estaciones in trayectos[1:]]
    detalle = f" ({', '.join(cambios)})" if cambios else ""
    resumen.append(f"Transbordos: {len(cambios)}{detalle}")
    for linea, estaciones in trayectos:
        resumen.append(f"Línea {linea}: " + " -> ".join(estaciones))
    return "\n".join(resumen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--origen", default="Cuatro Caminos", help="Estación de salida")
    parser.add_argument("--destino", default="Auditorio", help="Estación de llegada")
    parser.add_argument("--estaciones", action="store_true", help="Muestra las estaciones por línea")
    args = parser.parse_args()
    if args.estaciones:
        for linea, estaciones in LINEAS.items():
            print(f"Línea {linea}: " + ", ".join(estaciones))
        return

    grafo = crear_grafo()
    try:
        origen = resolver_estacion(grafo, args.origen)
        destino = resolver_estacion(grafo, args.destino)
        costo, camino = dijkstra(grafo, origen, destino)
    except (ValueError, nx.NetworkXNoPath) as error:
        parser.error(str(error))
    print(itinerario(grafo, costo, camino))


if __name__ == "__main__":
    main()
