# Paso 1: Solicitar al usuario las medidas de la pieza de mueble cms

medidas_en_cms = float (input("Por favor, ingresar las medidas de la pieza del mueble (en cms): "))

# Paso 2: Convertir las medidas de centrimetros a pulgadas

medida_en_pulgadas = medidas_en_cms / 2.54

# Paso 3: Mostrar las medidas convertidas en pulgadas al usuario

print("Las medidas de la pieza del mueble en pulgadas son:", medida_en_pulgadas)

# Fin del programa