def main():
    print("Calculadora general de permutaciones")
    #Diseñe un while true, para que se repita si no se cumplen las condiciones de la permutacion
    while True:
        p = int(input("Ingrese el valor de P: "))
        r = int(input("Ingrese el valor de r:"))
    
        if p<0:
            print("P tiene que ser mayor que 0")
        elif r<0:
            print("r tiene que ser mayor que 0")
        elif r>p:
            print("r tiene que ser menor o igual a P")
        else:
            break
    print(p, "factorial es:", factorial(p))
    print("Las posibles permutaciones de",p,"y",r,"son:")
    permutacion(p,r)

#       FUNCIONES
# Defini una funcion llamada factorial para calcular el factorial de un numero (Valga la redundancia)
#  entiendo que podria importarla desde una libreria pero para aumentar el nivel decidi hacerla casera
def factorial(entrada):
    resultado = 1
    for i in range(1, entrada+1):
        resultado *=i
    return resultado

#   La permutacion utiliza la funcion de factorial para poder anotar la formula, pero creo que no es tan necesa
def permutacion(p,r):
    permutaciones = factorial(p)/(factorial(p-r))
    print(permutaciones)

#   CASOS DE PRUEBA
pruebas_permutaciones = [
    {"p": 5, "r": 2, "resultado": 20.0},
    {"p": 6, "r": 3, "resultado": 120.0},
    {"p": 7, "r": 4, "resultado": 840.0},
    {"p": 10, "r": 2, "resultado": 90.0},
    {"p": 8, "r": 8, "resultado": 40320.0}
]

#   EXTRA:
#   En la salida el numero va a salir junto a un .0, esto es debido a que el numero es impreso como un float
#  podria cambiarlo para que salga sin el .0, pero creo que es una buena demostracion que las funciones estan bien hechas
#  porque el numero decimal esta bien hecho

#  Tambien creo que la eficiencia del codigo se veria afectada en gran escala al no implementar la importacion de la libreria math
#   Pero como su uso es unicamente demostrativo y la funcion que desarrolle funciona bien, me quedo satisfecho
main()