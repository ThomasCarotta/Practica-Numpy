import numpy as np
# arr= np.array([1,2,3])
# print(arr+10)
# print('------------')
# matrix= np.array([[1,2,3],[4,5,6]])
# vector=np.array([1,0,1])
# print(matrix+vector)

#! ------------

# arr2=np.array([[1,2,3],[4,5,6]])

# print(f'Suma de elementos de la matriz: {arr2.sum()}')
# print(f'Media de la matriz: {arr2.mean()}')
# print(f'Maximo de la matriz: {arr2.max()}')
# print(f'Min de la matriz: {arr2.min()}')
# print(f'Desviacion estandar de la matriz: {arr2.std()}')
# print(f'Suma de fila de la matriz: {arr2.sum(axis=1)}') #!Axis=1 es para filas
# print(f'Suma de Columna de la matriz: {arr2.sum(axis=0)}') #!Axis=0 es para columnas


#! --- INDEXADO BOOLEANO ---

# arr=np.array([1,2,3,4,5,6])

# pares=arr[arr % 2==0]
# print(f'pares:{pares}')

# arr[arr>3]=0
# print(f'Array modificado: {arr}')

#! --- GENERACION ALEATORIA DE NUMEROS ---

# np.random.seed(42) #! Semilla para reproducibilidad, permite guardar los mismos numeros aleatorios

# array_aleatorio=np.random.rand(3,3)
# print(f'Array aleatorio: \n {array_aleatorio}')

# aleatorios_enteros=np.random.randint(0,10,size=(2,3))
# print(f'Array aleatorio entero: \n {aleatorios_enteros}')

#! --- practica ---

# matriz= np.array([[1,2,3],[4,5,6],[7,8,9]])
# vector=np.array([1,0,-1])

# resultadoSuma=matriz+vector
# print(f'Array suma: \n {resultadoSuma}')

# resultadoProducto=matriz*2
# print(f'Array producto: \n {resultadoProducto}')

# matrizAleatoria=np.random.randint(1,51,size=(5,5))
# print(f'Array aleatorio: \n {matrizAleatoria}')

# matrizAleatoria[matrizAleatoria>25] = 0
# print(f'Array mayores a 25: \n {matrizAleatoria}')

# print(f'Suma: {matrizAleatoria.sum()}')
# print(f'Media: {matrizAleatoria.mean()}')
# print(f'Desviacion estandar: {matrizAleatoria.std()}')

#! Crear un array random 3D y calcular estadisticas a lo largo de un eje especifico
array_3D=np.random.randint(1,10,size=(3,4,5))

print(f'Array 3D: \n {array_3D}')

print(f'Suma a lo largo del eje 0: \n{array_3D.sum(axis=0)}') 
print(f'Media a lo largo del eje 0: \n{array_3D.mean(axis=0)}')
print(f'Desviacion estandar a lo largo del eje 0: \n{array_3D.std(axis=0)}')


print(f'Suma a lo largo del eje 1: \n{array_3D.sum(axis=1)}')
print(f'Media a lo largo del eje 1: \n{array_3D.mean(axis=1)}')
print(f'Desviacion estandar a lo largo del eje 1: \n{array_3D.std(axis=1)}')

print(f'Suma a lo largo del eje 2: \n{array_3D.sum(axis=2)}') 
print(f'Media a lo largo del eje 2: \n{array_3D.mean(axis=2)}')
print(f'Desviacion estandar a lo largo del eje 2: \n{array_3D.std(axis=2)}')

