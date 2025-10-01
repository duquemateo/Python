cadena = (1,7,3,8,2,9,5,6,4,0)
num = int(input("Ingrese un numero: "))
if num in cadena:
    print("El numero",num, "se encuentra en la cadena en la posición.", cadena.index(num))