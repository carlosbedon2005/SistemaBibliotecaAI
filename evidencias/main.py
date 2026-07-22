"""
SISTEMA INTEGRADO - Biblioteca Inteligente
Actividad 6: Grafos y Búsqueda de Rutas
Actividad 7: Árbol de Decisión para Recomendación
Autor: carlosbedon2005
Fecha: Julio 2026
"""

from grafos.grafo_biblioteca import GrafoBiblioteca
from arbol_decision.arbol_recomendacion import ArbolDecisionLibros


def sistema_completo():
    """
    Función principal que integra todas las actividades.
    El sistema:
    1. Recomienda un libro usando el árbol de decisión (Actividad 7)
    2. Encuentra la ubicación del libro en el grafo (Actividad 6)
    3. Muestra la ruta más corta hasta el libro (Actividad 6)
    """
    print("\n" + "=" * 70)
    print("   🏛️  SISTEMA INTELIGENTE DE BIBLIOTECA UNIVERSITARIA")
    print("   Integración de Grafos + Árbol de Decisión")
    print("=" * 70)
    
    # ===== PASO 1: Recomendación de libro (Actividad 7) =====
    print("\n📚 PASO 1: RECOMENDACIÓN DE LIBRO")
    print("-" * 50)
    print("Responde las siguientes preguntas para obtener una recomendación personalizada.")
    
    recomendador = ArbolDecisionLibros()
    libro_recomendado = recomendador.recomendar()
    
    print(f"\n✅ Libro recomendado: {libro_recomendado}")
    
    # ===== PASO 2: Buscar ubicación del libro (Actividad 6) =====
    print("\n🗺️  PASO 2: BÚSQUEDA DE UBICACIÓN")
    print("-" * 50)
    
    biblioteca = GrafoBiblioteca()
    
    # Extraer el título del libro (tomamos la parte antes del guión)
    if ' - ' in libro_recomendado:
        titulo_libro = libro_recomendado.split('-')[0].strip()
    else:
        titulo_libro = libro_recomendado.split(' - ')[0].strip()
    
    ubicacion = biblioteca.obtener_ubicacion_libro(titulo_libro)
    
    if ubicacion:
        print(f"📖 El libro '{titulo_libro}' está en: {ubicacion}")
        
        # ===== PASO 3: Encontrar ruta (Actividad 6) =====
        print("\n🛤️  PASO 3: CÁLCULO DE RUTA")
        print("-" * 50)
        
        # Opción 1: BFS (menos pasillos)
        print("\n📋 Ruta con menos pasillos (BFS):")
        ruta_bfs = biblioteca.bfs_camino_mas_corto('Entrada', ubicacion)
        if ruta_bfs:
            print(f"   📍 {' → '.join(ruta_bfs)}")
            print(f"   📊 {len(ruta_bfs) - 1} pasillos")
        
        # Opción 2: Dijkstra (menor distancia)
        print("\n📏 Ruta más corta en distancia (Dijkstra):")
        ruta_dijkstra, distancia_metros = biblioteca.dijkstra('Entrada', ubicacion)
        if ruta_dijkstra:
            print(f"   📍 {' → '.join(ruta_dijkstra)}")
            print(f"   📏 {distancia_metros} metros")
        
        # ===== PASO 4: Resumen final =====
        print("\n" + "=" * 70)
        print("   ✅ RESUMEN DEL SISTEMA")
        print("=" * 70)
        print(f"📖 Libro recomendado: {libro_recomendado}")
        print(f"📍 Ubicación: {ubicacion}")
        if ruta_dijkstra:
            print(f"🚶 Ruta óptima: {' → '.join(ruta_dijkstra)}")
            print(f"📏 Distancia total: {distancia_metros} metros")
        print("=" * 70)
        
    else:
        print(f"❌ No se encontró el libro '{titulo_libro}' en el sistema.")
        print("💡 Puedes agregar el libro al diccionario 'ubicacion_libros' en el grafo.")


# ============================================
# EJECUCIÓN DEL SISTEMA COMPLETO
# ============================================
if __name__ == "__main__":
    sistema_completo()
    
    print("\n" + "=" * 70)
    print("   🏁 SISTEMA FINALIZADO")
    print("   ¡Gracias por usar la Biblioteca Inteligente!")
    print("=" * 70)