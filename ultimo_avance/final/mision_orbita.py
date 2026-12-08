#Archivo: mision_orbita.py
#Curso: SOFT-01 Principios de Programación 1 - Sección SCP0
#Integrantes: Andrés Benavides Zeledón, Daniel Festa Mendieta
#Fecha: 08/12/2026
#Versión: 3.0
#Descripción: Sistema integrado que administra el ciclo completo de una
#misión de exploración espacial: preparación, autorización, viaje,
#exploración, evaluación del regreso y resultado final.
#Une en funciones los ejercicios 1 al 8 de los avances. La nave debe
#conservar combustible para regresar; si no puede, la tripulación queda
#varada y se estima cuántos días puede sobrevivir.

#Constantes
#Reglas de consumo del Avance 1 (se mantienen iguales)
#Reserva: toda mision debe transportar 10 unidades adicionales de combustible para emergencias.
CONSUMO_COMBUSTIBLE_DIA = 8
RESERVA_COMBUSTIBLE = 10
MARGEN_COMBUSTIBLE_MINIMO = 10
CONSUMO_OXIGENO_TRIPULANTE_DIA = 2
EMERGENCIA_OXIGENO = 5
CONSUMO_ENERGIA_DIA = 5
ENERGIA_EXPLORACION = 10
CONSUMO_PROVISIONES_TRIPULANTE_DIA = 1
PROVISIONES_ADICIONALES = 3

#Niveles de riesgo
MARGEN_RIESGO = 10
RIESGO_CRITICO = "CRÍTICO"
RIESGO_MODERADO = "MODERADO"
RIESGO_BAJO = "BAJO"

#Estados posibles de la misión
ESTADO_SIN_PREPARAR = "Sin preparar"
ESTADO_PREPARADA = "Preparada"
ESTADO_AUTORIZADA = "Autorizada"
ESTADO_NO_AUTORIZADA = "No autorizada"
ESTADO_EN_DESTINO = "En destino"
ESTADO_FALLIDA = "Fallida"
ESTADO_REGRESO_POSIBLE = "Regreso posible"
ESTADO_VARADA = "Tripulación varada"

#Incidentes que pueden ocurrir durante el viaje
INCIDENTE_NINGUNO = 1
INCIDENTE_FUGA_COMBUSTIBLE = 2
INCIDENTE_FUGA_OXIGENO = 3
INCIDENTE_FALLA_ENERGIA = 4
INCIDENTE_PERDIDA_PROVISIONES = 5

#Opciones de salida de los menús
OPCION_FINALIZAR = 11
OPCION_FINALIZAR_EXPLORACION = 4
OPCION_VOLVER = 4
MAX_ACTIVIDADES = 5

#Formato de salida
ANCHO_SEPARADOR = 15

#Estructuras de datos fijas
#Los nombres de los destinos deben almacenarse en una estructura que represente información fija.
#Cada destino conserva: nombre, días de ida, días de regreso y valor científico.
DESTINOS = ("Luna", "Marte", "Europa")

INFO_DESTINOS = (
    {"nombre": "Luna", "diasIda": 3, "diasRegreso": 3, "valorCientifico": 30},
    {"nombre": "Marte", "diasIda": 5, "diasRegreso": 5, "valorCientifico": 60},
    {"nombre": "Europa", "diasIda": 7, "diasRegreso": 7, "valorCientifico": 90},
)

#Actividades de exploración
#Analizar terreno: 8 de energía, 10 puntos.
#Recolectar muestra: 12 de energía y 2 provisiones, 20 puntos y una muestra.
#Realizar observación: 5 de energía, 8 puntos.
ACTIVIDADES = (
    {"nombre": "Analizar terreno", "energia": 8, "provisiones": 0, "puntos": 10, "muestras": 0},
    {"nombre": "Recolectar muestra", "energia": 12, "provisiones": 2, "puntos": 20, "muestras": 1},
    {"nombre": "Realizar observación", "energia": 5, "provisiones": 0, "puntos": 8, "muestras": 0},
)


#Funciones de entrada y validación
#Validar las decisiones principales del usuario y presentar mensajes comprensibles en consola.
def leerEnteroPositivo(mensaje, minimo):
    """
    Propósito: lee un número entero y lo vuelve a pedir hasta que sea válido.
    Parámetros: mensaje (str): texto que se le muestra al usuario.
                minimo (int): menor valor aceptado.
    Retorna: numero (int) mayor o igual que minimo.
    """
    numero = 0
    datoValido = False
    #Se usa while porque no se sabe cuántas veces se equivocará el usuario.
    while not datoValido:
        texto = input(mensaje).strip()
        #isdigit() evita que el programa se caiga si escriben letras.
        if texto.isdigit():
            numero = int(texto)
            if numero >= minimo:
                datoValido = True
            else:
                print(f"El valor debe ser mayor o igual que {minimo}.")
        else:
            print("Dato no válido. Ingrese un número entero.")
    return numero


def leerOpcion(mensaje, maximo, error):
    """
    Propósito: pide una opción entre 1 y el máximo indicado.
    Parámetros: mensaje (str): texto que se muestra.
                maximo (int): mayor opción permitida.
                error (str): mensaje cuando la opción se pasa del máximo.
    Retorna: opcion (int) entre 1 y maximo.
    """
    opcion = leerEnteroPositivo(mensaje, 1)
    while opcion > maximo:
        print(error)
        opcion = leerEnteroPositivo(mensaje, 1)
    return opcion


#Funciones de destinos: consulta, búsqueda y selección
#El usuario debe poder consultar los destinos y buscar uno por su nombre; el programa debe
#informar si el destino existe o no se encuentra registrado.
def mostrarDestinos():
    """
    Propósito: recorre la tupla de destinos y muestra la información de cada uno.
    Parámetros: ninguno (usa DESTINOS e INFO_DESTINOS).
    Retorna: None.
    """
    print(f"""
{"-" * ANCHO_SEPARADOR}
DESTINOS DISPONIBLES
{"-" * ANCHO_SEPARADOR}""")
    indice = 0
    while indice < len(DESTINOS):
        destino = INFO_DESTINOS[indice]
        print(f"{indice + 1}. {destino['nombre']} | Ida: {destino['diasIda']} días | "
              f"Regreso: {destino['diasRegreso']} días | "
              f"Valor científico: {destino['valorCientifico']} puntos")
        indice = indice + 1


