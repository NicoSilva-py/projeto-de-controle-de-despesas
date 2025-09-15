
lista =["melancia", "morango", "laranja", "uva", "pitanga"]

for item in lista:
    if item == "melancia":
        print(" Melancia! - Minha comida favorita!")
    elif item == "pitanga":
        print(f"{item}!- Eu não gosto tanto assim!")
    else:
        print(f"{item}!- Uma boa fruta!")

comida_favorita = "melancia"

comida = input("Digite minha comida favorita:  ")

while comida != comida_favorita:
    print(f" ERROU {comida} não é minha comida favorita! ")
    print("Tente novamente!")
    comida = input("Digite minha comida favorita:  ")

print("VOCÊ ACERTOU! Melancia é minha comida favorita!")