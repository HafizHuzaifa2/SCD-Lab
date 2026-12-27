import threading

def task_a():
    for i in range(5):
        print("Hello from A")

def task_b():
    for i in range(5):
        print("Hello from B")

t1 = threading.Thread(target=task_a)
t2 = threading.Thread(target=task_b)

t1.start()
t2.start()

t1.join()
t2.join()