#NO se puede usar el operador in ni index(): la búsqueda debe implementarse con un recorrido.
def buscarDestino(nombreBuscado):
    """
    Propósito: busca un destino por nombre con búsqueda secuencial,
               sin usar el operador in ni index().
    Parámetros: nombreBuscado (str): nombre escrito por el usuario.
    Retorna: posicion (int) del destino en DESTINOS, o -1 si no existe.
    """
    #Se pasa a minúsculas para que "marte" y "MARTE" también se encuentren.
    nombreNormalizado = nombreBuscado.strip().lower()
    indice = 0
    posicion = -1
    #El ciclo termina al llegar al final o apenas se encuentra el destino.
    while indice < len(DESTINOS) and posicion == -1:
        if DESTINOS[indice].lower() == nombreNormalizado:
            posicion = indice
        indice = indice + 1
    return posicion


def consultarDestinos():
    """
    Propósito: muestra los destinos y permite buscar uno por nombre.
    Parámetros: ninguno.
    Retorna: None.
    """
    mostrarDestinos()
    nombreBuscado = input("\nIngrese el nombre del destino a buscar: ")
    posicion = buscarDestino(nombreBuscado)

    if posicion == -1:
        print(f"El destino '{nombreBuscado.strip()}' no se encuentra registrado.")
    else:
        destino = INFO_DESTINOS[posicion]
        print(f"""
{"-" * ANCHO_SEPARADOR}
DESTINO ENCONTRADO
{"-" * ANCHO_SEPARADOR}
Destino: {destino['nombre']}
Viaje de ida: {destino['diasIda']} días
Viaje de regreso: {destino['diasRegreso']} días
Valor científico: {destino['valorCientifico']} puntos
{"-" * ANCHO_SEPARADOR}""")


def seleccionarDestino():
    """
    Propósito: muestra los destinos y pide al usuario elegir uno válido.
    Parámetros: ninguno.
    Retorna: indiceDestino (int): posición del destino en INFO_DESTINOS (0 a 2).
    """
    mostrarDestinos()
    opcion = leerOpcion("Seleccione el destino: ", len(DESTINOS), "Opción de destino no válida.")
    #El menú empieza en 1 pero la tupla empieza en 0.
    indiceDestino = opcion - 1
    return indiceDestino


#Funciones de preparación y autorización (Avance 1 y Ejercicio 5)
#Ejercicio 1: Calculo de recursos necesarios para una mision
#Combustible de ida y de regreso: 8 unidades por dia de viaje.
#Oxigeno: cada tripulante consume 2 unidades por dia mas 5 unidades de emergencia.
#Energia: 5 unidades por dia mas 10 unidades para la exploracion.
#Provisiones: cada tripulante consume 1 unidad por dia mas 3 unidades adicionales.
def calcularRecursosRequeridos(diasViaje, tripulantes):
    """
    Propósito: calcula los recursos que necesita la misión (reglas del Avance 1).
    Parámetros: diasViaje (int): días del viaje de ida.
                tripulantes (int): cantidad de tripulantes.
    Retorna: requeridos (dict) con combustibleIda, combustibleRegreso,
             combustibleTotal, oxigeno, energia y provisiones.
    """
    combustibleIda = diasViaje * CONSUMO_COMBUSTIBLE_DIA
    #El regreso dura lo mismo que la ida.
    combustibleRegreso = diasViaje * CONSUMO_COMBUSTIBLE_DIA
    combustibleTotal = combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE
    oxigenoRequerido = diasViaje * tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA + EMERGENCIA_OXIGENO
    energiaRequerida = diasViaje * CONSUMO_ENERGIA_DIA + ENERGIA_EXPLORACION
    provisionesRequeridas = (diasViaje * tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA
                             + PROVISIONES_ADICIONALES)
    requeridos = {
        "combustibleIda": combustibleIda,
        "combustibleRegreso": combustibleRegreso,
        "combustibleTotal": combustibleTotal,
        "oxigeno": oxigenoRequerido,
        "energia": energiaRequerida,
        "provisiones": provisionesRequeridas,
    }
    return requeridos


#Estado de la misión
#El combustible requerido para regresar debe conservarse explícitamente, ya que se utiliza en
#diferentes etapas.
def prepararMision():
    """
    Propósito: solicita los datos de una nueva misión y crea su estado.
    Parámetros: ninguno.
    Retorna: mision (dict) con todas las claves de la tabla de estructuras.
    """
    print(f"""
{"-" * ANCHO_SEPARADOR}
PREPARAR NUEVA MISIÓN
{"-" * ANCHO_SEPARADOR}""")
    nombre = input("Nombre de la misión: ").strip()
    while nombre == "":
        print("El nombre no puede quedar vacío.")
        nombre = input("Nombre de la misión: ").strip()

    tripulantes = leerEnteroPositivo("Cantidad de tripulantes: ", 1)
    indiceDestino = seleccionarDestino()
    destino = INFO_DESTINOS[indiceDestino]
    combustible = leerEnteroPositivo("Combustible disponible: ", 0)
    oxigeno = leerEnteroPositivo("Oxígeno disponible: ", 0)
    energia = leerEnteroPositivo("Energía disponible: ", 0)
    provisiones = leerEnteroPositivo("Provisiones disponibles: ", 0)

    requeridos = calcularRecursosRequeridos(destino["diasIda"], tripulantes)

    #El combustible de regreso se guarda aparte porque se usa al autorizar,
    #durante el viaje y al verificar el regreso.
    mision = {
        "nombre": nombre,
        "tripulantes": tripulantes,
        "destino": destino["nombre"],
        "diasViaje": destino["diasIda"],
        "diasRegreso": destino["diasRegreso"],
        "combustible": combustible,
        "combustibleIda": requeridos["combustibleIda"],
        "combustibleRegreso": requeridos["combustibleRegreso"],
        "oxigeno": oxigeno,
        "energia": energia,
        "provisiones": provisiones,
        "diasTranscurridos": 0,
        "puntos": 0,
        "muestras": 0,
        "actividades": 0,
        "exploracionRealizada": False,
        "regresoVerificado": False,
        "estado": ESTADO_PREPARADA,
        "diasSupervivencia": 0,
        "recursoCritico": "",
    }
    return mision


