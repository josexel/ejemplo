edad = int(input("Escriba su edad "))

if edad >= 0 and edad <= 11:
    print("Es niño")

elif edad >=12 and edad<=17:
    print("Es un adolescente")

elif edad >=18 and edad <=59:
    print("Es un adulto")

else:
    print("Es un adulto mayor")
    