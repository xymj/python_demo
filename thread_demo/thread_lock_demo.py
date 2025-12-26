import threading
import time

# 共享资源
counter = 0
lock = threading.Lock()


def worker_unlock(name):
    global counter
    for _ in range(3):
        current = counter
        time.sleep(0.1)  # 模拟耗时操作
        counter = current + 1
        print(f"{name} set counter to {counter}")


t1 = threading.Thread(target=worker_unlock, args=("worker_unlock-Thread-1",))
t2 = threading.Thread(target=worker_unlock, args=("worker_unlock-Thread-2",))
t1.start()
t2.start()
t1.join()
t2.join()
print("worker_unlock Final counter:", counter)


counter = 0
def worker_lock(name):
    global counter
    for _ in range(3):
        with lock:  # 获取锁（阻塞线程）
            current = counter
            time.sleep(0.1)  # 模拟耗时操作
            counter = current + 1
            print(f"{name} set counter to {counter}")

tt1 = threading.Thread(target=worker_lock, args=("worker_lock-Thread-1",))
tt2 = threading.Thread(target=worker_lock, args=("worker_lock-Thread-2",))
tt1.start()
tt2.start()
tt1.join()
tt2.join()
print("worker_lock Final counter:", counter)