#Ejercicio 2: Verificación de combustible
#Combustible total requerido = combustible de ida + combustible de regreso + 10
#Combustible adicional = combustible disponible - combustible total requerido
#Si el combustible adicional es menor que 10 unidades: "Advertencia: el margen adicional de
#combustible es bajo."
def verificarCombustible(combustible, combustibleIda, combustibleRegreso):
    """
    Propósito: verifica si el combustible cubre ida, regreso y reserva, y
               advierte cuando el margen adicional es bajo (Ejercicio 2).
    Parámetros: combustible (int): disponible.
                combustibleIda (int): requerido para llegar.
                combustibleRegreso (int): requerido para regresar.
    Retorna: tupla (suficiente: bool, combustibleAdicional: int).
    """
    combustibleTotal = combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE
    combustibleAdicional = combustible - combustibleTotal
    suficiente = combustible >= combustibleTotal

    print(f"""
{"-" * ANCHO_SEPARADOR}
VERIFICACIÓN DEL COMBUSTIBLE
{"-" * ANCHO_SEPARADOR}
Combustible disponible: {combustible} unidades
Combustible para llegar: {combustibleIda} unidades
Combustible para regresar: {combustibleRegreso} unidades
Reserva de combustible: {RESERVA_COMBUSTIBLE} unidades
Combustible total requerido: {combustibleTotal} unidades
Combustible adicional: {combustibleAdicional} unidades
{"-" * ANCHO_SEPARADOR}""")

    #Se explica exactamente qué parte del combustible falta.
    if suficiente:
        if combustibleAdicional < MARGEN_COMBUSTIBLE_MINIMO:
            print("Advertencia: el margen adicional de combustible es bajo.")
    elif combustible >= combustibleIda + combustibleRegreso:
        print("El combustible alcanza para ida y regreso, pero falta cubrir la reserva.")
    elif combustible >= combustibleIda:
        print("El combustible solo alcanza para llegar al destino, no para regresar.")
    else:
        print("El combustible no alcanza ni siquiera para llegar al destino.")

    return suficiente, combustibleAdicional


#Ejercicio 3: Verificación del soporte para la tripulación
#Hay soporte únicamente cuando el oxígeno y las provisiones disponibles son mayores o iguales
#que los requeridos.
def verificarRecursosTripulacion(oxigeno, oxigenoRequerido, provisiones, provisionesRequeridas):
    """
    Propósito: verifica si hay oxígeno y provisiones para la tripulación (Ejercicio 3).
    Parámetros: oxigeno, oxigenoRequerido, provisiones, provisionesRequeridas (int).
    Retorna: abastecida (bool): True solo si alcanzan los dos recursos.
    """
    abastecida = oxigeno >= oxigenoRequerido and provisiones >= provisionesRequeridas

    if abastecida:
        print("La nave posee recursos suficientes para la tripulación.")
    else:
        print("La nave no posee recursos suficientes para la tripulación.")

    return abastecida


#Nivel de riesgo
#Crítico si algún recurso no alcanza; moderado si algún margen es menor de 10 unidades;
#bajo si todos los márgenes son de al menos 10 unidades.
def determinarNivelRiesgo(margenes):
    """
    Propósito: clasifica el riesgo de la misión según los márgenes de los recursos.
    Parámetros: margenes (tuple): disponible - requerido de combustible,
                oxígeno, energía y provisiones.
    Retorna: nivelRiesgo (str): CRÍTICO, MODERADO o BAJO.
    """
    hayNegativo = False
    hayBajo = False
    indice = 0
    #Se revisan los cuatro márgenes con un recorrido.
    while indice < len(margenes):
        if margenes[indice] < 0:
            hayNegativo = True
        elif margenes[indice] < MARGEN_RIESGO:
            hayBajo = True
        indice = indice + 1

    #Primero se revisa crítico; solo si no lo es se evalúa moderado.
    if hayNegativo:
        nivelRiesgo = RIESGO_CRITICO
    elif hayBajo:
        nivelRiesgo = RIESGO_MODERADO
    else:
        nivelRiesgo = RIESGO_BAJO
    return nivelRiesgo


#Ejercicio 4: Autorización general de la misión
#Solo se autoriza si combustible, oxígeno, energía y provisiones alcanzan lo requerido.
#No autorizar una misión si existe combustible únicamente para llegar al destino, pero no
#para regresar.
def autorizarLanzamiento(mision, bitacora):
    """
    Propósito: evalúa todas las condiciones de lanzamiento (Ejercicio 4),
               actualiza el estado y registra el resultado en la bitácora.
    Parámetros: mision (dict): estado de la misión.
                bitacora (list): eventos de la misión.
    Retorna: autorizado (bool).
    """
    requeridos = calcularRecursosRequeridos(mision["diasViaje"], mision["tripulantes"])

    print(f"""
{"-" * ANCHO_SEPARADOR}
EVALUACIÓN DE LANZAMIENTO
{"-" * ANCHO_SEPARADOR}
Misión: {mision['nombre']}
Destino: {mision['destino']}
Tripulantes: {mision['tripulantes']}
Duración del viaje de ida: {mision['diasViaje']} días
Oxígeno requerido: {requeridos['oxigeno']} | disponible: {mision['oxigeno']} unidades
Energía requerida: {requeridos['energia']} | disponible: {mision['energia']} unidades
Provisiones requeridas: {requeridos['provisiones']} | disponibles: {mision['provisiones']} unidades""")

    combustibleSuficiente, combustibleAdicional = verificarCombustible(
        mision["combustible"], requeridos["combustibleIda"], requeridos["combustibleRegreso"])
    tripulacionAbastecida = verificarRecursosTripulacion(
        mision["oxigeno"], requeridos["oxigeno"], mision["provisiones"], requeridos["provisiones"])
    energiaSuficiente = mision["energia"] >= requeridos["energia"]
    if not energiaSuficiente:
        print("La energía disponible no es suficiente.")

    margenes = (combustibleAdicional,
                mision["oxigeno"] - requeridos["oxigeno"],
                mision["energia"] - requeridos["energia"],
                mision["provisiones"] - requeridos["provisiones"])
    nivelRiesgo = determinarNivelRiesgo(margenes)
    print(f"Nivel de riesgo: {nivelRiesgo}")

    #Se autoriza solo si TODO alcanza, incluido el combustible de regreso.
    autorizado = combustibleSuficiente and tripulacionAbastecida and energiaSuficiente
    if autorizado:
        mision["estado"] = ESTADO_AUTORIZADA
        print("Lanzamiento autorizado.")
        bitacora.append(f"Lanzamiento autorizado. Riesgo {nivelRiesgo}.")
    else:
        mision["estado"] = ESTADO_NO_AUTORIZADA
        print("Lanzamiento no autorizado. La misión debe ser revisada.")
        bitacora.append("Lanzamiento no autorizado.")

    return autorizado


