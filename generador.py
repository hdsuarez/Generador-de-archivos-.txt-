# ===============================
# GENERADOR DE ARCHIVOS
# ===============================

# Pedimos datos
nombre_archivo = input("Nombre del archivo (sin .txt): ")
contenido = input("Escribe el contenido: ")

# Creamos archivo
archivo = open(nombre_archivo + ".txt", "w")

# Escribimos contenido
archivo.write(contenido)

# Cerramos archivo
archivo.close()

print("✅ Archivo creado correctamente")