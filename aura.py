import boto3
import pyttsx3
import requests
import speech_recognition as sr
from flask import Flask, request, render_template, jsonify
from decouple import config
from random import choice
from utils import texto_inicio
from datetime import datetime
from funcionessinconexion import (Abrir_Discord, Abrir_Calculadora)
from funcionesconconexion import (ObtenerTiempoClima, ObtenerUltimasNoticias, BuscarEnWikipedia, BuscarEnGoogle,
                                  EnviarMensajeWhatsapp, ReproducirEnYoutube, MiIp)

NOMBREBOT = config('BOTNAME')

# Configurar el cliente de Amazon Polly
polly_client = boto3.client('polly', region_name='es-Es')

# Obtener la voz de Joanna
voices = polly_client.describe_voices(LanguageCode='es-ES')['Voices']
joanna_voice = next((voice for voice in voices if voice['Name'] == 'Joanna'), None)

engine = pyttsx3.init()

# Configurar la voz de Joanna
engine.setProperty('rate', 190)
engine.setProperty('volume', 1.0)
engine.setProperty('voice', joanna_voice['Id'])


app = Flask(__name__)

def Hablar(texto):
    engine.say(texto)
    engine.runAndWait()

def SaludarUsuario():
    hora = datetime.now().hour
    if hora >= 6 and hora < 12:
        Hablar(f'Buenos días')
    elif hora >= 12 and hora <= 20:
        Hablar(f'Buenas tardes')
    elif hora >= 20 and hora <= 23:
        Hablar(f'Buenas noches')
    Hablar(f"Soy {NOMBREBOT}. ¿Cómo puedo ayudarte?")

def TomarDatosUsuario():
    escuchar = sr.Recognizer()

    # Verificar si se recibe texto desde JavaScript
    if request and 'texto' in request.get_json():
        data = request.get_json()
        texto = data.get('texto', '')
        comando = texto
        return comando

    # Si no hay texto desde JavaScript, realizar reconocimiento de voz local
    with sr.Microphone() as source:
        print('Escuchando....')
        escuchar.pause_threshold = 1
        audio = escuchar.listen(source)

        try:
            print('Reconociendo...')
            comando = escuchar.recognize_google(audio, language='es-ES')
            if not ('Salir' in comando or 'Apagate' in comando or 'Apagar' in comando):
                Hablar(choice(texto_inicio))
            else:
                hora = datetime.now().hour
                if (hora >= 20 and hora < 6):
                    Hablar(f'Buenas noches, descansa')
                else:
                    Hablar(f"Tenga un buen día")
                exit()
        except Exception:
            Hablar(f"No te he entendido, ¿Puedes repetírmelo?")
            comando = 'None'
        return comando

def Aura():
    SaludarUsuario()
    while True:
        comando = TomarDatosUsuario().lower()

        if 'abrir discord' in comando:
            Abrir_Discord()
        elif 'abrir calculadora' in comando:
            Abrir_Calculadora()
        elif 'wikipedia' in comando:
            buscar = TomarDatosUsuario().lower().replace('wikipedia', '')
            resultado = BuscarEnWikipedia(buscar)
            Hablar(f'Segun Wikipedia, {resultado}')
            Hablar(f'Mostrare el resultado: ')
            print(resultado)
        elif 'youtube' in comando:
            video = TomarDatosUsuario().lower().replace('youtube', '')
            ReproducirEnYoutube(video)
        elif 'Busca en google' in comando:
            busqueda = TomarDatosUsuario().lower().replace('Busca en google', '')
            BuscarEnGoogle(busqueda)
        elif 'Envia un Whatsapp' in comando:
            Hablar(f'A que numero enviamos el mensaje: ')
            numero = TomarDatosUsuario()
            Hablar(f'Cual es el Mensaje: ')
            mensaje = TomarDatosUsuario()
            EnviarMensajeWhatsapp(numero, mensaje)
            Hablar(f'Mensaje enviado')
        elif 'ultimas noticias' in comando:
            Hablar(f'Estoy leyendo las ultimas noticias')
            Hablar(ObtenerUltimasNoticias())
            Hablar(f'Te las enseño por pantalla')
            print(ObtenerUltimasNoticias(), sep='\n')
        elif 'Dame el tiempo' in comando:
            ip = MiIp()
            ciudad = requests.get(f"https://ipapi.co/{ip}/city/").text
            tiempo, temperatura, sensacion = ObtenerTiempoClima(ciudad)
            Hablar(f'La temperatura actual es {temperatura} ºC')
            Hablar(f'La sensacion termica actual es {sensacion} ºC')
            Hablar(f'El tiempo actual es {tiempo}')