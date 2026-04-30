#SNPT SOFIA NOHEMY PATZAN
#ej4
#Simulación de carga de servidores (bucles anidados)
print("sofia patzan")

#se hace el print del sistema
print("Simulación de carga de servidores")
#pedimos al usuario la cantidad de servidores
ser= int(input("cuantos servidores desea simular? "))
#pedimos los procesos
pro = int(input("cuantos procesos por servidor?"))
#hacemos un for como el buche de los procesos y de servidores
for i in range(1, ser + 1):
    print(f"servidores# {i}:")
    for j in range(1, pro + 1):
        print(f"cargando proceso {j} ")