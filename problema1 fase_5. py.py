"""
programa: herramienta que permita evaluar el nivel de compromiso de casa sesion (problema 1)
estudiante: luisa mariela berrio gutierrez
curso: fundamentos de programacion
descripcion: una matriz almacena datos correspondientes a sesiones de clientes en una plataforma digital
"""



# matriz de de datos de sesiones de clientes
sesiones = [
    ["c001",250,12],
    ["c002",150,5],
    ["c003",40,2],
    ["c004",220,10],
    ["c005",90,4]
]

# funcion para clasificar el nivel de compromiso 
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8: 
        return "alto"
    
    elif duracion < 60 or clics < 3: 
        return "bajo"
    
    else: 
        return "medio"

# encabezado del informe 
print("=" * 50)
print("INFORME DE COMPROMISO DE LAS SESIONES DE CLIENTES")
print("=" * 50)

# recorrido de la matriz para evaluar cada sesion 
for sesion in sesiones:
    id_clientes = sesion [0]
    duracion = sesion [1]
    clics = sesion [2]
    nivel_compromiso = clasificar_compromiso(duracion, clics)

# ipresion de los resultados del informe
    print(f"Cliente: {id_clientes}")
    print(f"duracion de la sesion: {duracion} segundos")
    print(f"numero de clics: {clics}")
    print(f"nivel de compromiso: {nivel_compromiso}")
    print("-" * 50)

