#SNPT SOFIA NOHEMY PATZAN
#ej1
#Registro de asistencia

#Hacemos el print de resgitro
print("sofia patzan")
print ("Registro de asistencia")
#Hacemos la variable que almacenara la cantidad que nos de el usuario
t_empleados = int(input("ingrese el numero de empleados "))
#el contador iniciara desde aca
contador = 0
#La lista que almacenara los nombres
asistentes = []

#Usaremos un while para el conteo de los empleados
while contador < t_empleados:
    nombre = input(f"ingreso de el nombre del emplado # {contador + 1}")

    asistentes.append(nombre)
# Hacemos el print por si el empleado se a registrado
    print(f"{nombre} ha si do registrado ")
    contador += 1

#Hacemos el print del listado completo de los empleados registrados
    print("listado completo ")
    for persona in asistentes:


        print("- " + persona)

