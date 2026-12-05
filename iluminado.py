import random
import os
import time

nivel_actual = 1
indice_pregunta = 0

jugando = True

comodin_meditar = True
comodin_maestro = True
comodin_intuicion = True

premios = {
    -3: "Ceguera Total del Ego (Atrapado en el orgullo y el conflicto)",
    -2: "Esclavo del Qué Dirán (Vives buscando aprobación externa)",
    -1: "Apego al Control (Estrés por querer que todo salga a tu manera)",
     0: "Piloto Automático (Punto de partida: reaccionas sin darte cuenta)",
     1: "Despertar del Observador (Premio: Claridad para notar tus patrones)",
     2: "El Arte de Soltar (Premio: Ligereza al dejar ir lo que no controlas)",
     3: "Mente como el Agua (Premio: Adaptabilidad ante los obstáculos)",
     4: "Silencio Interior (Premio: Calma mental frente al ruido del mundo)",
     5: "Energía Enfocada (Premio: Presencia plena en el aquí y el ahora)",
     6: "Fluir sin Forzar (Premio: Sincronía y acción sin desgaste)",
     7: "Equilibrio ante los Extremos (Premio: Estabilidad en el éxito y el fracaso)",
     8: "Libertad del Control (Premio: Confianza natural en el proceso de la vida)",
     9: "Sabiduría Cotidiana (Premio: Paz profunda y armonía con los demás)",
    10: "Plenitud Natural (Premio Mayor: Autenticidad pura, simple y libre)"
}

pregunta_1 = {"texto": "Llevas semanas planeando un viaje, pero llueve fuerte y se cancela el transporte. ¿Qué haces?",
    "opciones": {
        "A": "Me frustro muchísimo y me pongo de mal humor todo el día.",
        "B": "Busco rápidamente otro plan aunque gaste el doble de plata.",
        "C": "Acepto que el clima no depende de mí y armamos plan en casa.",
        "D": "Me quejo diciendo que siempre me pasa lo mismo."},
    "puntos": {"A": -1, "B": 0, "C": 1, "D": -1},
    "opciones_50_50": ["B", "C"],
    "pista": "Pelearte con la lluvia no hará que salga el sol; observa qué opción no gasta energía inútil.",
    "intuicion": "El 80% elegiría A o D por frustración inmediata."}

pregunta_2 = {"texto": "Un compañero se lleva la atención por una idea que tú aportaste en una reunión.",
    "opciones": {
        "A": "Le reclamo inmediatamente delante de todos para que quede claro que yo fui el que realmente aportó.",
        "B": "Lo dejo pasar en el momento y luego decido si le hablo a solas.",
        "C": "Me quedo callado y me guardo el resentimiento sin decir nada.",
        "D": "Hago lo posible para demostrar en la siguiente reunión que sé más que él."},
    "puntos": {"A": -1, "B": 1, "C": -1, "D": 0},
    "opciones_50_50": ["B", "D"],
    "pista": "Defender el nombre propio en caliente suele subir el ruido; elegir el momento y el tono importa más que ganar un pulso.",
    "intuicion": "Mucha gente siente el impulso de responder en el acto para no quedar mal, pero la reacción rápida no siempre aclara las cosas."}

pregunta_3 = {"texto": "Tienes una entrega importante y te das cuenta que llevas una hora trabado en la misma línea de código.",
    "opciones": {
        "A": "Insisto sin parar hasta destrabarlo aunque ya me duela la cabeza.",
        "B": "Hago una pausa activa, tomo aire y vuelvo con la mente más fresca.",
        "C": "Dejo todo botado y me pongo a ver Tik Tok.",
        "D": "Cambio el enfoque del detalle para avanzar en otra parte del código."},
    "puntos": {"A": 0, "B": 1, "C": -1, "D": 1},
    "opciones_50_50": ["A", "B"],
    "pista": "Apretar más fuerte un nudo a veces lo cierra más; soltar la presión un instante abre espacio para ver.",
    "intuicion": "Suele ser común quedarse pegado por terquedad o evadirse del todo, pero ambos extremos cansan a su manera."}

pregunta_4 = {"texto": "Uno de tus amigos cercanos critica una decisión personal que tomaste con calma.",
    "opciones": {
        "A": "Le explico con detalle por qué yo tengo razón y por qué él está equivocado.",
        "B": "Escucho su punto de vista para ver si hay algo útil y suelto lo que solo busca imponer su criterio.",
        "C": "Me pongo a la defensiva y le saco sus propias fallas.",
        "D": "Cuestiono mi decisión y pienso en cambiarla para salir de la duda."},
    "puntos": {"A": -1, "B": 1, "C": -1, "D": 0},
    "opciones_50_50": ["B", "D"],
    "pista": "No toda opinión ajena es una orden ni un ataque; separar el dato útil del ego ahorra discusiones.",
    "intuicion": "Es habitual debatir para convencer o ceder para evitar roces, aunque ninguna de las dos garantiza paz interior."}

