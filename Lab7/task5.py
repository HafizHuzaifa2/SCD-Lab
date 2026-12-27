import threading
import multiprocessing

# Shared global variable
counter = 0

def increment():
    global counter

    for _ in range(100000):
        counter += 1

def increment_process(counter):
    for _ in range(100000):
        with counter.get_lock():
            counter.value += 1

if __name__ == "__main__":

    counter = 0

    t1 = threading.Thread(target=increment)
    t2 = threading.Thread(target=increment)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Thread counter:", counter)

    counter = multiprocessing.Value('i', 0)

    p1 = multiprocessing.Process(target=increment_process, args=(counter,))
    p2 = multiprocessing.Process(target=increment_process, args=(counter,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Process counter:", counter.value)