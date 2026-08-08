#Declaramos la funcion cargar_archivofuente, el cual recibe un unico parametro que es la ruta del archivo a procesar
def cargar_archivo_fuente(ruta_archivo):
    try:
        
        #Abre el archvvo en modo lectura/read ("r") utilizando la codificacion utf-8
        #with lo que hace es que cierra el archivo al terminar el bloque
        #finalmente todo eso lo renombra como f
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            #AQui lee todo el archivo y guarda su contenido como una cadena de strings e nuestra variable contenido
            contenido = f.read()
    #Capturamos algunas excepciones, la primera con FilenotFoundError si el archivo no se encontro
    except FileNotFoundError:
        print(f"Error, el archivo '{ruta_archivo}'no existe")
        return
    #Capturamos una excepcion si no se puede leer el archivo con IOError
    except IOError:
        print(f"No se puede leer el archivo")
        return
    
    #Inicializamos las variables linea y columna en 1
    linea =1
    columna =1
    
    #Inicia un bucle que itera secuencialmente sobre la cadena contenido, y extrae un unico caracter a la vez
    for caracter in contenido:
        
        #evalua si el caracter es un salto de linea
        if caracter == "\n":
            #Representa en texto el salto de linea sin provocar un salto real
            simbolo = "\\n"
            
        #Evalua si el caracter es una tabulacion
        elif caracter == "\t":
            #Representa en texto la tabulacion
            simbolo = "\\t"
            
        #Evalua si el caracter es un especio en blanco
        elif caracter == " ":
            #Asigna el espacio entre comillas simples para diferenciarlo
            simbolo = "' '" 
            
        #Captura cualquier otro caracter como letras numeros etc
        else:
            #Conserva el caracter original tal como fue leido
            simbolo =caracter
            
            #Imprime la posicion exacta de la linea y columna junto con su simbolo
        print(f"Linea {linea}, Columna{columna}: {simbolo}")
        
        #Comprobamos si el caracter es un salto de linea para actualizar la matriz de coordenadas
        if caracter == "\n":
            #incrementa en 1 el contador de lineas
            linea +=1
            #reinicia el contador de columna
            columna = 1
        else:
            columna +=1
            
if __name__ == "__main__":
    ruta = input("Introduce la ruta del archivo (.src o .txt): ")
    #invoca la funcion declarada pasandole la ruta capturada desde el teclado
    cargar_archivo_fuente(ruta)