#Funciones de viaje e incidentes (Ejercicio 6)
#Durante el recorrido la nave puede enfrentar situaciones que le hacen perder recursos.
def seleccionarIncidente(diasViaje):
    """
    Propósito: pregunta si ocurre una situación durante el viaje, en qué día
               y cuántas unidades se pierden.
    Parámetros: diasViaje (int): días del viaje de ida.
    Retorna: incidente (dict) con las claves tipo, dia y cantidad.
    """
    print(f"""
{"-" * ANCHO_SEPARADOR}
¿Ocurre alguna situación durante el viaje?
{"-" * ANCHO_SEPARADOR}
1. Ninguna
2. Fuga de combustible
3. Fuga de oxígeno
4. Falla de energía
5. Pérdida de provisiones
{"-" * ANCHO_SEPARADOR}""")
    tipo = leerOpcion("Seleccione una opción: ", INCIDENTE_PERDIDA_PROVISIONES, "Opción no válida.")
    incidente = {"tipo": tipo, "dia": 0, "cantidad": 0}
    if tipo != INCIDENTE_NINGUNO:
        incidente["dia"] = leerOpcion(f"Día en que ocurre (1 a {diasViaje}): ", diasViaje,
                                      "Día fuera del rango del viaje.")
        incidente["cantidad"] = leerEnteroPositivo("Unidades perdidas: ", 1)
    return incidente


def aplicarIncidente(mision, incidente, dia, bitacora):
    """
    Propósito: descuenta el recurso afectado si el incidente ocurre en este día.
    Parámetros: mision (dict): estado de la misión.
                incidente (dict): tipo, dia y cantidad del incidente.
                dia (int): día que está por realizarse.
                bitacora (list): eventos de la misión.
    Retorna: None (modifica mision y bitacora).
    """
    if incidente["tipo"] != INCIDENTE_NINGUNO and incidente["dia"] == dia:
        #Se identifica qué recurso afecta el incidente.
        if incidente["tipo"] == INCIDENTE_FUGA_COMBUSTIBLE:
            recurso = "combustible"
            nombreRecurso = "combustible"
        elif incidente["tipo"] == INCIDENTE_FUGA_OXIGENO:
            recurso = "oxigeno"
            nombreRecurso = "oxígeno"
        elif incidente["tipo"] == INCIDENTE_FALLA_ENERGIA:
            recurso = "energia"
            nombreRecurso = "energía"
        else:
            recurso = "provisiones"
            nombreRecurso = "provisiones"

        #No se puede perder más de lo que hay (sin usar min()).
        perdida = incidente["cantidad"]
        if perdida > mision[recurso]:
            perdida = mision[recurso]
        mision[recurso] = mision[recurso] - perdida
        print(f"¡Incidente en el día {dia}! Se perdieron {perdida} unidades de {nombreRecurso}.")
        bitacora.append(f"Incidente día {dia}: pérdida de {perdida} de {nombreRecurso}.")


#Simulación del viaje
#Repetir mientras existan días pendientes y recursos suficientes. Antes de cada día verificar si
#puede cubrirse el consumo; si no, interrumpir y marcar la misión como fallida.
def simularViaje(mision, bitacora):
    """
    Propósito: simula el viaje día por día, verificando los recursos antes
               de consumirlos y vigilando el combustible de regreso.
    Parámetros: mision (dict): estado de la misión.
                bitacora (list): eventos de la misión.
    Retorna: llego (bool): True si la nave alcanzó el destino.
    """
    incidente = seleccionarIncidente(mision["diasViaje"])

    #Oxígeno y provisiones dependen de la tripulación: se calculan una vez.
    consumoOxigeno = mision["tripulantes"] * CONSUMO_OXIGENO_TRIPULANTE_DIA
    consumoProvisiones = mision["tripulantes"] * CONSUMO_PROVISIONES_TRIPULANTE_DIA
    diaActual = 0
    puedeContinuar = True
    regresoAdvertido = False

    print(f"\n--- Viaje hacia {mision['destino']} ---")
    #Se usa while porque el viaje termina por completar los días
    #o por quedarse sin recursos (no se usa break).
    while diaActual < mision["diasViaje"] and puedeContinuar:
        diaSiguiente = diaActual + 1
        aplicarIncidente(mision, incidente, diaSiguiente, bitacora)

        #Se verifica ANTES de consumir: si algo no alcanza, el día no se realiza.
        if (mision["combustible"] >= CONSUMO_COMBUSTIBLE_DIA
                and mision["oxigeno"] >= consumoOxigeno
                and mision["energia"] >= CONSUMO_ENERGIA_DIA
                and mision["provisiones"] >= consumoProvisiones):
            mision["combustible"] = mision["combustible"] - CONSUMO_COMBUSTIBLE_DIA
            mision["oxigeno"] = mision["oxigeno"] - consumoOxigeno
            mision["energia"] = mision["energia"] - CONSUMO_ENERGIA_DIA
            mision["provisiones"] = mision["provisiones"] - consumoProvisiones
            diaActual = diaSiguiente
            mision["diasTranscurridos"] = diaActual
            print(f"Día {diaActual} | Combustible: {mision['combustible']} | "
                  f"Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | "
                  f"Provisiones: {mision['provisiones']}")
            bitacora.append(f"Día {diaActual} completado.")

            #Lo que falta de la ida más todo el regreso. Se avisa una sola vez.
            combustibleNecesario = ((mision["diasViaje"] - diaActual) * CONSUMO_COMBUSTIBLE_DIA
                                    + mision["combustibleRegreso"])
            if mision["combustible"] < combustibleNecesario and not regresoAdvertido:
                print("Advertencia: el combustible de regreso está comprometido.")
                bitacora.append("Advertencia: combustible de regreso comprometido.")
                regresoAdvertido = True
        else:
            #Cambiar la variable de control es lo que termina el ciclo.
            puedeContinuar = False
            print(f"Viaje interrumpido en el día {diaSiguiente}.")
            #if independientes para reportar TODOS los recursos que faltan.
            if mision["combustible"] < CONSUMO_COMBUSTIBLE_DIA:
                print("Recurso insuficiente: combustible")
            if mision["oxigeno"] < consumoOxigeno:
                print("Recurso insuficiente: oxígeno")
            if mision["energia"] < CONSUMO_ENERGIA_DIA:
                print("Recurso insuficiente: energía")
            if mision["provisiones"] < consumoProvisiones:
                print("Recurso insuficiente: provisiones")
            print(f"Días completados: {diaActual}")

    llego = puedeContinuar
    if llego:
        mision["estado"] = ESTADO_EN_DESTINO
        print(f"La nave llegó a {mision['destino']} en {diaActual} días.")
        bitacora.append(f"{mision['destino']} alcanzado.")
    else:
        mision["estado"] = ESTADO_FALLIDA
        bitacora.append(f"Viaje interrumpido en el día {diaActual + 1}. Misión fallida.")
    return llego


