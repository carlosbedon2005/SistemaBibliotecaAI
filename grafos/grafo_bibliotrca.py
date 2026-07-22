"""
Actividad 6: Grafos y Búsqueda
Sistema de rutas para biblioteca usando BFS y Dijkstra
Autor: carlosbedon2005
Fecha: Julio 2026
"""

import collections
import heapq


class GrafoBiblioteca:
    """
    Grafo que representa el mapa físico de la biblioteca.
    Los nodos son ubicaciones y las aristas son pasillos con pesos (distancias).
    """
    
    def __init__(self):
        """
        Inicializa el grafo con las ubicaciones de la biblioteca.
        Cada nodo tiene una lista de tuplas (vecino, peso_distancia).
        """
        self.grafo = {
            'Entrada': [('Pasillo_A', 5), ('Pasillo_B', 7)],
            'Pasillo_A': [('Entrada', 5), ('Estante_Ciencias', 3), ('Zona_Estudio', 4)],
            'Pasillo_B': [('Entrada', 7), ('Estante_Historia', 2), ('Estante_Matematicas', 6)],
            'Estante_Ciencias': [('Pasillo_A', 3), ('Estante_Matematicas', 2), ('Estante_Fisica', 4)],
            'Estante_Historia': [('Pasillo_B', 2), ('Zona_Estudio', 5)],
            'Estante_Matematicas': [('Pasillo_B', 6), ('Estante_Ciencias', 2), ('Zona_Estudio', 3)],
            'Estante_Fisica': [('Estante_Ciencias', 4), ('Zona_Estudio', 3)],
            'Zona_Estudio': [('Pasillo_A', 4), ('Estante_Historia', 5), ('Estante_Matematicas', 3), ('Estante_Fisica', 3)]
        }
        
        # Mapeo de libros a sus ubicaciones físicas
        self.ubicacion_libros = {
            'Dune': 'Estante_Ciencias',
            'El Señor de los Anillos': 'Estante_Ciencias',
            'El Nombre de la Rosa': 'Estante_Historia',
            'Sapiens': 'Estante_Historia',
            'El Gen Egoísta': 'Estante_Ciencias',
            'El Mundo de Sofía': 'Estante_Matematicas',
            'Fisica Cuantica': 'Estante_Fisica',
            'Matemáticas Avanzadas': 'Estante_Matematicas'
        }
    
    def bfs_camino_mas_corto(self, inicio, destino):
        """
        BFS (Breadth-First Search) para encontrar la ruta con MENOS PASILLOS.
        Útil para dar indicaciones simples al usuario.
        
        Args:
            inicio (str): Nodo de partida (ej: 'Entrada')
            destino (str): Nodo de llegada (ej: 'Estante_Matematicas')
        
        Returns:
            list: Lista de nodos que forman el camino, o None si no existe ruta
        """
        # Validar que los nodos existan
        if inicio not in self.grafo or destino not in self.grafo:
            print(f"❌ Error: '{inicio}' o '{destino}' no existe en el grafo")
            return None
        
        # Conjunto de nodos ya visitados
        visitados = set()
        
        # Cola para BFS: (nodo_actual, camino_recorrido)
        cola = collections.deque([(inicio, [inicio])])
        
        print(f"🔍 Buscando ruta desde '{inicio}' hasta '{destino}' usando BFS...")
        
        while cola:
            nodo_actual, camino = cola.popleft()
            
            # Si llegamos al destino, retornamos el camino
            if nodo_actual == destino:
                print(f"✅ Ruta encontrada: {len(camino) - 1} pasillos")
                return camino
            
            # Si el nodo no ha sido visitado, exploramos sus vecinos
            if nodo_actual not in visitados:
                visitados.add(nodo_actual)
                
                # Recorremos todos los vecinos del nodo actual
                for vecino, peso in self.grafo.get(nodo_actual, []):
                    if vecino not in visitados:
                        # Agregamos el vecino a la cola con el camino actualizado
                        cola.append((vecino, camino + [vecino]))
        
        print(f"❌ No se encontró ruta entre '{inicio}' y '{destino}'")
        return None
    
    def dijkstra(self, inicio, destino):
        """
        Algoritmo de Dijkstra para encontrar la ruta con MENOR DISTANCIA.
        Considera los pesos (metros) de cada arista.
        
        Args:
            inicio (str): Nodo de partida
            destino (str): Nodo de llegada
        
        Returns:
            tuple: (camino, distancia_total) o (None, inf) si no hay ruta
        """
        # Validar que los nodos existan
        if inicio not in self.grafo or destino not in self.grafo:
            print(f"❌ Error: '{inicio}' o '{destino}' no existe en el grafo")
            return None, float('inf')
        
        # Diccionario de distancias mínimas conocidas
        distancias = {nodo: float('inf') for nodo in self.grafo}
        distancias[inicio] = 0
        
        # Cola de prioridad: (distancia_acumulada, nodo, camino)
        cola_prioridad = [(0, inicio, [inicio])]
        
        print(f"📏 Buscando la ruta MÁS CORTA en distancia desde '{inicio}' hasta '{destino}'...")
        
        while cola_prioridad:
            distancia_actual, nodo_actual, camino = heapq.heappop(cola_prioridad)
            
            # Si llegamos al destino, retornamos el resultado
            if nodo_actual == destino:
                print(f"✅ Ruta óptima encontrada: {distancia_actual} metros")
                return camino, distancia_actual
            
            # Si encontramos una distancia mejor, continuamos
            if distancia_actual > distancias[nodo_actual]:
                continue
            
            # Explorar vecinos
            for vecino, peso in self.grafo.get(nodo_actual, []):
                distancia_nueva = distancia_actual + peso
                
                # Si encontramos una ruta más corta al vecino
                if distancia_nueva < distancias[vecino]:
                    distancias[vecino] = distancia_nueva
                    heapq.heappush(cola_prioridad, (distancia_nueva, vecino, camino + [vecino]))
        
        print(f"❌ No se encontró ruta entre '{inicio}' y '{destino}'")
        return None, float('inf')
    
    def obtener_ubicacion_libro(self, nombre_libro):
        """
        Busca la ubicación física de un libro en el grafo.
        
        Args:
            nombre_libro (str): Nombre del libro
        
        Returns:
            str: Ubicación (nodo) del libro, o None si no se encuentra
        """
        # Búsqueda case-insensitive
        for libro, ubicacion in self.ubicacion_libros.items():
            if libro.lower() == nombre_libro.lower():
                return ubicacion
        return None
    
    def mostrar_mapa(self):
        """
        Muestra un mapa básico de la biblioteca con las conexiones.
        """
        print("\n" + "=" * 60)
        print("🗺️  MAPA DE LA BIBLIOTECA")
        print("=" * 60)
        
        for nodo, conexiones in self.grafo.items():
            print(f"\n📍 {nodo}:")
            for vecino, peso in conexiones:
                print(f"   └─→ {vecino} (🚶 {peso} metros)")
        
        print("\n" + "=" * 60)
        print("📚 UBICACIÓN DE LIBROS:")
        for libro, ubicacion in self.ubicacion_libros.items():
            print(f"   • {libro}: {ubicacion}")
        print("=" * 60)


