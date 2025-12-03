#Jogo de adivinhação

#No jogo, o usuário precisa adivinhar um número secreto.
#Ele pode tentar várias vezes até acertar. 

# numero_secreto = 10 #Convenção do Python
# tentativa = 0 

# while tentativa != numero_secreto: 
#     tentativa = int(input("Tente adivinhar um número de 1 a 10: "))

#     if tentativa < numero_secreto: 
#             print("O numero secreto é maior!")
#     elif tentativa > numero_secreto: 
# #             print("O numero secreto é menor!")
# #     else: 
# #             print("Parabéns, você acertou!")


numero_secreto = 2
tentativa = 0

while tentativa != 2:
        tentativa = int(input("Tente adivinhar o número secreto: ")) 

        if tentativa > numero_secreto: 
              print("O numero secreto é menor") 

        elif tentativa < numero_secreto: 
              print("O numero secreto é maior")      

        else: 
              print("Parabéns, você acertou.")


#adivinhando minha idade 


# idade_madu = 23
# tentativa = 0

# while tentativa != idade_madu:
#     tentativa = int(input("Adivinhe quantos anos eu tenho: "))

#     if tentativa < idade_madu: 
#      print("Tenho mais")
#     elif tentativa > idade_madu: 
#      print("Tenho menos")
#     else: 
#      print("Você acertou minha idade!!!")


         








