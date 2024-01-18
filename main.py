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
import os
import eel

NOMBREBOT = config('BOTNAME')

engine = pyttsx3.init('sapi5')

# Set Rate
engine.setProperty('rate', 190)

# Set Volume
engine.setProperty('volume', 1.0)

# Set Voice (Female)
voz = engine.getProperty('voices')
engine.setProperty('voice', voz[0].id)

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


@app.route('/procesar', methods=['POST'])
def procesar_texto():
    data = request.get_json()
    texto = data.get('texto', '').lower()

    if 'abrir discord' in texto:
        Abrir_Discord()
    elif 'abrir calculadora' in texto:
        Abrir_Calculadora()
    elif 'wikipedia' in texto:
        buscar = texto.replace('wikipedia', '')
        resultado = BuscarEnWikipedia(buscar)
        Hablar(f'Segun Wikipedia, {resultado}')
        Hablar(f'Mostrare el resultado: ')
        print(resultado)
    elif 'youtube' in texto:
        video = texto.replace('youtube', '')
        ReproducirEnYoutube(video)
    elif 'busca en google' in texto:
        busqueda = texto.replace('busca en google', '')
        BuscarEnGoogle(busqueda)
    elif 'envia un whatsapp' in texto:
        Hablar(f'A que numero enviamos el mensaje: ')
        numero = TomarDatosUsuario()
        Hablar(f'Cual es el Mensaje: ')
        mensaje = TomarDatosUsuario()
        EnviarMensajeWhatsapp(numero, mensaje)
        Hablar(f'Mensaje enviado')
    elif 'ultimas noticias' in texto:
        Hablar(f'Estoy leyendo las ultimas noticias')
        Hablar(ObtenerUltimasNoticias())
        Hablar(f'Te las enseño por pantalla')
        print(ObtenerUltimasNoticias(), sep='\n')
    elif 'dame el tiempo' in texto:
        ip = MiIp()
        ciudad = requests.get(f"https://ipapi.co/{ip}/city/").text
        tiempo, temperatura, sensacion = ObtenerTiempoClima(ciudad)
        Hablar(f'La temperatura actual es {temperatura} ºC')
        Hablar(f'La sensacion termica actual es {sensacion} ºC')
        Hablar(f'El tiempo actual es {tiempo}')

    return jsonify({'mensaje': 'Comando recibido exitosamente'})


if __name__ == '__main__':

    eel.init("templates")
    os.system('start msedge.exe --app="http://localhost:8000/index.html"')
    eel.start('index.html', mode=None, host='localhost', block=True)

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
