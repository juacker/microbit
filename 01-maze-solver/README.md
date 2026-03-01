# 01 - Maze Solver

Un robot que escapa de un laberinto de carton solo!

## Como funciona

El robot usa la **regla de la mano izquierda**: imagina que pones tu mano izquierda
en la pared y caminas sin soltarla. Siempre encontraras la salida!

El robot hace esto:
1. Mira si puede girar a la **izquierda** -> si puede, gira
2. Si no, mira si puede ir **recto** -> si puede, avanza
3. Si no, mira si puede girar a la **derecha** -> si puede, gira
4. Si no puede ir a ningun lado -> **media vuelta** (callejon sin salida!)

Los LEDs cambian de color segun lo que hace:
- Verde = avanzando
- Azul = girando a la izquierda
- Amarillo = girando a la derecha
- Rojo = callejon sin salida!
- Arcoiris = ha escapado del laberinto!

## Controles

- **Boton A** = Empezar / Pausar
- **Boton B** = Parar (emergencia)

## Como construir el laberinto

Materiales:
- Cartonpluma o carton grueso
- Pasillos de **15-20 cm de ancho** (el robot mide ~9 cm de ancho)
- Paredes de al menos **10 cm de alto** (para que el sensor las detecte)
- Una entrada y una salida

Consejo: empieza con un laberinto simple (un pasillo con 2-3 giros) y ve
complicandolo cuando funcione.

```
Ejemplo de laberinto simple:

    ______________________
    |         |          |
    |   ____  |  ____    |
    |  |    |    |    |  |
    |  |    |____|    |  |
    |  |              |  |
 -->   |______________|   -->
ENTRADA                  SALIDA
```

## Calibracion

Lo mas importante es calibrar el **tiempo de giro** para que sea exactamente 90 grados.

En `main.py`, ajusta estas constantes:

| Parametro | Valor por defecto | Que hace |
|-----------|-------------------|----------|
| `WALL_THRESHOLD` | 15 cm | Distancia para detectar pared |
| `TURN_TIME_MS` | 550 ms | Tiempo de giro 90 grados |
| `DRIVE_SPEED` | 80 | Velocidad de avance (0-255) |
| `TURN_SPEED` | 60 | Velocidad de giro (0-255) |
| `STEP_TIME_MS` | 300 ms | Distancia que avanza en cada paso |

### Pasos para calibrar

1. Pon el robot en el suelo sin laberinto
2. Pulsa boton A para que empiece
3. Observa si gira exactamente 90 grados
   - Si gira **demasiado**: baja `TURN_TIME_MS` (ej: 500)
   - Si gira **poco**: sube `TURN_TIME_MS` (ej: 600)
4. Repite hasta que el giro sea preciso
5. Prueba que avanza recto (si se desvia, uno de los motores va mas rapido - ajusta `DRIVE_SPEED`)

## Archivos

| Archivo | Descripcion |
|---------|-------------|
| `main.py` | Programa principal del maze solver |
| `KitronikMOVEMotor.py` | Libreria Kitronik para motores y LEDs |
| `KitronikMOVEMotorSensors.py` | Libreria Kitronik para sensor ultrasonico |

## Como flashear

1. Abre [python.microbit.org](https://python.microbit.org/)
2. Haz click en "Project" (icono de carpeta a la izquierda)
3. Anade `KitronikMOVEMotor.py` y `KitronikMOVEMotorSensors.py`
4. Pega el contenido de `main.py` en el editor principal
5. Conecta el micro:bit por USB y pulsa "Send to micro:bit"
6. Pon el micro:bit en el :MOVE Motor y enciendelo
7. Pulsa el **boton A** para empezar!
