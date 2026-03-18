import asyncio

# Корутина для первого API-запроса
async def api_call_1():
    print("API 1: Запрос отправлен...")
    await asyncio.sleep(2)  # Задержка 2 секунды
    return "Результат от API 1 (задержка 2с)"

# Корутина для второго API-запроса
async def api_call_2():
    print("API 2: Запрос отправлен...")
    await asyncio.sleep(1)  # Задержка 1 секунда
    return "Результат от API 2 (задержка 1с)"

async def main():
    print("--- Запуск задач ---")
    
    # 1. Оборачиваем корутины в Task для одновременного запуска
    task1 = asyncio.create_task(api_call_1())
    task2 = asyncio.create_task(api_call_2())

    # 2. Ожидаем выполнения обеих задач (await)
    result1 = await task1
    result2 = await task2

    # 3. Выводим результаты
    print(f"Получено: {result1}")
    print(f"Получено: {result2}")
    print("--- Все задачи завершены ---")

# Запуск событийного цикла
if __name__ == "__main__":
    asyncio.run(main())
