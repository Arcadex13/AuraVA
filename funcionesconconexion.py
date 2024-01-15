import requests
import wikipedia
import pywhatkit as kit
from decouple import config

API_NOTICIAS = config('API_NOTICIAS')
API_TIEMPO = config('API_TIEMPO')


def MiIp():
    direccion_ip = requests.get('https://api64.ipify.org?format=json').json()
    return direccion_ip["ip"]


def BuscarEnWikipedia(comando):
    resultado = wikipedia.summary(comando, sentences=2)
    return resultado


def ReproducirEnYoutube(video):
    kit.playonyt(video)


def BuscarEnGoogle(comando):
    kit.search(comando)


def EnviarMensajeWhatsapp(numero, mensaje):
    kit.sendwhatmsg_instantly(f"+34{numero}", mensaje)


def ObtenerUltimasNoticias():
    noticias = []
    resultado = requests.get(
        f"https://newsapi.org/v2/top-headlines?country=es&apiKey={API_NOTICIAS}&category=general").json()
    articulos = resultado['articles']
    for articulo in articulos:
        noticias.append(articulo['title'])
    return noticias[:5]


def ObtenerTiempoClima(ciudad):
    resultado = requests.get(
        f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_TIEMPO}&units=metric").json()
    tiempo = resultado['weather'][0]['main']
    temperatura = resultado['main']['temp']
    sensacion = resultado['main']['feels_like']
    return tiempo, f"{temperatura} ºC", f"{sensacion} ºC"
