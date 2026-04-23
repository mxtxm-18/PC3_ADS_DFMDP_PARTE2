# DFMDP
# Condicionales en Python
# Programa para verificar el genero y colocar en grupo 

nombre = input("Cual es tu nombre:  ")
sexo = input("Cual es tu sexo (Mujer o Hombre): ")
if sexo == "Mujer":
    if nombre.lower() < "m":
        grupo = "A"
    else:
        grupo = "B"
else:
    if nombre.lower() > "h":
        grupo = "A"
    else:
        grupo = "B"
print("Tu grupo es " + grupo)