#Funciones de exploración (Ejercicio 7)
#No permitir actividades de exploración si la nave todavía no ha alcanzado el destino.
def existeActividadPosible(mision):
    """
    Propósito: revisa si alcanza la energía y las provisiones para al menos una actividad.
    Parámetros: mision (dict): estado de la misión.
    Retorna: posible (bool).
    """
    posible = False
    indice = 0
    while indice < len(ACTIVIDADES) and not posible:
        actividad = ACTIVIDADES[indice]
        if (mision["energia"] >= actividad["energia"]
                and mision["provisiones"] >= actividad["provisiones"]):
            posible = True
        indice = indice + 1
    return posible


def realizarActividad(mision, actividad, puntuaciones, bitacora):
    """
    Propósito: ejecuta una actividad si hay energía y provisiones suficientes.
    Parámetros: mision (dict): estado de la misión.
                actividad (dict): datos de la actividad elegida.
                puntuaciones (list): puntos de cada actividad realizada.
                bitacora (list): eventos de la misión.
    Retorna: realizada (bool).
    """
    #Se verifica ANTES de descontar: si no alcanza, nada se modifica.
    realizada = (mision["energia"] >= actividad["energia"]
                 and mision["provisiones"] >= actividad["provisiones"])

    if realizada:
        mision["energia"] = mision["energia"] - actividad["energia"]
        mision["provisiones"] = mision["provisiones"] - actividad["provisiones"]
        mision["actividades"] = mision["actividades"] + 1
        mision["puntos"] = mision["puntos"] + actividad["puntos"]
        mision["muestras"] = mision["muestras"] + actividad["muestras"]
        puntuaciones.append(actividad["puntos"])
        print(f"Actividad realizada: {actividad['nombre']}. Puntos obtenidos: {actividad['puntos']}")
        bitacora.append(f"{actividad['nombre']} realizada (+{actividad['puntos']} puntos).")
        #Solo recolectar muestra aumenta las muestras.
        if actividad["muestras"] > 0:
            bitacora.append("Muestra recolectada.")
    else:
        print(f"Recursos insuficientes para {actividad['nombre']}. Elija otra actividad.")

    return realizada


#Finalizar cuando el usuario lo solicite, se alcance el límite o no existan actividades posibles.
def ejecutarExploracion(mision, puntuaciones, bitacora):
    """
    Propósito: presenta el menú de actividades mientras se cumplan las tres
               condiciones de permanencia.
    Parámetros: mision (dict): estado de la misión.
                puntuaciones (list): puntos de cada actividad.
                bitacora (list): eventos de la misión.
    Retorna: actividadesSesion (int): actividades realizadas en esta exploración.
    """
    print(f"\n--- Exploración en {mision['destino']} ---")
    limiteActividades = leerOpcion(f"¿Cuántas actividades desea intentar? (1 a {MAX_ACTIVIDADES}): ",
                                   MAX_ACTIVIDADES, "Cantidad fuera del rango.")
    actividadesSesion = 0
    intentos = 0
    finalizar = False

    #Tres condiciones de permanencia: el usuario no eligió finalizar,
    #no se llegó al límite y todavía alcanza para alguna actividad.
    while not finalizar and intentos < limiteActividades and existeActividadPosible(mision):
        print(f"""
{"-" * ANCHO_SEPARADOR}
Energía: {mision['energia']} | Provisiones: {mision['provisiones']}
{"-" * ANCHO_SEPARADOR}""")
        #Las actividades se muestran recorriendo la tupla.
        indice = 0
        while indice < len(ACTIVIDADES):
            actividad = ACTIVIDADES[indice]
            print(f"{indice + 1}. {actividad['nombre']} (energía {actividad['energia']}, "
                  f"provisiones {actividad['provisiones']}, puntos {actividad['puntos']})")
            indice = indice + 1
        print(f"{OPCION_FINALIZAR_EXPLORACION}. Finalizar exploración")
        print("-" * ANCHO_SEPARADOR)
        opcion = leerEnteroPositivo("Seleccione una actividad: ", 0)

        match opcion:
            case 1 | 2 | 3:
                intentos = intentos + 1
                if realizarActividad(mision, ACTIVIDADES[opcion - 1], puntuaciones, bitacora):
                    actividadesSesion = actividadesSesion + 1
            case 4:
                #Cambiar la variable de control es lo que termina el ciclo.
                finalizar = True
            case _:
                print("Opción no válida.")

    if not finalizar and not existeActividadPosible(mision):
        print("No quedan recursos para ninguna actividad. La exploración finaliza.")
    elif not finalizar:
        print("Se alcanzó el límite de actividades. La exploración finaliza.")

    mision["exploracionRealizada"] = True
    bitacora.append("Exploración finalizada.")
    print(f"""
{"-" * ANCHO_SEPARADOR}
RESUMEN DE LA EXPLORACIÓN
{"-" * ANCHO_SEPARADOR}
Actividades realizadas: {mision['actividades']}
Muestras recolectadas: {mision['muestras']}
Puntos científicos: {mision['puntos']}
Energía restante: {mision['energia']} unidades
Provisiones restantes: {mision['provisiones']} unidades
{"-" * ANCHO_SEPARADOR}""")
    return actividadesSesion


#Funciones de regreso y supervivencia (Ejercicio 8)
#Combustible después del regreso = combustible disponible - combustible requerido para regresar
def verificarCombustibleRegreso(combustible, combustibleRegreso):
    """
    Propósito: determina si el combustible alcanza para regresar.
    Parámetros: combustible (int): disponible.
                combustibleRegreso (int): requerido para regresar.
    Retorna: tupla (regresoPosible: bool, combustibleDespues: int).
    """
    regresoPosible = combustible >= combustibleRegreso
    #Puede quedar negativo: indica cuánto falta.
    combustibleDespues = combustible - combustibleRegreso
    return regresoPosible, combustibleDespues


