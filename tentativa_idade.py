idade = 23
tentativas = 0 
limite = 4
tentativa = 0
 

while tentativas < limite: 
     tentativa = int(input("Adivinhe quantos anos eu tenho: "))
     tentativas += 1 #conta a tentativa 

     if tentativa < idade: 
          print("tenho mais")
     elif tentativa > idade:
          print("Tenho menos")
     else: 
          print(f"Você acertou minha idade!!! Você tentou {tentativas} vez(es).")
          break  #encerra o jogo se acertar 
        
if tentativa != idade: 
     print("Suas tentativas acabaram! Tente novamente mais tarde")       
