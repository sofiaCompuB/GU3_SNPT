#SNPT SOFIA NOHEMY PATZAN
#ej3
#Simulación de errores en logs (bucle for)
print("sofia patzan")

#hacemos el print del sistema
print("Simulación de errores en logs")
#pedimos al usuarios los errores
e = int(input("cuantos errores desea disimular: "))
#usamos un for para repetir desde 1 hasta el numero ingresado 
for i in range(1, e + 1):
#hacemos el print por si se detecto un fallo 
    print(f"error{i} fallo detectado ")
