import asyncio

async def api_call_1():
    await asyncio.sleep(2)
    return "Результат от API 1 (задержка 2с)"

async def api_call_2():
    await asyncio.sleep(1)
    return "Результат от API 2 (задержка 1с)"

async def main():
    # 1. Создаем задачи
    task1 = asyncio.create_task(api_call_1())
    task2 = asyncio.create_task(api_call_2())

    tasks = [task1, task2]

    # 2. Проверяем статус сразу после запуска
    print(f"Статус API 1 до завершения: {'Выполнено' if task1.done() else 'В процессе...'}")
    print(f"Статус API 2 до завершения: {'Выполнено' if task2.done() else 'В процессе...'}")

    print("\nОжидание завершения (as_completed)")

    # 3. Получаем результаты по мере их готовности
    for response in asyncio.as_completed(tasks):
        result = await response
        print(f"Получен готовый результат: {result}")

    # 4. Финальная проверка статуса
    print(f"\nСтатус API 1 в конце: {'Выполнено' if task1.done() else 'Ошибка'}")
    print(f"Статус API 2 в конце: {'Выполнено' if task2.done() else 'Ошибка'}")

if __name__ == "__main__":
    asyncio.run(main())