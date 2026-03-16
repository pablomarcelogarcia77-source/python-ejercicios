# Programa para contar palabras, lineas y caracteres en un archivo de texto
# Incluye: palabras agudas, esdrujulas y palabras con mas de 4 vocales

# Funcion para limpiar palabra (quitar signos de puntuacion)
def limpiar_palabra(palabra):
    signos = '.,;:!?¡¿()[]{}"\'-'
    palabra_limpia = palabra
    for signo in signos:
        palabra_limpia = palabra_limpia.replace(signo, '')
    return palabra_limpia.lower()

# Funcion para contar vocales en una palabra
def contar_vocales(palabra):
    vocales = 'aeiouáéíóúAEIOUÁÉÍÓÚ'
    contador = 0
    for letra in palabra:
        if letra in vocales:
            contador += 1
    return contador

# Funcion para detectar si una palabra es aguda (tilde en ultima silaba)
def es_aguda(palabra):
    palabra_limpia = limpiar_palabra(palabra)
    tildes = 'áéíóúÁÉÍÓÚ'
    # Buscar la ultima tilde en la palabra
    ultima_posicion_tilde = -1
    for i in range(len(palabra_limpia) - 1, -1, -1):
        if palabra_limpia[i] in tildes:
            ultima_posicion_tilde = i
            break
    
    if ultima_posicion_tilde == -1:
        return False  # No tiene tilde
    
    # Si la tilde esta en la ultima o penultima posicion, es aguda
    # (considerando que las palabras agudas tienen tilde en la ultima silaba)
    return ultima_posicion_tilde >= len(palabra_limpia) - 2

# Funcion para detectar si una palabra es esdrujula (tilde en antepenultima silaba o antes)
def es_esdrujula(palabra):
    palabra_limpia = limpiar_palabra(palabra)
    tildes = 'áéíóúÁÉÍÓÚ'
    # Buscar la ultima tilde en la palabra
    ultima_posicion_tilde = -1
    for i in range(len(palabra_limpia) - 1, -1, -1):
        if palabra_limpia[i] in tildes:
            ultima_posicion_tilde = i
            break
    
    if ultima_posicion_tilde == -1:
        return False  # No tiene tilde
    
    # Si la tilde esta antes de la penultima posicion, es esdrujula
    return ultima_posicion_tilde < len(palabra_limpia) - 2

# 1. Pedir al usuario el nombre del archivo
nombre_archivo = input("Escribe el nombre del archivo (ejemplo: texto.txt): ")

# 2. Intentar abrir y leer el archivo
try:
    with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
        contenido = archivo.read()
    
    # 3. Contar palabras (separadas por espacios)
    palabras = contenido.split()
    cantidad_palabras = len(palabras)
    
    # 4. Contar lineas (separadas por saltos de linea)
    lineas = contenido.splitlines()
    cantidad_lineas = len(lineas)
    
    # 5. Contar caracteres (incluyendo espacios)
    cantidad_caracteres = len(contenido)
    
    # 6. Contar caracteres sin espacios
    caracteres_sin_espacios = len(contenido.replace(' ', '').replace('\n', ''))
    
    # 7. Contar palabras agudas, esdrujulas y con mas de 4 vocales
    palabras_agudas = 0
    palabras_esdrujulas = 0
    palabras_mas_4_vocales = 0
    
    for palabra in palabras:
        palabra_limpia = limpiar_palabra(palabra)
        if palabra_limpia:  # Solo contar si la palabra no esta vacia
            if es_aguda(palabra_limpia):
                palabras_agudas += 1
            if es_esdrujula(palabra_limpia):
                palabras_esdrujulas += 1
            if contar_vocales(palabra_limpia) > 4:
                palabras_mas_4_vocales += 1
    
    # 8. Mostrar todos los resultados de forma organizada
    print("\n" + "="*50)
    print(f"ESTADISTICAS DEL ARCHIVO: {nombre_archivo}")
    print("="*50)
    print(f"Lineas:                    {cantidad_lineas}")
    print(f"Palabras:                  {cantidad_palabras}")
    print(f"Caracteres:                {cantidad_caracteres} (con espacios)")
    print(f"Caracteres:                {caracteres_sin_espacios} (sin espacios)")
    print("-"*50)
    print(f"Palabras agudas:           {palabras_agudas}")
    print(f"Palabras esdrujulas:       {palabras_esdrujulas}")
    print(f"Palabras con mas de 4 vocales: {palabras_mas_4_vocales}")
    print("="*50)
    
except FileNotFoundError:
    print(f"\nERROR: No se encontro el archivo '{nombre_archivo}'")
    print("Asegurate de que el archivo este en la misma carpeta que este programa.")
except Exception as e:
    print(f"\nERROR al leer el archivo: {e}")

