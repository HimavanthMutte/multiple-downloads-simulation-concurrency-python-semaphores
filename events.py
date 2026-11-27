import threading 

import time

worker_event = threading.Event()

def worker():
    print(f"[ {threading.current_thread().name} ] - WAITING ")
    worker_event.wait()
    print(f"[ {threading.current_thread().name} ] - STARTED WORKING ")

current_threads = [threading.Thread(target=worker,name=f"thread-{i}")for i in range(5)]

for thread in current_threads:
    thread.start()

time.sleep(2)

worker_event.set()

for thread in current_threads:
    thread.join()

print("Task Completed")