
def main():
    print("Distribucion de objetos en cajas")
    # Me di cuenta que los los valores no tienen que ir especificamente por separado, 
    # ya que algunos valores se repetirian, 
    # entonces decidi plantearlo por etapas
    # por eso na caja puede tener objetos distintos o identicos, y puede ser vacia o no al mismo tiempo
    # El unico diferente es el del limite superior ya que no identifique como combinarlo, asi que si tiene limite superior funciona de manera individual
    print("Escoja el numero de la opción")
    print("Tipo de objetos:")
    print("1. Idénticos")
    print("2. Distintos")
    tipo = int(input("Opcion: "))
    
    print("\n¿Se permiten cajas vacías?")
    print("1. Sí")
    print("2. No")
    vacias = int(input("Opcion: "))
    
    print("\n¿Existe limite superior por caja?")
    print("1. Sí")
    print("2. No")
    limite = int(input("Opcion: "))

    n = int(input("\nNúmero de objetos (n): "))
    k = int(input("Número de cajas (k): "))
    
    if limite == 1: 
        m = int(input("Ingrese el límite de objetos por caja: "))
        resultado = limitacion(n, k, m)
        print("\nEl resultado con límite superior es:", resultado)

    else:
    
        if tipo == 1 and vacias == 1:
            print("\nEl resultado de la combinacion de objetos identicos en cajas que pueden ser vacias es:")
            print(combinacion(n+k-1,n))
        elif tipo == 1 and vacias == 2:
            print("\nEl resultado de la combinacion de objetos identicos en cajas que NO pueden ser vacias es:")
            print(combinacion(n-1,n-k))

        elif tipo == 2 and vacias == 1:
            print("\nEl resultado de la combinacion de objetos distintos en cajas que pueden ser vacias es:")
            print(exponencial(k,n))
        elif tipo == 2 and vacias ==2:
            print("\nEl resultado de la combinacion de objetos distintos en cajas que NO pueden ser vacias es:")
            print((stirling(n,k)*factorial(k)))
        #   como tal la funcion stirling no es suficiente, ya que tengo que distinguir cada caja, por lo que 
        #   la multiplico por el factorial del numero de cajas


#       FUNCIONES

# La funcion factorial es exactamente la misma a la del archivo de calculadora general de permutaciones, no hay mucho que decir
def factorial(entrada): 
    resultado = 1
    for i in range(1, entrada+1):
        resultado *=i
    return resultado

#   La funcion combinacion es muy parecida a permutacion, solo que ademas se divide por el factorial de r
def combinacion(p,r):
    Opciones = factorial(p)/(factorial(r)*factorial(p-r))
    return Opciones


def exponencial(numero, potencia):
    valor = numero ** potencia
    return valor
    #Me di cuenta que no era necesario hacer una funcion y que simplemente podia escribir la potencia donde debe salir, pero me parecio chistoso asi que lo dejo asi JASJAJSAJSJASJ

#   La funcion stirling se usa cuando son objetos distintos en cajas que no son vacias
def stirling(n,k):
    if n == k: return 1 #Si es la misma cantidad de objetos que de cajas solo existe una forma de organizar
    if k == 0: return 0 #Si no hay grupos no se organiza
    return k * stirling(n-1, k) + stirling(n-1, k-1)    
    #Esta es una funcion recursiva donde se hace la funcion varias veces hasta que k es igual a 0, asi termina
    # La funcion me explica de cuantas formas puedo dividir n objetos distintos en exactamente k subconjuntos no vacios
def limitacion(n, k, m):
    total = 0
    for j in range(k + 1):
        if n - j * (m + 1) < 0:
            break
        signo = (-1) ** j
        formas = combinacion(k, j) * combinacion(n - j*(m+1) + k - 1, k - 1)
        total += signo * formas
    return total

#   CASOS DE PRUEBA
pruebas_distribucion = [

    # Objetos idénticos - cajas vacías permitidas
    {
        "n": 5,
        "k": 3,
        "tipo": "identicos",
        "vacias": True,
        "resultado": 21.0
    },

    {
        "n": 4,
        "k": 2,
        "tipo": "identicos",
        "vacias": True,
        "resultado": 5.0
    },

    # Objetos idénticos - cajas no vacías
    {
        "n": 5,
        "k": 3,
        "tipo": "identicos",
        "vacias": False,
        "resultado": 6.0
    },

    {
        "n": 7,
        "k": 4,
        "tipo": "identicos",
        "vacias": False,
        "resultado": 20.0
    },

    # Objetos distintos - cajas vacías permitidas
    {
        "n": 3,
        "k": 2,
        "tipo": "distintos",
        "vacias": True,
        "resultado": 8.0
    },

    {
        "n": 4,
        "k": 3,
        "tipo": "distintos",
        "vacias": True,
        "resultado": 81.0
    },

    # Objetos distintos - cajas no vacías
    {
        "n": 3,
        "k": 2,
        "tipo": "distintos",
        "vacias": False,
        "resultado": 6.0
    },

    {
        "n": 4,
        "k": 2,
        "tipo": "distintos",
        "vacias": False,
        "resultado": 14.0
    },

    # Con límite superior
    {
        "n": 7,
        "k": 4,
        "limite": 2,
        "resultado": 4.0
    },

    {
        "n": 6,
        "k": 3,
        "limite": 2,
        "resultado": 1.0
    }
]

#   EXTRA:
#   En la salida el numero va a salir junto a un .0, esto es debido a que el numero es impreso como un float
#   podria cambiarlo para que salga sin el .0, pero creo que es una buena demostracion que las funciones estan bien hechas
#   porque el numero decimal esta bien hecho
#   Tambien creo que la eficiencia del codigo se veria afectada en gran escala al no implementar la importacion de la libreria math 
#   y al usar funciones recursivas (que creo que en eficiencia no son las mejores) 
#   Pero como su uso es unicamente demostrativo y la funcion que desarrolle funciona bien, me quedo satisfecho
main()