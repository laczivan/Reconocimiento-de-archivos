
print("Inicio: variables")
#var = int(input("Escribe un mensaje numerico"))

texto = input("Ingrese un mensaje de texto: ")
lista = [texto]
if(texto.__len__()>3):
    print("es mayor a 3 letras")
elif(texto.__len__()>2 and texto.__len__<3):
    print("Es mayor a 2 letras")
else:
    print("No es una palabra mayor a 1 caracter")
    
for i in texto:
    lista.append(i)   
    
for i in lista:
    print(i)
