#SNPT SOFIA NOHEMY PATZAN
#ej2
#Lista de Tareas (bucle for)
print("sofia patzan")



#Hacemos el print de registro de tareas
print("registro de tareas")
#aca le pedimos al usuario la cantidad de tareas que desea ingresar
cantidad =  int(input("cuantas tareas quiere ingresar"))
#sehace la lista para almacenar las tareas
tareas = []
#usamos un for para para repetir desde 0
for i in range(cantidad):
    tarea = input(f"ingrese la tarea# {i + 1}:")
#agregamos append para la lista de tareas
    tareas.append(tarea)
#hacemos el print de las tareas registradas
    print("tareas registradas: ")

#usamos un bucle para recorrer e imprimir las tareas 
for i in range(len(tareas)):
    print (f"tarea { i +1}: {tareas[i]}")