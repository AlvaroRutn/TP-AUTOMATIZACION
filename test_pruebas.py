import pytest
from triangulosPrueba import tipo_triangulo, tipoTriangulo

#R1: C1 = Si alguno de los valores es 0 o negativo
@pytest.mark.parametrize("a,b,c", [
    (0, 1, 1), (-1, 2, 3), (3, 0, 3), (1, 2, -2)
])
def test_r1_invalid_non_positive(a,b,c):
    assert tipo_triangulo(a,b,c) == tipoTriangulo.invalido

#R2: C1 = Sí, C2 = No (no cumple desigualdad triangular) -> INVALID
@pytest.mark.parametrize("a,b,c", [
    (1, 2, 3),  # 1+2 = 3
    (2, 2, 4),  # 2+2 = 4
    (5, 1, 6),  # 1+5 = 6
    (5, 4, 8)   # 5+4 > 8 -> cumple con desigualdad triangular
])
def test_r2_invalid_triangle_inequality(a,b,c):
    assert tipo_triangulo(a,b,c) == tipoTriangulo.invalido

#R3: C1 = Sí, C2 = Sí, C3 = Sí -> EQUILATERAL
@pytest.mark.parametrize("a,b,c", [
    (1, 1, 1), (5,5,5), (10,10,10)
])
def test_r3_equilateral(a,b,c):
    assert tipo_triangulo(a,b,c) == tipoTriangulo.equilatero

#R4: C1 = Sí, C2 = Sí, C3 = No, C4 = Sí -> ISOSCELES
@pytest.mark.parametrize("a,b,c", [
    (3,3,2), (3,2,3), (2,3,3),  # permutaciones
    (5,4,5)
])
def test_r4_isosceles(a,b,c):
    assert tipo_triangulo(a,b,c) == tipoTriangulo.isosceles

#R5: C1 = Sí, C2 = Sí, C3 = No, C4 = No -> SCALENE
@pytest.mark.parametrize("a,b,c", [
    (2,3,4), (4,5,6), (7,8,9)
])
def test_r5_scalene(a,b,c):
    assert tipo_triangulo(a,b,c) == tipoTriangulo.escaleno

#R6: Valores no numéricos o vacios
@pytest.mark.parametrize("a,b,c", [
    ("a", 1, 2), (1, "b", 2), (1, 2, "c"),
    (None, 1, 2), (1, None, 2), (1, 2, None), (" ", 1, 2), (" ", " ", " "), (2,2,2)
])
def test_r6_invalid_non_numeric(a,b,c):
    assert tipo_triangulo(a,b,c) == tipoTriangulo.invalido
