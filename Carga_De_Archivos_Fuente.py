from enum import Enum
from dataclasses import dataclass

#2.1. Uso de Enum (enum.Enum) para definir las categorías de tokens (KEYWORD, IDENTIFIER, NUMBER, OPERATOR, ERROR).
class TokenType(Enum):
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"
    OPERATOR = "OPERATOR"
    ERROR = "ERROR"

#2.2. Uso de dataclass para crear la estructura inmutable Token.
@dataclass(frozen=True)
class Token:
    tipo: TokenType
    valor: str
    linea: int
    columna: int

#funcion para cargar archivo y generar tokens
def cargar_archivo_fuente(ruta_archivo):
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            contenido = f.read()
    except FileNotFoundError:
        print(f"Error, el archivo '{ruta_archivo}' no existe")
        return []
    except IOError:
        print("No se puede leer el archivo")
        return []

    tokens = []
    linea = 1
    columna = 1

    for caracter in contenido:
        # Clasificacion basica del token segun el carcter
        if caracter.isalpha():  #letras o palabras clave
            tipo = TokenType.IDENTIFIER
        elif caracter.isdigit():  # numeros
            tipo = TokenType.NUMBER
        elif caracter in ["+","-","*","/","=","(",")"]:  
            tipo = TokenType.OPERATOR
        elif caracter in [" ","\t","\n"]:  #espacios y saltos
            if caracter == "\n":
                linea += 1
                columna = 1
            else:
                columna += 1
            continue
        else:  # cualquier otro símbolo 
            tipo = TokenType.ERROR

        #2.3. Atributos fundamentales: tipo, valor (lexema), linea y columna
        token = Token(tipo=tipo, valor=caracter, linea=linea, columna=columna)
        tokens.append(token)

        #actualizar posicion
        if caracter == "\n":
            linea += 1
            columna = 1
        else:
            columna += 1

    return tokens

if __name__ == "__main__":
    ruta = input("Introduce la ruta del archivo (.src o .txt): ")
    lista_tokens = cargar_archivo_fuente(ruta)

    #mostrar los tokens generados
    for t in lista_tokens:
        print(t)
