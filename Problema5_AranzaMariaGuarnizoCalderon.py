#Nombre del estudiante: ARANZA MARIA GUARNIZO CALDERON
# Grupo: 735
# Programa: INGENIERIA  ELECTRONICA 
# Codigo fuente: Autoria propia 
# Matriz con los datos de los trabajadores
trabajadores = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 8, 9, 8, 8],
    ["Carlos", 7, 8, 8, 7, 8],
    ["Maria", 10, 9, 8, 8, 8]
]


# Funcion para calcular las horas y clasificar la jornada
def calcular_jornada(trabajador):

    total = sum(trabajador[1:6])

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion


# Mostrar los resultados
print("REPORTE DE HORAS TRABAJADAS")
print("--------------------------------")

for trabajador in trabajadores:

    total, clasificacion = calcular_jornada(trabajador)

    print("Trabajador:", trabajador[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("--------------------------------")