import psutil
import time

print("Запуск системного монитора...")

while True:
    cpu_usage = psutil.cpu_percent(interval=1) # Получение загрузки CPU

    memory_info = psutil.virtual_memory()
    memory_usage_percent = memory_info.percent
    memory_used = memory_info.used
    memory_total = memory_info.total     # Получение информации об использовании оперативной памяти

    disk_info = psutil.disk_usage('/')
    disk_usage_percent = disk_info.percent
    disk_used = disk_info.used
    disk_total = disk_info.total     # Получение информации о загруженности диска


    print(f"\n--- Системный монитор ---")
    print(f"Загрузка CPU: {cpu_usage}%")
    print(f"Использование оперативной памяти: {memory_usage_percent}% ({memory_used / (1024 ** 2):.2f} MB из {memory_total / (1024 ** 2):.2f} MB)")
    print(f"Загруженность диска: {disk_usage_percent}% ({disk_used / (1024 ** 3):.2f} GB из {disk_total / (1024 ** 3):.2f} GB)")

    time.sleep(2)
