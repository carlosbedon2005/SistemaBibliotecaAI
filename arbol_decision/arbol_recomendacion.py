"""
Actividad 7: Árbol de Decisión (IA Básica)
Sistema de recomendación de libros basado en preferencias del usuario
Autor: carlosbedon2005
Fecha: Julio 2026
"""


class ArbolDecisionLibros:
    """
    Árbol de decisión para recomendar libros según preferencias del usuario.
    Utiliza recursividad para navegar por el árbol.
    """
    
    def __init__(self):
        """
        Inicializa el árbol de decisión con la estructura de preguntas y recomendaciones.
        Cada nodo tiene:
        - 'pregunta': Texto a mostrar al usuario
        - 'opciones': Diccionario con respuestas y sus nodos hijos
        - 'recomendacion': Libro sugerido (solo en nodos hoja)
        """
        self.arbol = {
            'pregunta': '📚 ¿Qué tipo de lectura prefieres hoy?',
            'opciones': {
                'ficcion': {
                    'pregunta': '📖 ¿Qué género de ficción te gusta más?',
                    'opciones': {
                        'ciencia_ficcion': {
                            'pregunta': '🚀 ¿Te gustan las historias espaciales o distopías?',
                            'opciones': {
                                'espacial': {
                                    'recomendacion': '🌟 "Dune" de Frank Herbert - Una épica de ciencia ficción en el desierto'
                                },
                                'distopia': {
                                    'recomendacion': '📖 "1984" de George Orwell - Una distopía clásica sobre vigilancia'
                                },
                                'ambas': {
                                    'recomendacion': '🌌 "Fundación" de Isaac Asimov - Un viaje espacial con toques políticos'
                                }
                            }
                        },
                        'fantasia': {
                            'pregunta': '🧙 ¿Prefieres magia o aventuras épicas?',
                            'opciones': {
                                'magia': {
                                    'recomendacion': '⚡ "Harry Potter y la Piedra Filosofal" de J.K. Rowling'
                                },
                                'aventura': {
                                    'recomendacion': '⚔️ "El Señor de los Anillos" de J.R.R. Tolkien'
                                },
                                'ambos': {
                                    'recomendacion': '🐉 "Juego de Tronos" de George R.R. Martin'
                                }
                            }
                        },
                        'misterio': {
                            'pregunta': '🔍 ¿Te gustan los detectives o el suspense psicológico?',
                            'opciones': {
                                'detective': {
                                    'recomendacion': '🕵️ "El Nombre de la Rosa" de Umberto Eco'
                                },
                                'suspense': {
                                    'recomendacion': '🧩 "El Psicoanalista" de John Katzenbach'
                                },
                                'ambos': {
                                    'recomendacion': '🔮 "Los Misterios de Udolfo" de Ann Radcliffe'
                                }
                            }
                        }
                    }
                },
                'no_ficcion': {
                    'pregunta': '📚 ¿Qué tema te interesa más aprender?',
                    'opciones': {
                        'historia': {
                            'pregunta': '🏛️ ¿Historia antigua o moderna?',
                            'opciones': {
                                'antigua': {
                                    'recomendacion': '🏺 "Sapiens: De animales a dioses" de Yuval Noah Harari'
                                },
                                'moderna': {
                                    'recomendacion': '📯 "La Segunda Guerra Mundial" de Antony Beevor'
                                },
                                'ambas': {
                                    'recomendacion': '🌍 "Historia del mundo" de J.M. Roberts'
                                }
                            }
                        },
                        'ciencia': {
                            'pregunta': '🔬 ¿Ciencia exacta o natural?',
                            'opciones': {
                                'exacta': {
                                    'recomendacion': '📐 "El Gen Egoísta" de Richard Dawkins'
                                },
                                'natural': {
                                    'recomendacion': '🌿 "El Origen de las Especies" de Charles Darwin'
                                },
                                'ambas': {
                                    'recomendacion': '🧬 "La Doble Hélice" de James D. Watson'
                                }
                            }
                        },
                        'filosofia': {
                            'pregunta': '🧠 ¿Prefieres filosofía occidental u oriental?',
                            'opciones': {
                                'occidental': {
                                    'recomendacion': '📜 "El Mundo de Sofía" de Jostein Gaarder'
                                },
                                'oriental': {
                                    'recomendacion': '☯️ "El Arte de la Guerra" de Sun Tzu'
                                },
                                'ambas': {
                                    'recomendacion': '🌺 "El Libro del Té" de Kakuzo Okakura'
                                }
                            }
                        }
                    }
                }
            }
        }
        
        # Historial de preguntas y respuestas (para mostrar al final)
        self.historial = []
    
    def recomendar(self, nodo_actual=None, nivel=0):
        """
        Función RECURSIVA para recorrer el árbol de decisión.
        
        Args:
            nodo_actual (dict): Nodo actual del árbol (por defecto None = raíz)
            nivel (int): Nivel de profundidad (para indentación visual)
        
        Returns:
            str: Recomendación final del libro
        """
        # Caso BASE: Si el nodo tiene una 'recomendacion', hemos llegado a una hoja
        if nodo_actual is None:
            nodo_actual = self.arbol
        
        if 'recomendacion' in nodo_actual:
            recomendacion = nodo_actual['recomendacion']
            print(f"\n{'  ' * nivel}📚 ¡RECOMENDACIÓN FINAL!")
            print(f"{'  ' * nivel}➡️  {recomendacion}")
            return recomendacion
        
        # Caso RECURSIVO: Si tiene 'pregunta', mostramos y pedimos input
        pregunta = nodo_actual.get('pregunta', '')
        opciones = nodo_actual.get('opciones', {})
        
        # Mostrar pregunta y opciones disponibles
        print(f"\n{'  ' * nivel}❓ {pregunta}")
        print(f"{'  ' * nivel}Opciones disponibles: {', '.join(opciones.keys())}")
        
        # Obtener respuesta del usuario
        respuesta_usuario = input(f"{'  ' * nivel}➡️  Tu elección: ").strip().lower()
        
        # Validar que la respuesta sea válida
        while respuesta_usuario not in opciones:
            print(f"{'  ' * nivel}⚠️  Opción no válida. Por favor elige entre: {', '.join(opciones.keys())}")
            respuesta_usuario = input(f"{'  ' * nivel}➡️  Tu elección: ").strip().lower()
        
        # Guardar en historial
        self.historial.append((pregunta, respuesta_usuario))
        
        # Llamada RECURSIVA al siguiente nodo
        siguiente_nodo = opciones[respuesta_usuario]
        return self.recomendar(siguiente_nodo, nivel + 1)
    
    def mostrar_historial(self):
        """
        Muestra el historial de decisiones tomadas durante la recomendación.
        """
        print("\n" + "=" * 60)
        print("📋 HISTORIAL DE DECISIONES")
        print("=" * 60)
        
        if not self.historial:
            print("No hay historial de decisiones.")
            return
        
        for i, (pregunta, respuesta) in enumerate(self.historial, 1):
            print(f"{i}. Pregunta: {pregunta}")
            print(f"   Respuesta: {respuesta}\n")
        
        print("=" * 60)
    
    def recomendar_rapido(self, preferencias):
        """
        Versión no interactiva del árbol (para pruebas automáticas).
        Recibe un diccionario con preferencias y retorna una recomendación.
        
        Args:
            preferencias (dict): Diccionario con elecciones del usuario
        
        Returns:
            str: Recomendación del libro
        """
        nodo = self.arbol
        
        while 'recomendacion' not in nodo:
            pregunta = nodo.get('pregunta', '')
            opciones = nodo.get('opciones', {})
            
            # Buscar la respuesta en el diccionario de preferencias
            respuesta_encontrada = None
            for clave, valor in preferencias.items():
                if clave in opciones:
                    respuesta_encontrada = clave
                    break
            
            if respuesta_encontrada is None:
            
                # Si no hay preferencia, tomar la primera opción
                respuesta_encontrada = list(opciones.keys())[0]
            
            nodo = opciones[respuesta_encontrada]
        
        return nodo['recomendacion']    


