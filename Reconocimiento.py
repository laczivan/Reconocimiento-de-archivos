palabra_fuente = input("Introduce una palabra: ")
#x = 10 + 20

tokens = palabra_fuente.split()
tokens_validados = []

print("Tokens en palabra:", tokens)

i = 0
while i < len(tokens):
    if tokens[i].isdigit():
        tokens_validados.append(("Numero", int(tokens[i])))
    elif tokens[i] in ("+", "-", "*", "/"):
        tokens_validados.append(("Operador", tokens[i]))
    elif tokens[i] == "=":
        tokens_validados.append(("Asignacion", tokens[i]))
    elif i + 1 < len(tokens) and tokens[i+1] == "=":
        tokens_validados.append(("Patron", tokens[i] + " ="))
        i += 1 
    else:
        tokens_validados.append(("Identificador", tokens[i]))
    i += 1

print("Tokens validados:", tokens_validados)