# ============================================
# EJECUCIÓN DE PRUEBA (ACTIVIDAD 6)
# ============================================
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("   ACTIVIDAD 6: GRAFOS Y BÚSQUEDA")
    print("   Sistema de Rutas para Biblioteca")
    print("=" * 60)
    
    # Crear instancia del grafo
    biblioteca = GrafoBiblioteca()
    
    # Mostrar el mapa completo
    biblioteca.mostrar_mapa()
    
    # ===== PRUEBA 1: BFS (Menos pasillos) =====
    print("\n" + "=" * 60)
    print("   PRUEBA 1: BFS - Ruta con menos pasillos")
    print("=" * 60)
    
    ruta_bfs = biblioteca.bfs_camino_mas_corto('Entrada', 'Estante_Matematicas')
    if ruta_bfs:
        print(f"📍 Ruta BFS: {' → '.join(ruta_bfs)}")
        print(f"📊 Pasos: {len(ruta_bfs) - 1}")
    
    # ===== PRUEBA 2: DIJKSTRA (Menor distancia) =====
    print("\n" + "=" * 60)
    print("   PRUEBA 2: DIJKSTRA - Ruta más corta en distancia")
    print("=" * 60)
    
    ruta_dijkstra, distancia = biblioteca.dijkstra('Entrada', 'Estante_Matematicas')
    if ruta_dijkstra:
        print(f"📍 Ruta Dijkstra: {' → '.join(ruta_dijkstra)}")
        print(f"📏 Distancia total: {distancia} metros")
    
    # ===== PRUEBA 3: Búsqueda de libro =====
    print("\n" + "=" * 60)
    print("   PRUEBA 3: Búsqueda de ubicación de libro")
    print("=" * 60)
    
    libro_buscar = "Dune"
    ubicacion = biblioteca.obtener_ubicacion_libro(libro_buscar)
    if ubicacion:
        print(f"📖 El libro '{libro_buscar}' está en: {ubicacion}")
        
        # Encontrar ruta hasta el libro
        ruta_al_libro = biblioteca.bfs_camino_mas_corto('Entrada', ubicacion)
        if ruta_al_libro:
            print(f"📍 Ruta hasta el libro: {' → '.join(ruta_al_libro)}")
    else:
        print(f"❌ No se encontró el libro '{libro_buscar}'")
    
    print("\n" + "=" * 60)
    print("   FIN DE LA ACTIVIDAD 6")
    print("=" * 60 + "\n")