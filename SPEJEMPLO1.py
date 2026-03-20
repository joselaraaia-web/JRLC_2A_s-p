#Edad=aact-anac
#Declara variables 
anac=0
aact=0
#Datos de salida
edad=0
#Solisita los datos
aact=int(input("Dame el año actual:"))
anac=int(input("Dame el año de nacimiento:"))
#Calcula la edad
edad=aact-anac
#Mostrar los resultados
print(f"Si nacistes en el año {anac} en el año {aact} tendras {edad} años")