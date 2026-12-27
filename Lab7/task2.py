import threading

def reader():
    for i in range(1, 4):
        print(threading.current_thread().name, "Line", i)

def writer():
    for i in range(1, 4):
        print(threading.current_thread().name, "Line", i)

def logger():
    for i in range(1, 4):
        print(threading.current_thread().name, "Line", i)

t1 = threading.Thread(target=reader, name="Reader")
t2 = threading.Thread(target=writer, name="Writer")
t3 = threading.Thread(target=logger, name="Logger")

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()