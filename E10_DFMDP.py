# DFMDP
# Condicionales el Python
# Programa para la pizzeria Pequeño Cesar
# Presentación del menú con los tipos de pizza
print("*/*/*/ BIENVENIDO A LA PIZZERIA PEQUEÑO CESAR /*/*/*")
print("**** Tipos de Pizza ****")
print("1. Vegetariana")
print("2. No Vegetariana")
tipo = input("Introduce el número correspondiente al tipo de pizza que quieres:")
# Decisión sobre el tipo de pizza
if tipo == "1":
    print("INGREDIENTES DE PIZZA VEGETARIANA")
    print("1. Pimiento")
    print("2. Tofu")
    ingrediente = input("Introduce el ingrediente que deseas: ")
    print("Pizza vegetariana con mozzarella, tomate y ", end="")
    if ingrediente == "1":
        print("pimiento")
    else: 
        print("tofu")
else:
    print("INGREDIENTES DE PIZZA NO VEGETARIANA")
    print("1. Peperoni")
    print("2. Jamon")
    print("3. Salmon")
    ingrediente = input("Introduce el ingrediente que deseas: ")
    print("Pizza no vegetarina con mozarrella, tomate y ", end="")
    if ingrediente == "1":
        print("peperoni")
    elif ingrediente == "2":
        print("jamón")
    else:
        print("salmón")

