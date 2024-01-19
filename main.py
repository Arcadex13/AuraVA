import os
import eel
import aura

if __name__ == '__main__':

    eel.init("templates")
    os.system('start msedge.exe --app="http://localhost:8000/index.html"')
    eel.start('index.html', mode=None, host='localhost', block=True)

    aura.Aura()