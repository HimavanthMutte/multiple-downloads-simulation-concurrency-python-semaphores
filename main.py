import threading

import time

def download(task,duration):
    time.sleep(duration)
    print(task,duration)
def main():
    download_tasks = [
        (1, 10.5),
        (2, 15.0),
        (3, 12.0),
        (4, 1.2),
        (5, 0.8),
        (6, 1.7),
        (7, 1.1),
        (8, 0.9)
    ]
    current_threads = []
    for task,duration in download_tasks:
        thread = threading.Thread(target=download,args=(task,duration))
        current_threads.append(thread)
        thread.start()

    for thread in current_threads:
        thread.join()

    print("Task Completed")



if __name__ == "__main__":
    main()