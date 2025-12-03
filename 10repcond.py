#União de Conceitos

#Todas as estruturas podem ser usadas separadamente, mas 
#em um programa "real", vamos unindo todas essas estruturas
#para criarmos os cenários que precisamos para resolver um problema!

#Exemplo: 

#Você quer saber se em uma palavra contém a letra Y

palavra = "MARIA"

for letra in palavra: 
    if letra == "A":
        print("Essa palavra tem a letra A!")

palavra = "MARIA"
letra_procurada = "R" 
 
for letra in letra_procurada: 
 if letra == letra_procurada: 
    print ("Essa palavra tem a letra", letra_procurada)