import threading

import time

active_downloads = 0 

MAX_CONCURRENT_DOWNLOADS = 3 
download_slots = threading.BoundedSemaphore(value=MAX_CONCURRENT_DOWNLOADS)
active_lock = threading.Lock()

def download(task,duration):
    global active_downloads
    thread_name = threading.current_thread().name


    print(f"[{thread_name}] Queued to download file #{task}")

    with download_slots:
        with active_lock:
            active_downloads+=1
            current_active = active_downloads

        print(f"[{thread_name}] START file #{task} "
            f"| active downloads = {current_active}/{MAX_CONCURRENT_DOWNLOADS}")

        time.sleep(duration)

        with active_lock:
            active_downloads-=1
            remaining_active = active_downloads

        print(
            f"[{thread_name}] DONE  file #{task} "
            f"| active downloads = {remaining_active}/{MAX_CONCURRENT_DOWNLOADS}"
        )
        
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