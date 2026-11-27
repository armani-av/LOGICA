import unittest

import networkx as nx

from busqueda_metro import dijkstra, itinerario
from metro import crear_grafo


class BusquedaMetroTest(unittest.TestCase):
    def test_rutas_minimas_entre_todas_las_estaciones(self):
        grafo = crear_grafo()
        for origen in grafo:
            distancias = nx.single_source_shortest_path_length(grafo, origen)
            self.assertEqual(len(distancias), len(grafo))
            for destino, minimo in distancias.items():
                with self.subTest(origen=origen, destino=destino):
                    costo, camino = dijkstra(grafo, origen, destino)
                    self.assertEqual((camino[0], camino[-1]), (origen, destino))
                    self.assertTrue(nx.is_path(grafo, camino))
                    self.assertEqual(len(camino) - 1, minimo)
                    self.assertEqual(costo, minimo)

    def test_elige_el_menor_peso_acumulado(self):
        grafo = nx.Graph()
        grafo.add_weighted_edges_from(
            [('A', 'B', 8), ('A', 'C', 2), ('C', 'B', 1)], weight='peso'
        )
        self.assertEqual(dijkstra(grafo, 'A', 'B'), (3, ['A', 'C', 'B']))

    def test_origen_igual_al_destino(self):
        grafo = nx.Graph()
        grafo.add_node('A')
        self.assertEqual(dijkstra(grafo, 'A', 'A'), (0, ['A']))

    def test_destino_inalcanzable(self):
        grafo = nx.Graph()
        grafo.add_nodes_from(['A', 'B'])
        with self.assertRaises(nx.NetworkXNoPath):
            dijkstra(grafo, 'A', 'B')

    def test_itinerario_con_transbordo(self):
        grafo = crear_grafo()
        costo, camino = dijkstra(grafo, 'Cuatro Caminos', 'Auditorio')
        detalle = itinerario(grafo, costo, camino).splitlines()
        self.assertIn('Transbordos: 1 (Tacuba)', detalle)
        self.assertIn('Línea 2: Cuatro Caminos -> Panteones -> Tacuba', detalle)
        self.assertIn('Línea 7: Tacuba -> San Joaquín -> Polanco -> Auditorio', detalle)


if __name__ == '__main__':
    unittest.main()
