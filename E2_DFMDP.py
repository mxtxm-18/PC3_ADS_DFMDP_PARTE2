# DFMDP
# Condicionales en Python
# Ejercicio para comprobacion de contraseña 

contra = "botecitoybotecita"
password = input("Introduzca la contraseña: ")
if contra == password.lower():
    print("La contaseña coincide")
else:
    print("La contraseña no coincide")