# ==============================================================================
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN (CÓDIGO: 213022)
# FASE 5 - EVALUACIÓN FINAL POA
# PROGRAMA: INGENIERÍA DE SISTEMAS 
# ESTUDIANTE: Valeria Montenegro López
# PROBLEMA SELECCIONADO: PROBLEMA 4 (VIDEOTECA DIGITAL)
# ==============================================================================

def contar_titulos_destacados(videoteca, calificacion_umbral, anio_limite):
    """
    MÓDULO EXIGIDO POR LA GUÍA:
    Calcula de forma óptima cuántas películas cumplen con los criterios.
    Usa el enfoque estructurado combinando ciclos y condicionales.
    """
    print("\n[PROCESANDO] Analizando la matriz de datos...")
    conteo_peliculas = 0
    
    # ESTRUCTURA DE REPETICIÓN: Recorremos cada fila de la matriz
    for pelicula in videoteca:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]
        
        # LOGICA DE NEGOCIO: Evaluación de los dos criterios simultáneos
        if calificacion >= calificacion_umbral and anio >= anio_limite:
            print(f"  -> ¡Encontrada! '{titulo}' ({anio}) - Calificación: {calificacion} [{genero}]")
            conteo_peliculas += 1
            
    return conteo_peliculas

def main():
    # DATOS INICIALES: Matriz con 7 títulos (Requerimiento estricto) 
    # Estructura de la matriz: [Título, Año de Lanzamiento, Calificación (1-10), Género] 
    matriz_videoteca = [
        ["Inception", 2010, 8.8, "Ciencia Ficción"],
        ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
        ["Parasite", 2019, 8.5, "Drama"],
        ["The Matrix", 1999, 8.7, "Ciencia Ficción"],
        ["Avatar: The Way of Water", 2022, 7.6, "Acción"],
        ["Everything Everywhere All at Once", 2022, 8.0, "Aventura"],
        ["Spirited Away", 2001, 8.6, "Animación"]
    ]
    
    # Interfaz amigable en consola
    print("=========================================================")
    print("         SISTEMA DE AUDITORÍA - VIDEOTECA DIGITAL        ")
    print("=========================================================")
    print(f"Cargando base de datos... {len(matriz_videoteca)} títulos encontrados.")
    print("---------------------------------------------------------")
    
    # Definición de los parámetros y umbrales solicitados
    umbral_calificacion = 8.0
    limite_anio = 2015
    
    print(f"Filtros de búsqueda aplicados por el sistema:")
    print(f" * Calificación mínima: {umbral_calificacion}")
    print(f" * Año límite (posterior o igual a): {limite_anio}")
    print("---------------------------------------------------------")
    
    # Ejecución de la función modular
    total_destacados = contar_titulos_destacados(matriz_videoteca, umbral_calificacion, limite_anio)
    
    # SALIDA DE DATOS: Presentación final del informe 
    print("---------------------------------------------------------")
    print("                    INFORME FINAL                        ")
    print("---------------------------------------------------------")
    print(f" Cantidad de títulos que cumplen los criterios: {total_destacados}")
    print("=========================================================")
    print("      Procesamiento finalizado de manera exitosa.       ")
    print("=========================================================")

# Punto de partida del programa estructurado
if __name__ == "__main__":
    main()