#SNPT SOFIA NOHEMY PATZAN
#ej5
#Visualización de puestos por departamento (bucles anidados)
print("sofia patzan")
#hacemos el print del sistema 
print("Visualización de puestos por departamento")
#hacemos el print de cuantos departamentos hay 
dep = int(input("cuantos departamentos hay?"))
#hacemos una lista donde se almacenara 
nom_dep = []
#hacemos un for para el bucle 
for i in range(dep):
#mostramos el numero usando i + 1
    nom = input(f"nombre departamento # {i + 1}")
#agregamos nombre departamento agregada anteriormente
    nom_dep.append(nom)
#solicitamos los puestos 
    p= int(input(f"cuantos puestos tiene {nom}? "))
#el print de la lista de puestos 
    print(f"puestos en {nom}: ")