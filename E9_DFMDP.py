# DFMDP
# Condicionales en Python
# Programa para calcular el pago dependiendo la edad

edad = int(input("Ingresa tu edad: "))
# Decisión del precio en función de la edad
if edad < 4:
    precio = 0
elif edad <= 18:
    precio = 35
else:
    precio = 55
# Mostrar precio
print("El precio de tu entrada es Q.", precio )