pregunta_5 = {"texto": "Llegas a un lugar y nadie saluda ni te presta atención al entrar.",
    "opciones": {
        "A": "Pienso que están molestos conmigo y me cierro todo ese rato.",
        "B": "Saludo tranquilamente o me acomodo sin tomarlo como algo personal.",
        "C": "Trato de llamar la atención para que noten que llegué.",
        "D": "Me quedo observando en silencio y analizando la situación."},
    "puntos": {"A": -1, "B": 1, "C": -1, "D": 0},
    "opciones_50_50": ["B", "D"],
    "pista": "Cuando el entorno está distraído, leer todo como rechazo es una historia que añade tu mente.",
    "intuicion": "Muchas personas interpretan el silencio ajeno como desaire, pero lo más visible no siempre refleja lo que pasa."}

pregunta_6 = {"texto": "Un plan que esperabas con muchas ganas se pospone una semana sin mala intención.",
    "opciones": {
        "A": "Me impaciento y siento que el tiempo se está perdiendo.",
        "B": "Aprovecho el tiempo libre que queda para adelantar pendientes o hacer algo que disfruto.",
        "C": "Insisto varias veces y hago lo posible para ver si se puede adelantar igual.",
        "D": "Me desconecto del plan y ya no me importa si se hace o no, lo dejo pasar."},
    "puntos": {"A": -1, "B": 1, "C": 0, "D": 0},
    "opciones_50_50": ["B", "C"],
    "pista": "El reloj sigue avanzando igual; usar el momento presente sin pelear con la espera cambia el ritmo.",
    "intuicion": "Querer adelantar o desconectarse por completo son respuestas frecuentes cuando las cosas no van a nuestro ritmo."}

pregunta_7 = {"texto": "Cometes un error sencillo frente a otras personas.",
    "opciones": {
        "A": "Me juzgo duro por dentro y me quedo dándole vueltas.",
        "B": "Trato de disimularlo rápido para que nadie se dé cuenta.",
        "C": "Me río, lo corrijo y sigo adelante.",
        "D": "Echo la culpa a un detalle externo para no asumir el fallo."},
    "puntos": {"A": -1, "B": 0, "C": 1, "D": -1},
    "opciones_50_50": ["A", "B"],
    "pista": "Un tropiezo pequeño crece solo cuando intentamos sostener una imagen perfecta frente a los demás.",
    "intuicion": "Es muy común intentar tapar el error o castigarse por él, aunque eso rara vez ayuda a seguir con naturalidad."}

pregunta_8 = {"texto": "Tienes un día completamente libre sin obligaciones, tareas o planes.",
    "opciones": {
        "A": "Siento culpa si no estoy produciendo o avanzando en algo.",
        "B": "Lleno la agenda de cosas pendientes para aprovechar cada minuto.",
        "C": "Dejo que el día tome forma según lo que vaya pidiendo el cuerpo.",
        "D": "Me quedo acostado todo el día viendo redes."},
    "puntos": {"A": -1, "B": 0, "C": 1, "D": 0},
    "opciones_50_50": ["B", "C"],
    "pista": "No todo tiempo sin tarea es tiempo perdido; observar qué necesitas de verdad evita correr en vacío.",
    "intuicion": "La prisa por producir o la inercia sin rumbo suelen disputarse los días libres, pero no son lo único."}

pregunta_9 = {"texto": "Alguien te pide ayuda justo cuando estás concentrado en lo tuyo.",
    "opciones": {
        "A": "Le digo de forma clara si puedo ayudar ahora o más tarde.",
        "B": "Le digo que sí enseguida aunque me frustre interrumpir lo mío.",
        "C": "Le respondo seco y con firmeza para que entienda que estoy ocupado.",
        "D": "Me detengo y le ayudo de inmediato dejando mi pendiente."},
    "puntos": {"A": 1, "B": 0, "C": -1, "D": 0},
    "opciones_50_50": ["A", "D"],
    "pista": "Ayudar con claridad no exige perder tu centro ni responder con aspereza.",
    "intuicion": "Decir que sí por compromiso o cortar en seco son reacciones comunes cuando aparece una interrupción."}

pregunta_10 = {"texto": "Una discusión empieza a ponerse muy tensa por una bobada.",
    "opciones": {
        "A": "Subo el tono para cerrar el tema y dejar mi postura firme, mostrando autoridad.",
        "B": "Respiro para bajar el ritmo, escucho el fondo y propongo pausar.",
        "C": "Me retiro sin decir ni una palabra para no seguir escuchando.",
        "D": "Insisto en cada punto hasta que quede claro quién tiene razón."},
    "puntos": {"A": -1, "B": 1, "C": 0, "D": -1},
    "opciones_50_50": ["B", "C"],
    "pista": "Cuando sube la tensión, ganar el argumento suele costar más que bajar la guardia un momento.",
    "intuicion": "En las discusiones pequeñas es fácil querer imponer el punto o cortar de golpe, sin que eso resuelva el fondo."}

