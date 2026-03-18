import threading
import time

def long_task(name):
    print(f"Поток {name}: задача запущена...")

    time.sleep(2) 
    print(f"Поток {name}: задача завершена!")

def main():
    print("--- Запуск потоков ---")

    # Создаем два потока с разными аргументами
    thread1 = threading.Thread(target=long_task, args=("1",))
    thread2 = threading.Thread(target=long_task, args=("2",))

    # Запускаем потоки
    thread1.start()
    thread2.start()

    # Завершение
    thread1.join()
    thread2.join()

    print("Все потоки завершены")

if __name__ == "__main__":
    main()