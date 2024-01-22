import os
import eel
import sys
import threading
import aura

# Configurar la redirección de salida a un archivo
output_file = open('output.log', 'w')
sys.stdout = output_file
sys.stderr = output_file

eel.init("templates")


def iniciar_interfaz():
    os.system('start msedge.exe --app="http://localhost:8000/index.html"')
    eel.start('index.html', mode=None, host='localhost', block=True)


def main():
    interfaz_hilo = threading.Thread(target=iniciar_interfaz)
    interfaz_hilo.start()
    aura.Aura()


if __name__ == '__main__':
    main()
    output_file.close()
