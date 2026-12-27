import threading
import multiprocessing
import time

def task():
    for i in range(1, 5000001):
        pass

if __name__ == "__main__":
    start = time.time()

    t1 = threading.Thread(target=task)
    t2 = threading.Thread(target=task)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    end = time.time()

    print("Thread Time:", end - start, "seconds")


    start = time.time()

    p1 = multiprocessing.Process(target=task)
    p2 = multiprocessing.Process(target=task)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    end = time.time()

    print("Process Time:", end - start, "seconds")