#Cálculo de supervivencia
#Días por oxígeno = oxígeno // (tripulantes × 2)
#Días por provisiones = provisiones // tripulantes
#Días por energía = energía // 5
#Los días de supervivencia son el valor menor; si dos o más empatan hay varios recursos críticos.
def calcularDiasSupervivencia(tripulantes, oxigeno, provisiones, energia):
    """
    Propósito: estima los días completos que sobrevive una tripulación varada.
    Parámetros: tripulantes (int), oxigeno (int), provisiones (int), energia (int).
    Retorna: tupla (diasSupervivencia: int, recursoCritico: str).
    """
    consumoOxigeno = tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA
    consumoProvisiones = tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA
    #División entera (//) porque solo cuentan los días completos.
    diasOxigeno = oxigeno // consumoOxigeno
    diasProvisiones = provisiones // consumoProvisiones
    diasEnergia = energia // CONSUMO_ENERGIA_DIA

    #El menor se obtiene con condicionales (no se permite min()).
    diasSupervivencia = diasOxigeno
    if diasProvisiones < diasSupervivencia:
        diasSupervivencia = diasProvisiones
    if diasEnergia < diasSupervivencia:
        diasSupervivencia = diasEnergia

    #Se revisan los tres por separado para incluir los empates.
    #separador queda vacío para el primero y ", " para los siguientes.
    recursoCritico = ""
    separador = ""
    if diasOxigeno == diasSupervivencia:
        recursoCritico = recursoCritico + separador + "oxígeno"
        separador = ", "
    if diasProvisiones == diasSupervivencia:
        recursoCritico = recursoCritico + separador + "provisiones"
        separador = ", "
    if diasEnergia == diasSupervivencia:
        recursoCritico = recursoCritico + separador + "energía"
        separador = ", "

    print(f"Días por oxígeno: {diasOxigeno} | Días por provisiones: {diasProvisiones} | "
          f"Días por energía: {diasEnergia}")
    return diasSupervivencia, recursoCritico


def evaluarRegreso(mision, bitacora):
    """
    Propósito: muestra si el regreso es posible; si no, declara la tripulación
               varada y calcula su supervivencia.
    Parámetros: mision (dict): estado de la misión.
                bitacora (list): eventos de la misión.
    Retorna: regresoPosible (bool).
    """
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"])
    mision["regresoVerificado"] = True

    print(f"""
{"-" * ANCHO_SEPARADOR}
VERIFICACIÓN DEL REGRESO
{"-" * ANCHO_SEPARADOR}
Combustible disponible: {mision['combustible']} unidades
Combustible requerido para regresar: {mision['combustibleRegreso']} unidades""")

    if regresoPosible:
        mision["estado"] = ESTADO_REGRESO_POSIBLE
        print(f"""Combustible después del regreso: {combustibleDespues} unidades
Estado de regreso: REGRESO POSIBLE
{"-" * ANCHO_SEPARADOR}""")
        bitacora.append("Combustible de regreso verificado.")
    else:
        mision["estado"] = ESTADO_VARADA
        print("""Estado de regreso: REGRESO NO POSIBLE
La tripulación ha quedado varada.""")
        diasSupervivencia, recursoCritico = calcularDiasSupervivencia(
            mision["tripulantes"], mision["oxigeno"], mision["provisiones"], mision["energia"])
        mision["diasSupervivencia"] = diasSupervivencia
        mision["recursoCritico"] = recursoCritico
        print(f"Días estimados de supervivencia: {diasSupervivencia}")
        #Si hay una coma es porque empataron dos o más recursos.
        if recursoCritico.count(",") > 0:
            print(f"Existen varios recursos críticos: {recursoCritico}")
        else:
            print(f"Recurso crítico: {recursoCritico}")
        print("-" * ANCHO_SEPARADOR)
        bitacora.append("Combustible de regreso insuficiente.")
        bitacora.append("Tripulación varada.")
        bitacora.append(f"Supervivencia estimada: {diasSupervivencia} días.")
        bitacora.append(f"Recurso crítico: {recursoCritico}.")

    return regresoPosible


#Funciones de resultados científicos (estadísticas y ordenamiento)
#NO se pueden utilizar sort(), sorted(), min(), max() ni sum(); deben implementarse algoritmos
#propios con ciclos.
def calcularEstadisticas(puntuaciones):
    """
    Propósito: calcula cantidad, total, promedio, mayor y menor puntuación
               con un recorrido propio (sin sum, min ni max).
    Parámetros: puntuaciones (list): puntos de cada actividad.
    Retorna: estadisticas (dict) con cantidad, total, promedio, mayor y menor.
    """
    cantidad = len(puntuaciones)
    total = 0
    mayor = 0
    menor = 0
    promedio = 0.0

    #Sin actividades se deja todo en 0 para no dividir entre cero.
    if cantidad > 0:
        mayor = puntuaciones[0]
        menor = puntuaciones[0]
        indice = 0
        while indice < cantidad:
            total = total + puntuaciones[indice]
            if puntuaciones[indice] > mayor:
                mayor = puntuaciones[indice]
            if puntuaciones[indice] < menor:
                menor = puntuaciones[indice]
            indice = indice + 1
        promedio = total / cantidad

    estadisticas = {"cantidad": cantidad, "total": total, "promedio": promedio,
                    "mayor": mayor, "menor": menor}
    return estadisticas


def ordenarPuntuaciones(puntuaciones, ascendente):
    """
    Propósito: ordena una copia de las puntuaciones con el método de burbuja.
    Parámetros: puntuaciones (list): lista original (no se modifica).
                ascendente (bool): True de menor a mayor, False de mayor a menor.
    Retorna: ordenadas (list).
    """
    #Copia elemento por elemento para no alterar la lista original.
    ordenadas = []
    indice = 0
    while indice < len(puntuaciones):
        ordenadas.append(puntuaciones[indice])
        indice = indice + 1

    cantidad = len(ordenadas)
    pasada = 0
    #En cada pasada el valor más grande (o más pequeño) queda al final.
    while pasada < cantidad - 1:
        posicion = 0
        while posicion < cantidad - 1 - pasada:
            if ascendente:
                debeIntercambiar = ordenadas[posicion] > ordenadas[posicion + 1]
            else:
                debeIntercambiar = ordenadas[posicion] < ordenadas[posicion + 1]
            if debeIntercambiar:
                temporal = ordenadas[posicion]
                ordenadas[posicion] = ordenadas[posicion + 1]
                ordenadas[posicion + 1] = temporal
            posicion = posicion + 1
        pasada = pasada + 1

    return ordenadas


