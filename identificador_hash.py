import hashlib
#Definimos la función que procesará la evidencia digital
def id_forense(evidencia):
    
    #Creamos el objeto SHA-256 para generar la huella única (Hash)
    saca_id = hashlib.sha256()
    
    #Abrimos el archivo en modo Lectura Binaria (rb) para no alterar los datos
    with open (evidencia, "rb") as archivo:
        
        #aLeemos el archivo por bloques para no saturar la memoria RAM(si es muy pesado el archivo)
        for bloque in iter(lambda: archivo.read(4096), b""):
            
            #Entregamos el bloque al algoritmo para ir calculando el Hash
            saca_id.update(bloque)
            
    #Retornamos el resultado final en formato hexadecimal
    return saca_id.hexdigest()

#Interfaz de usuario para capturar la ruta del archivo
print("--- IDENTIFICADOR DE ID (HASH) ---")
archivo_a_revisar = input("Arrastra el archivo aquí o escribe su ruta:")

# Ejecutamos la función y mostramos la 'huella dactilar' digital
resultado = id_forense(archivo_a_revisar)
print(f"lA HUELLA O ID DIGITAL DE LA EVIDENCIA ES:  {resultado} ")
    
            
            