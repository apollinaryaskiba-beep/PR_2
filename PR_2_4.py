import asyncio
import time

# Функция-воркер, которая имитирует работу
async def worker(name, semaphore):
    # Запрашиваем доступ у семафора
    async with semaphore:
        print(f"[{name}] Доступ получен. Начинаю работу...")
        # Имитируем работу 2 секунды
        await asyncio.sleep(2)
        print(f"[{name}] Работа закончена. Освобождаю место.")

async def main():
    # 1. Создаем семафор с лимитом 2 задачи одновременно
    sem = asyncio.Semaphore(2)

    # 2. Создаем список из 5 задач
    tasks = []
    for i in range(1, 6):
        tasks.append(asyncio.create_task(worker(f"Задача-{i}", sem)))

    print("Запуск 5 корутин с семафором (лимит 2)")
    start_time = time.perf_counter()

    # 3. Запускаем всё одновременно и ждем завершения
    await asyncio.gather(*tasks)

    end_time = time.perf_counter()
    print(f"Все задачи выполнены за {end_time - start_time:.2f} сек ---")

if __name__ == "__main__":
    asyncio.run(main())