def mostrarResultadosCientificos(puntuaciones):
    """
    Propósito: submenú para ver estadísticas y ordenar las puntuaciones.
    Parámetros: puntuaciones (list): puntos de cada actividad.
    Retorna: None.
    """
    opcion = 0
    while opcion != OPCION_VOLVER:
        print(f"""
{"-" * ANCHO_SEPARADOR}
RESULTADOS CIENTÍFICOS
{"-" * ANCHO_SEPARADOR}
1. Ver puntuaciones y estadísticas
2. Ordenar de menor a mayor
3. Ordenar de mayor a menor
4. Volver al menú principal
{"-" * ANCHO_SEPARADOR}""")
        opcion = leerEnteroPositivo("Seleccione una opción: ", 0)

        match opcion:
            case 1:
                estadisticas = calcularEstadisticas(puntuaciones)
                if estadisticas["cantidad"] == 0:
                    print("No se han realizado actividades científicas.")
                else:
                    print(f"""Puntuaciones: {puntuaciones}
Cantidad de actividades: {estadisticas['cantidad']}
Total de puntos: {estadisticas['total']}
Promedio por actividad: {estadisticas['promedio']:.2f}
Mayor puntuación: {estadisticas['mayor']}
Menor puntuación: {estadisticas['menor']}""")
            case 2:
                print(f"Menor a mayor: {ordenarPuntuaciones(puntuaciones, True)}")
            case 3:
                print(f"Mayor a menor: {ordenarPuntuaciones(puntuaciones, False)}")
            case 4:
                print("Volviendo al menú principal.")
            case _:
                print("Opción no válida.")


#Funciones de consulta: estado, bitácora y resumen final
def haLlegadoAlDestino(mision):
    """
    Propósito: indica si la nave ya alcanzó el destino según su estado.
    Parámetros: mision (dict): estado de la misión.
    Retorna: llego (bool).
    """
    llego = (mision["estado"] == ESTADO_EN_DESTINO
             or mision["estado"] == ESTADO_REGRESO_POSIBLE
             or mision["estado"] == ESTADO_VARADA)
    return llego


def mostrarEstadoMision(mision):
    """
    Propósito: muestra el estado actual de la misión sin modificarlo.
    Parámetros: mision (dict): estado de la misión.
    Retorna: None.
    """
    print(f"""
{"-" * ANCHO_SEPARADOR}
ESTADO DE LA MISIÓN
{"-" * ANCHO_SEPARADOR}
Misión: {mision['nombre']}
Destino: {mision['destino']}
Tripulantes: {mision['tripulantes']}
Estado actual: {mision['estado']}
Días transcurridos: {mision['diasTranscurridos']} de {mision['diasViaje']}
Combustible: {mision['combustible']} unidades
Requerido para llegar: {mision['combustibleIda']} | Requerido para regresar: {mision['combustibleRegreso']}
Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | Provisiones: {mision['provisiones']}
Puntos científicos: {mision['puntos']} | Muestras: {mision['muestras']}""")
    if mision["estado"] == ESTADO_VARADA:
        print(f"Días estimados de supervivencia: {mision['diasSupervivencia']} | "
              f"Recurso crítico: {mision['recursoCritico']}")
    print("-" * ANCHO_SEPARADOR)


#Bitácora: lista con los eventos importantes de la misión en orden cronológico.
def mostrarBitacora(bitacora):
    """
    Propósito: muestra los eventos de la bitácora numerados en orden cronológico.
    Parámetros: bitacora (list): eventos de la misión.
    Retorna: None.
    """
    print(f"""
{"-" * ANCHO_SEPARADOR}
BITÁCORA DE LA MISIÓN
{"-" * ANCHO_SEPARADOR}""")
    if len(bitacora) == 0:
        print("La bitácora está vacía.")
    else:
        indice = 0
        while indice < len(bitacora):
            print(f"{indice + 1}. {bitacora[indice]}")
            indice = indice + 1


#Estados finales
#Exitosa: llegó, exploró y puede regresar. Parcialmente exitosa: llegó y exploró, pero no puede
#regresar. Sin exploración: llegó y puede regresar, pero no exploró. Fallida: no llegó al destino.
def determinarEstadoFinal(mision):
    """
    Propósito: clasifica la misión según las reglas de la consigna.
    Parámetros: mision (dict): estado de la misión.
    Retorna: estadoFinal (str).
    """
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"])

    if not haLlegadoAlDestino(mision):
        estadoFinal = "Misión fallida"
    elif mision["actividades"] > 0 and regresoPosible:
        estadoFinal = "Misión exitosa"
    elif mision["actividades"] > 0:
        estadoFinal = "Misión parcialmente exitosa"
    else:
        #Llegó pero no hizo actividades (si además quedó varada, el
        #resumen lo indica en la sección de regreso).
        estadoFinal = "Misión sin exploración"
    return estadoFinal


def mostrarResumenFinal(mision):
    """
    Propósito: muestra el resumen final con misión, recursos, exploración,
               regreso y estado final.
    Parámetros: mision (dict): estado de la misión.
    Retorna: None.
    """
    regresoPosible, combustibleDespues = verificarCombustibleRegreso(
        mision["combustible"], mision["combustibleRegreso"])
    duracionPrevista = mision["diasViaje"] + mision["diasRegreso"]

    print(f"""
{"=" * ANCHO_SEPARADOR}
RESUMEN FINAL DE LA MISIÓN
{"=" * ANCHO_SEPARADOR}
[Misión]
Nombre: {mision['nombre']}
Destino: {mision['destino']}
Tripulantes: {mision['tripulantes']}
Duración prevista (ida y regreso): {duracionPrevista} días
Días completados: {mision['diasTranscurridos']}
{"-" * ANCHO_SEPARADOR}
[Recursos]
Combustible restante: {mision['combustible']} unidades
Combustible requerido para regresar: {mision['combustibleRegreso']} unidades
Diferencia de combustible para el regreso: {combustibleDespues} unidades
Oxígeno: {mision['oxigeno']} | Energía: {mision['energia']} | Provisiones: {mision['provisiones']}
{"-" * ANCHO_SEPARADOR}
[Exploración]
Actividades realizadas: {mision['actividades']}
Muestras recolectadas: {mision['muestras']}
Puntos científicos: {mision['puntos']}
{"-" * ANCHO_SEPARADOR}
[Regreso]""")
    if not haLlegadoAlDestino(mision):
        print("La nave no alcanzó el destino.")
    elif regresoPosible:
        print(f"""Combustible requerido: {mision['combustibleRegreso']} unidades
Combustible disponible: {mision['combustible']} unidades
Combustible estimado después del regreso: {combustibleDespues} unidades""")
    else:
        diasSupervivencia, recursoCritico = calcularDiasSupervivencia(
            mision["tripulantes"], mision["oxigeno"], mision["provisiones"], mision["energia"])
        print(f"""La tripulación está varada.
Días estimados de supervivencia: {diasSupervivencia}
Recurso limitante: {recursoCritico}""")
    print(f"""{"=" * ANCHO_SEPARADOR}
ESTADO FINAL: {determinarEstadoFinal(mision)}
{"=" * ANCHO_SEPARADOR}""")


