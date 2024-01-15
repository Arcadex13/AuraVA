import os

path = {
    'discord': "C:\\Users\\ferna\\AppData\\Local\\Discord\\app-1.0.9028\\Discord.exe",
    'calculadora': "C:\\Windows\\System32\\calc.exe"
}


def Abrir_Discord():
    os.startfile(path['discord'])


def Abrir_Calculadora():
    os.startfile(path['calculadora'])
