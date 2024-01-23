import multiprocessing


def IniciarAura():
    # Code for process 1
    print("Proceso 1 funcionando.")
    from main import start
    start()


if __name__ == '__main__':
    p1 = multiprocessing.Process(target=IniciarAura())
    p1.start()
    p1.join()