#Funciones que aplican las reglas de operación de cada opción del menú
#No viajar sin misión ni sin autorización, no explorar sin llegar, no repetir el viaje y verificar
#el regreso después de explorar.
def gestionarEstado(mision, hayMision):
    """
    Propósito: muestra el estado solo si existe una misión preparada.
    Parámetros: mision (dict): estado de la misión.
                hayMision (bool): True si ya se preparó una misión.
    Retorna: None.
    """
    if hayMision:
        mostrarEstadoMision(mision)
    else:
        print("No hay una misión preparada.")


def gestionarEvaluacion(mision, hayMision, bitacora):
    """
    Propósito: evalúa el lanzamiento solo mientras la nave no haya despegado.
    Parámetros: mision (dict), hayMision (bool), bitacora (list).
    Retorna: None.
    """
    if not hayMision:
        print("Primero debe preparar una misión.")
    elif (mision["estado"] == ESTADO_PREPARADA
            or mision["estado"] == ESTADO_NO_AUTORIZADA
            or mision["estado"] == ESTADO_AUTORIZADA):
        autorizarLanzamiento(mision, bitacora)
    else:
        print("La misión ya fue lanzada.")


def gestionarViaje(mision, hayMision, bitacora):
    """
    Propósito: no deja viajar sin misión, sin autorización ni dos veces.
    Parámetros: mision (dict), hayMision (bool), bitacora (list).
    Retorna: None.
    """
    if not hayMision:
        print("No se puede viajar: primero debe preparar una misión.")
    elif mision["estado"] == ESTADO_AUTORIZADA:
        simularViaje(mision, bitacora)
    elif mision["estado"] == ESTADO_PREPARADA or mision["estado"] == ESTADO_NO_AUTORIZADA:
        print("No se puede viajar: el lanzamiento no ha sido autorizado.")
    else:
        print("La misión ya realizó su viaje. No se puede iniciar nuevamente.")


def gestionarExploracion(mision, hayMision, puntuaciones, bitacora):
    """
    Propósito: permite explorar una sola vez y solo en el destino; al terminar
               verifica otra vez el combustible de regreso.
    Parámetros: mision (dict), hayMision (bool), puntuaciones (list), bitacora (list).
    Retorna: None.
    """
    if not hayMision or not haLlegadoAlDestino(mision):
        print("No se puede explorar: la nave todavía no ha alcanzado el destino.")
    elif mision["exploracionRealizada"]:
        print("La exploración de este destino ya fue realizada.")
    else:
        ejecutarExploracion(mision, puntuaciones, bitacora)
        evaluarRegreso(mision, bitacora)


def gestionarRegreso(mision, hayMision, bitacora):
    """
    Propósito: verifica el regreso solo en el destino y una sola vez.
    Parámetros: mision (dict), hayMision (bool), bitacora (list).
    Retorna: None.
    """
    if not hayMision or not haLlegadoAlDestino(mision):
        print("El regreso solo se verifica cuando la nave está en el destino.")
    elif mision["regresoVerificado"]:
        print(f"El regreso ya fue verificado. Estado: {mision['estado']}")
    else:
        evaluarRegreso(mision, bitacora)


def gestionarResumenFinal(mision, hayMision):
    """
    Propósito: muestra el resumen final solo cuando la misión ya viajó.
    Parámetros: mision (dict), hayMision (bool).
    Retorna: None.
    """
    if not hayMision:
        print("No hay una misión preparada.")
    elif haLlegadoAlDestino(mision) or mision["estado"] == ESTADO_FALLIDA:
        mostrarResumenFinal(mision)
    else:
        print("La misión todavía no ha viajado; no existe un resultado final.")


#Programa principal: menú y coordinación del sistema
#El menú se repite hasta que el usuario decida finalizar.
def mostrarMenu():
    """
    Propósito: muestra las opciones del menú principal.
    Parámetros: ninguno.
    Retorna: None.
    """
    print(f"""
{"-" * ANCHO_SEPARADOR}
MENÚ PRINCIPAL
{"-" * ANCHO_SEPARADOR}
1. Preparar nueva misión
2. Consultar estado de la misión
3. Evaluar condiciones de lanzamiento
4. Iniciar viaje
5. Realizar exploración
6. Verificar condiciones para el regreso
7. Consultar bitácora
8. Consultar resultados científicos
9. Consultar y buscar destinos
10. Resumen final de la misión
11. Finalizar programa
{"-" * ANCHO_SEPARADOR}""")


def main():
    """
    Propósito: coordina el sistema con el menú principal; las reglas de cada
               opción están en las funciones gestionar...().
    Parámetros: ninguno.
    Retorna: None.
    """
    #Todo vive dentro de main: no hay variables globales modificables.
    mision = {"estado": ESTADO_SIN_PREPARAR}
    bitacora = []
    puntuaciones = []
    opcion = 0

    print("=== MISIÓN ÓRBITA - Simulador de exploración espacial ===")
    #El menú se repite hasta que el usuario elija finalizar.
    while opcion != OPCION_FINALIZAR:
        mostrarMenu()
        opcion = leerEnteroPositivo("Seleccione una opción: ", 0)
        hayMision = mision["estado"] != ESTADO_SIN_PREPARAR

        match opcion:
            case 1:
                mision = prepararMision()
                #Una misión nueva empieza con bitácora y puntuaciones vacías.
                bitacora = []
                puntuaciones = []
                bitacora.append(f"Misión creada: {mision['nombre']} hacia {mision['destino']}.")
                print("Misión preparada correctamente.")
            case 2:
                gestionarEstado(mision, hayMision)
            case 3:
                gestionarEvaluacion(mision, hayMision, bitacora)
            case 4:
                gestionarViaje(mision, hayMision, bitacora)
            case 5:
                gestionarExploracion(mision, hayMision, puntuaciones, bitacora)
            case 6:
                gestionarRegreso(mision, hayMision, bitacora)
            case 7:
                mostrarBitacora(bitacora)
            case 8:
                mostrarResultadosCientificos(puntuaciones)
            case 9:
                consultarDestinos()
            case 10:
                gestionarResumenFinal(mision, hayMision)
            case 11:
                print("Programa finalizado. ¡Hasta la próxima misión!")
            case _:
                print("Opción no válida. Intente de nuevo.")


#Único punto de ejecución del sistema
if __name__ == "__main__":
    main()
