#Funcoes sao blocos de código reutilizaveis que realizam
#uma tarefa específica. Em vez de escrever o mesmo código 
#várias vezes, criamos uma função e apenas a chamamos sempre que necessário. 

#Exemplo "real"
#Imagine que você tem que calcular o imposto de vários produtos em uma loja. 
#em vez de repetir a mesma conta varias vezes, você pode criar uma função
#chamada calcular_imposto() e usá-la sempre que precisar. 

# def saudacao(nome):
#     print(f"Olá, {nome}! Bem vindo ao curso de Python.")

# saudacao("Maria")

# Retorno de valores

# def somar (a, b, c):
#     return a + b + c

# Chamando a função e armazenando o resultado
# resultado = somar(5,3,5)
# print(f"A soma é {resultado}")


def calcular_media (n1,n2,n3):
    media = (n1+n2+n3)/3
    return media


resultado = calcular_media(8,9,10)
print(f"O resultado é {resultado}")