# EJERCICIOS_MATEMATICAS_DISCRETAS
1. Calculadora General de Permutaciones
Este programa permite calcular el número de permutaciones posibles al seleccionar r elementos de un conjunto de p elementos distintos, considerando que el orden de los elementos sí importa.
El programa solicita al usuario los valores de p y r, verificando que sean válidos (no negativos y que r≤p). 
Para realizar el cálculo, se implementan dos funciones principales:
factorial(): calcula el factorial de un número.
permutacion(): aplica la fórmula de permutaciones utilizando los factoriales calculados.

De esta forma, el programa muestra tanto el factorial de p como la cantidad total de permutaciones posibles.
A nivel de eficiencia podria verse limitado ya que la funcion de factorial se podria acortar usando la libreria de math, pero preferi hacerlo manual como prueba

2. Distribución de Objetos en Cajas
Este programa calcula la cantidad de formas de distribuir objetos en cajas según diferentes condiciones establecidas por el usuario.
Inicialmente, el programa permite seleccionar:

Si los objetos son idénticos o distintos.
Si las cajas pueden estar vacías o no vacías.
Si existe o no un límite máximo de objetos por caja.

A partir de estas opciones, el programa utiliza distintos métodos matemáticos para calcular el número de distribuciones posibles.

Caso 1: Objetos idénticos y cajas vacías permitidas

Caso 2: Objetos idénticos y cajas no vacías

Caso 3: Objetos distintos y cajas vacías permitidas

Caso 4: Objetos distintos y cajas no vacías

Caso 5: Distribución con límite superior por caja

Funciones implementadas
factorial(): calcula factoriales.
combinacion(): calcula combinaciones.
exponencial(): calcula potencias.
stirling(): calcula números de Stirling de segunda especie mediante recursión.
limitacion(): aplica inclusión-exclusión para distribuciones con límite superior.


Igualmente los resultados estan dentro de los codigos, junto a explicaciones mas avanzadas 
