# DFMDP
# Condicionales en Python
# Programa para verificar si se tiene que tributar o no 
edad = int(input("Ingresa tu edad: "))
salario = float(input("Ingresa tus salario mensual (En quetzales): "))
if edad > 16 and salario >= 4000:
    print("Tienes que pagar impuesto...")
else:
    print("No tienes que pagar impuesto...")