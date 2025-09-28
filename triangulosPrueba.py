

from enum import Enum

#Informacion a tener en cuenta

    #Particiones Validas: Valores positivos ENTEROS
    #Particiones Invalidas: Algún valor 0 o negativo, no numerico, vacio y no cumple desigualdad triangular



class tipoTriangulo(str, Enum):
    equilatero = "equilatero"
    isosceles = "isosceles"
    escaleno = "escaleno"
    invalido = "invalido"

def tipo_triangulo(a: int, b: int, c: int) -> tipoTriangulo:
    """
    Retorna el tipo de triángulo dado a,b,c (lados enteros).
    Reglas:
      
Lados deben ser > 0
Debe cumplirse la desigualdad triangular: cada lado < suma de los otros dos
Si los 3 lados iguales => EQUILATERAL
Si 2 lados iguales => ISOSCELES
Si los 3 diferentes => SCALENE
"""

    ladosTriangulo = (a, b, c)
    for s in ladosTriangulo:
        # Verificar si es una cadena vacía
        if  isinstance(s, str) and s.strip() == "":
            print("No se aceptan valores vacíos")
            return tipoTriangulo.invalido
        
        # Verificar que sea entero
        if not isinstance(s, int):
            print("Los lados deben ser números enteros")
            return tipoTriangulo.invalido
        
        # Verificar que sea positivo
        if s <= 0:
            print("Los lados deben ser mayores que 0")
            return tipoTriangulo.invalido

    # Desigualdad triangular
    x, y, z = sorted(ladosTriangulo)
    if x + y <= z:
        print("No cumple la desigualdad triangular")
        return tipoTriangulo.invalido
    
    if a == b == c:
        print("El triángulo es equilátero")
        return tipoTriangulo.equilatero
    if a == b or b == c or a == c:
        print("El triángulo es isósceles")
        return tipoTriangulo.isosceles
    print("El triángulo es escaleno")
    return tipoTriangulo.escaleno