# ============================================
# EJECUCIÓN DE PRUEBA (ACTIVIDAD 7)
# ============================================
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("   ACTIVIDAD 7: ÁRBOL DE DECISIÓN - IA BÁSICA")
    print("   Sistema de Recomendación de Libros")
    print("=" * 60)
    
    # Crear instancia del árbol de decisión
    recomendador = ArbolDecisionLibros()
    
    # ===== PRUEBA 1: Recomendación interactiva =====
    print("\n" + "=" * 60)
    print("   PRUEBA 1: Recomendación Interactiva")
    print("   (Responde las preguntas para obtener una recomendación)")
    print("=" * 60)
    
    libro_recomendado = recomendador.recomendar()
    
    # Mostrar historial de decisiones
    recomendador.mostrar_historial()
    
    print(f"\n✅ Libro recomendado: {libro_recomendado}")
    
    # ===== PRUEBA 2: Recomendación rápida (no interactiva) =====
    print("\n" + "=" * 60)
    print("   PRUEBA 2: Recomendación Rápida (Modo Automático)")
    print("=" * 60)
    
    # Simular preferencias de un usuario
    preferencias_usuario = {
        'ficcion': True,
        'ciencia_ficcion': True,
        'espacial': True
    }
    
    libro_rapido = recomendador.recomendar_rapido(preferencias_usuario)
    print(f"📖 Para un usuario con preferencias: {preferencias_usuario}")
    print(f"➡️  Recomendación automática: {libro_rapido}")
    
    print("\n" + "=" * 60)
    print("   FIN DE LA ACTIVIDAD 7")
    print("=" * 60 + "\n")