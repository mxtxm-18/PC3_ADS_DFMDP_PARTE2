# DFMDP
# Condicionales en Python
# Programa para preguntar al usuario su renta anual y muestre lo que tien que pagar

# Preguntar al usuario por la renta
renta = float(input("Ingresa tu renta anual (en quetzales): "))
# Condicional para determinar el tipo impositivo dependiendo de la renta
if renta < 10000:
    tipo = 5
elif renta < 20000:
    tipo = 15
elif renta < 35000:
    tipo = 20
elif renta < 60000:
    tipo = 30
else:
    tipo = 45
# Mostrar por pantalla el producto de la renta por el tipo impositivo
print("Tienes que cancelar Q.", renta * tipo / 100, sep='')