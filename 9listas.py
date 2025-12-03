#listas e Tuplas 

#Tipos de dados que armazenam múltiplos valores, mas tem diferenças importantes: 

#Listas: 
#Definida entre colchetes [] e pode armazenar diferentes tipos de dados. 

# frutas = ["maçã","banana","laranja"]
# numeros = [1,2,3,4,5]
# misturada = ["Python", 3.14, True]

#Adicionando elementos à lista

# append(): adiciona um item ao final 
# insert(): adiciona um item em uma posição específica 

# numeros = [1,2,3]
# print (numeros)

# numeros.append(4)
# print(numeros) #[1,2,3,4]

# numeros.insert(1,10) #(posição, valor)
# print(numeros)  #[1,10,2,3,4] (inseriu o 10 na posição 1)


#Removendo elementos da lista

# remove(): remove um item pelo valor
#pop(): remove um item pelo índice (ou o último item se nenhum índice for passado)

# frutas = ["maçã", "banana", "laranja", "uva"]
# frutas.remove("banana")
# print(frutas) #["maçã", "laranja"]

# frutas.pop(0)
# print(frutas)

# frutas.pop()
# print(frutas)


#Tuplas
#Tuplas são como listas, mas imutáveis. Elas são criadas com parênteses ().

#cores = ("vermelho", "azul", "verde")
#numeros = (1,2,3,4,5)

#Acessando elementos 
# print(cores[0]) #"vermelho"
# print(cores[-1])#"verde"

# #Tentando modificar uma tupla (Erro!)
# cores[1] = "amarelo" #isso gera um erro, pois tuplas são imutáveis!


#Convertendo entre lista e tupla
#Podemos converter uma tupla para uma lista e modificar os elementos.

# tupla = (1,2,3)
# lista = list(tupla) #Converte para lista
# lista.append(4)
# tupla = tuple(lista) #Converte de volta para tupla
# print(tupla) #(1,2,3,4)

#Quando usar tuplas?
# - Quando queremos garantir que os valores não sejam alterados. 
# - Para armazenar dados fixos como coordenadas, meses do ano, dias da semana, etc.

meses = ("Janeiro", "Fevereiro", "Março", "Abril")
print(meses[2]) #"Março"

