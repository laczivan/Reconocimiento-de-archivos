from enum import Enum
from dataclasses import dataclass
#importamos la libreria de tkinter
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

#Ddefinicion de datos tokentype y token
class TokenType(Enum):
    #como tal son las constantes para categorizar los elementos de cada lenguaje
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"
    OPERATOR = "OPERATOR"
    ERROR = "ERROR"
    
    
#uso de dataclass para crear la estructura inmutable token
@dataclass(frozen=True)
class Token:
    tipo: TokenType
    valor: str
    linea: int
    columna: int

#funcion que evalua caracter por caracter
def analizar_codigo_fuente(contenido: str) -> list[Token]:
    tokens = []
    linea = 1
    columna = 1

    for caracter in contenido:
        if caracter.isalpha():
            tipo = TokenType.IDENTIFIER
        elif caracter.isdigit():
            tipo = TokenType.NUMBER
        elif caracter in ["+", "-", "*", "/", "=", "(", ")"]:
            tipo = TokenType.OPERATOR
        elif caracter in [" ", "\t", "\n"]:
            if caracter == "\n":
                linea += 1
                columna = 1
            else:
                columna += 1
            continue
        else:
            tipo = TokenType.ERROR

        token = Token(tipo=tipo, valor=caracter, linea=linea, columna=columna)
        tokens.append(token)

        if caracter == "\n":
            linea += 1
            columna = 1
        else:
            columna += 1

    return tokens

#inicializador de la interfaz
class ClasificadorLexicoApp:
    def __init__(self, root):
        self.root = root
        #ventana principal configurando dimensiones y titulos
        self.root.title("Analizador lexico y matriz de clasificación 2x2")
        self.root.geometry("780x680")
        self.root.configure(padx=15, pady=15)

        #entrada de texto
        ttk.Label(root, text="Entrada de Código Fuente / Texto:", font=("Arial", 11, "bold")).pack(anchor="w", pady=(0, 5))

        frame_botones = ttk.Frame(root)
        frame_botones.pack(fill="x", pady=(0, 5))

        ttk.Button(frame_botones, text="Cargar desde Archivo", command=self.cargar_archivo).pack(side="left", padx=(0, 10))
        ttk.Button(frame_botones, text="Analizar y Mapear", command=self.ejecutar_analisis).pack(side="left")

        self.text_input = tk.Text(root, height=6, width=80, font=("Consolas", 10))
        self.text_input.pack(fill="x", pady=(0, 10))

        #matriz 2x2 de clasificación de resultados
        ttk.Label(root, text="Matriz de Clasificación 2x2 (Predominancia de Criterios):", font=("Arial", 11, "bold")).pack(pady=(0, 5))

        self.frame_matriz = tk.Frame(root)
        self.frame_matriz.pack()

        self.celdas = {}
        #asignaciun de cuadrantes segun categorías del motor
        self.crear_celda("Q1", "IDENTIFIERS\n(Letras / Variables)", 0, 0, "#cce5ff")
        self.crear_celda("Q2", "NUMBERS\n(Constantes Númericas)", 0, 1, "#d9f2d9")
        self.crear_celda("Q3", "OPERATORS\n(Símbolos +,-,*,/,=)", 1, 0, "#ffe6cc")
        self.crear_celda("Q4", "ERRORS\n(Caracteres Desconocidos)", 1, 1, "#ffcccc")

        # Tabla de Tokens Generados (Treeview)
        ttk.Label(root, text="Resultados Mapeados (Tokens Generados):", font=("Arial", 10, "bold")).pack(anchor="w", pady=(15, 5))

        columnas = ("Tipo", "Valor (Lexema)", "Línea", "Columna")
        self.tree = ttk.Treeview(root, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140, anchor="center")

        scrollbar = ttk.Scrollbar(root, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)

        frame_tabla = ttk.Frame(root)
        frame_tabla.pack(fill="both", expand=True)
        self.tree.pack(in_=frame_tabla, side="left", fill="both", expand=True)
        scrollbar.pack(in_=frame_tabla, side="right", fill="y")

    def crear_celda(self, id_celda, texto, fila, columna, color_fondo):
        frame = tk.Frame(self.frame_matriz, highlightbackground="gray", highlightthickness=1)
        frame.grid(row=fila, column=columna, padx=4, pady=4)

        lbl = tk.Label(frame, text=texto, bg=color_fondo, width=28, height=3, font=("Arial", 9))
        lbl.pack()
        self.celdas[id_celda] = {"label": lbl, "color_base": color_fondo}

    def cargar_archivo(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.src *.txt"), ("Todos los archivos", "*.*")])
        if ruta:
            try:
                with open(ruta, "r", encoding="utf-8") as f:
                    contenido = f.read()
                self.text_input.delete("1.0", tk.END)
                self.text_input.insert("1.0", contenido)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo leer el archivo: {e}")

    def ejecutar_analisis(self):
        contenido = self.text_input.get("1.0", tk.END).strip()
        if not contenido:
            messagebox.showwarning("Advertencia", "Ingrese texto o cargue un archivo para evaluar.")
            return

        #alimentar el motor de analisis con el texto
        tokens = analizar_codigo_fuente(contenido)

        #limpiar tabla de salidas previas
        for fila in self.tree.get_children():
            self.tree.delete(fila)

        #Llenar la interfaz con las instancias de token y contar ocurrencias
        conteo = {TokenType.IDENTIFIER: 0, TokenType.NUMBER: 0, TokenType.OPERATOR: 0, TokenType.ERROR: 0}

        for token in tokens:
            self.tree.insert("", "end", values=(token.tipo.value, repr(token.valor), token.linea, token.columna))
            if token.tipo in conteo:
                conteo[token.tipo] += 1

        #Clasificar en la matriz 2x2 evaluando cual cuadrante tiene mayor densidad de tokens
        cuadrante_dominante = "Q1"
        max_frecuencia = conteo[TokenType.IDENTIFIER]

        if conteo[TokenType.NUMBER] > max_frecuencia:
            max_frecuencia = conteo[TokenType.NUMBER]
            cuadrante_dominante = "Q2"
        if conteo[TokenType.OPERATOR] > max_frecuencia:
            max_frecuencia = conteo[TokenType.OPERATOR]
            cuadrante_dominante = "Q3"
        if conteo[TokenType.ERROR] > max_frecuencia:
            cuadrante_dominante = "Q4"

        self.resaltar_cuadrante(cuadrante_dominante)

    def resaltar_cuadrante(self, cuadrante_activo):
        for datos in self.celdas.values():
            datos["label"].config(bg=datos["color_base"], fg="black", font=("Arial", 9))

        celda_activa = self.celdas[cuadrante_activo]["label"]
        celda_activa.config(bg="#ffeb3b", fg="black", font=("Arial", 9, "bold"))

if __name__ == "__main__":
    ventana = tk.Tk()
    app = ClasificadorLexicoApp(ventana)
    ventana.mainloop()