preguntas = [pregunta_1, pregunta_2, pregunta_3, pregunta_4, pregunta_5, pregunta_6, pregunta_7, pregunta_8, pregunta_9, pregunta_10]

os.system("cls")
print("=" * 69)
print("   ¡¡¡Bienvenido a ¿Quién Quiere Ser Iluminado? (EDICIÓN TAO)!!   ")
print("""
Este no es el típico juego de '¿Quién quiere ser millonario?'.
Aquí no vienes a acumular dinero ni a demostrar cuánto sabes,
sino a descubrir cómo reaccionas ante la vida y qué tanto logras
soltar el ego para alcanzar la armonía interior y conectar con tú ser.

REGLAS DEL JUEGO:
1. NO HAY RESPUESTAS 'BUENAS' O 'MALAS': Cada situación de la vida
   cotidiana tiene 4 formas de reaccionar. Según lo que elijas:
   - Si fluyes y sueltas el control -> SUBES de nivel de consciencia.
   - Si te esfuerzas demasiado por quedar bien -> TE MANTIENES igual.
   - Si reaccionas desde el orgullo, el miedo o el ego -> BAJAS de nivel.

2. TUS 3 COMODINES (Solo puedes usar cada uno una vez):
   - [1] Meditar: Que elimina las 2 reacciones más impulsivas.
   - [2] Consejo de El Maestro: Te da una reflexión para guiarte.
   - [3] Consultar la Intuición: Te muestra qué haría la mayoría por estrés,
   por actuar sin pensar o respondiendo con el Ego.

3. EL ARTE DE SABER DETENERSE ('RETIRARSE'):
   - En cualquier momento puedes escribir 'RETIRARSE' para terminar el
     juego y quedarte con el 'Premio Interior' que hayas alcanzado.
   - A veces, saber cuándo es suficiente es la mayor sabiduría.

Empiezas en el Nivel 0 (Piloto Automático). ¡Que comience el viaje!
""")
print("=" * 69)
input("Presiona ENTER para comenzar con la primera situación...")

while indice_pregunta < 10:
    os.system("cls")
    pregunta_actual = preguntas[indice_pregunta]

    print("Nivel:", nivel_actual, "-", premios[nivel_actual])
    print()
    print(pregunta_actual["texto"])
    print("A)", pregunta_actual["opciones"]["A"])
    print("B)", pregunta_actual["opciones"]["B"])
    print("C)", pregunta_actual["opciones"]["C"])
    print("D)", pregunta_actual["opciones"]["D"])
    print()
    print("Comandos: A, B, C, D | COMODIN | RETIRARSE")

    opcion_usuario = input("Tu elección: ").strip().upper()

    if opcion_usuario == "RETIRARSE":
        break

    elif opcion_usuario in ["A", "B", "C", "D"]:
        nivel_actual = nivel_actual + pregunta_actual["puntos"][opcion_usuario]
        indice_pregunta = indice_pregunta + 1
        time.sleep(0.5)

    elif opcion_usuario == "COMODIN":
        print("1. Meditar (50:50) | 2. Maestro (Pista) | 3. Intuición")
        tipo_comodin = input("Elige 1, 2 o 3: ").strip()

        if tipo_comodin == "1":
            if comodin_meditar:
                comodin_meditar = False
                for letra in pregunta_actual["opciones_50_50"]:
                    print(letra + ")", pregunta_actual["opciones"][letra])
                input("Presiona Enter para responder...")
            else:
                print("Ya usaste el comodín Meditar.")
                time.sleep(1.2)

        elif tipo_comodin == "2":
            if comodin_maestro:
                comodin_maestro = False
                print("Consejo:", pregunta_actual["pista"])
                input("Presiona Enter para responder...")
            else:
                print("Ya usaste el comodín Maestro.")
                time.sleep(1.2)

        elif tipo_comodin == "3":
            if comodin_intuicion:
                comodin_intuicion = False
                porcentaje = random.randint(35, 75)
                print(pregunta_actual["intuicion"])
                print("Tendencia aleatoria registrada:", str(porcentaje) + "%")
                input("Presiona Enter para responder...")
            else:
                print("Ya usaste el comodín Intuición.")
                time.sleep(1.2)

        else:
            print("Comodín no válido.")
            time.sleep(1)

    else:
        print("Respuesta no válida. Intenta de nuevo.")
        time.sleep(1)

os.system("cls")
print("Fin del recorrido.")
print("Nivel final:", nivel_actual)

if nivel_actual >= 7:
    print("Diagnóstico: El Sabio Cotidiano - Sabes cuándo es suficiente y avanzas con calma.")
elif nivel_actual >= 4:
    print("Diagnóstico: El Aprendiz Sereno - Mantienes equilibrio y adaptabilidad ante retos.")
elif nivel_actual >= 1:
    print("Diagnóstico: El Buscador Cauteloso - Empiezas a notar patrones, aún con ruido.")
else:
    print("Diagnóstico: Atrapado en el Ego - La reacción o el control pesaron más en el camino.")

if nivel_actual in premios:
    print("Estado:", premios[nivel_actual])