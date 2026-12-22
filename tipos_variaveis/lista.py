# Declaração

minha_lista = [1,2,3,4,5, "rocketseat", True, False]
#Exibindo lista
print("Minha lista de exemplo:", minha_lista)

#Exibindo os elementos da lista
minha_lista[0]= "python"
print("minha_lista[0]:",minha_lista[0])
print("minha_lista[5]:",minha_lista[5])

print(minha_lista[1:7])
print(minha_lista[:6])
print(minha_lista[2:])
# Metodos de lista

#Método append(): Adiciona elementos ao final da lista
minha_lista.append(6)
print("Após append(6):", minha_lista)

#Método index -> retorna o indice do valor especificado
indice = minha_lista.index(6)
print("Inidice do elemento 6:",indice)

#Método insert: insere um elemento em um indice especifico
minha_lista.insert(2, "10")
print("Após o insert(2,10):", minha_lista)

#Método pop-> remove e retorna o elemento de um indice específico
elemento_removido= minha_lista.pop(3)
print("Elemento removido:", elemento_removido)
print("Após pop:", minha_lista)

#Método remove-> remove o primeiro elemento especificado
minha_lista.remove(True)
print("Lista após o remover o True:", minha_lista)

#Método sort -> serve para organizar a lista
minha_lista.sort()
print("Após sort:", minha_lista)
#Só consegue organizar uma lista com o mesmo tipo de variavel