import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
import time

# =========================
# DICCIONARIOS
# =========================

easy_words = {
    "hola": "hello",
    "adiós": "goodbye",
    "gracias": "thank you",
    "perro": "dog",
    "gato": "cat"
}

medium_words = {
    "escuela": "school",
    "comida": "food",
    "familia": "family",
    "ventana": "window",
    "ciudad": "city"
}

hard_words = {
    "desarrollador": "developer",
    "conocimiento": "knowledge",
    "biblioteca": "library",
    "computadora": "computer",
    "pronunciación": "pronunciation"
}

# =========================
# INTERFAZ
# =========================

print("===================================")
print("🎮 BIENVENIDO A 'HABLA CORRECTO'")
print("===================================")
print("Practica tu pronunciación en inglés")
print("Di la traducción correcta")
print("¡Gana puntos!")
print("===================================\n")

# =========================
# DIFICULTAD
# =========================

print("Selecciona dificultad:")
print("1 - Fácil")
print("2 - Medio")
print("3 - Difícil")

difficulty = input("Opción: ")

if difficulty == "1":
    words = easy_words
    rounds = 3

elif difficulty == "2":
    words = medium_words
    rounds = 4

else:
    words = hard_words
    rounds = 5

# =========================
# CONFIGURACIÓN
# =========================

duration = 4
sample_rate = 44100
score = 0

recognizer = sr.Recognizer()

# =========================
# JUEGO
# =========================

for round_number in range(rounds):

    spanish_word = random.choice(list(words.keys()))
    correct_answer = words[spanish_word]

    print("\n===================================")
    print(f"Traduce esta palabra:")
    print(f"{spanish_word}")
    print("Pronuncia la respuesta en inglés")
    print("===================================")

    input("Presiona ENTER para grabar...")

    print("Grabando...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16",
        device=21
    )

    sd.wait()

    wav.write("output.wav", sample_rate, recording)

    print("Audio grabado")
    print("Reconociendo voz...")

    # =========================
    # RECONOCIMIENTO
    # =========================

    try:

        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        user_answer = recognizer.recognize_google(
            audio,
            language="en-US"
        ).lower()

        print(f"Dijiste: {user_answer}")

        # =========================
        # COMPARACIÓN
        # =========================

        if user_answer == correct_answer:

            print("¡Correcto!")
            print("+10 puntos")

            score += 10

        else:

            print("Incorrecto")
            print(f"Respuesta correcta: {correct_answer}")

    except sr.UnknownValueError:

        print("No se pudo reconocer tu voz")

    except sr.RequestError as e:

        print(f"Error del servicio: {e}")

    time.sleep(2)

# =========================
# FINAL DEL JUEGO
# =========================

print("\n===================================")
print("FIN DEL JUEGO")
print("===================================")
print(f"Puntaje final: {score}")

# Resultado final
if score >= 40:
    print("¡Excelente pronunciación!")

elif score >= 20:
    print("Buen trabajo")

else:
    print("Sigue practicando")

print("===================================")