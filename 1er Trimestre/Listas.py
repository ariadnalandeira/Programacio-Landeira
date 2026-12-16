Llista = [2, "hola", 3.5]


print (Llista [0])
print (Llista [1])
print (Llista [2])


#Llista de llistes:
matriu = [[1, 11 ,111], [2, 22, 222]]
print (matriu [1][2])
print (matriu [0])


#Parts d'una Llista
Llista = [2, 3] + [4, 6, 9]
print (Llista [1:3])


# Reassignar un valor
Llista [2] = "GAT"
print (Llista)




    #   Lista actividad


Lista = ["T", "R", "W", "A", "G", "M", "Y", "E", "P", "D", "X", "B", "N", "J", "Z", "S", "Q", "V", "H", "L", "C", "K", "E"]
NDI = input("Por favor, introduzca su DNI: ")
numero = int(NDI[:8])
if NDI[8] == Lista[numero % 23]:
    print ("Dni correcto")
else:
    print ("Dni incorrecto")

