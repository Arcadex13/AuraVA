import os
import eel


def start():
    eel.init("templates")
    os.system('start msedge.exe --app="http://localhost:8000/index.html"')
    eel.start('index.html', mode=None, host='localhost', block=True, size=(800, 600))
