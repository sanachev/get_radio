import os
import time
from datetime import datetime, timedelta
import subprocess

# URL потока радио
RADIO_URL = ''  # Замените на URL вашего радио

def record_radio(start_time, filename):
    print(f"Запись: {filename} с {start_time.strftime('%H:%M')}")
    subprocess.run(['ffmpeg', '-i', RADIO_URL, '-b:a', '128k', '-t', '3600', '-acodec', 'copy', filename],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    print('Скрипт записи радио запущен')
    now = datetime.now()
    start_hour = 13  # Начинаем с 12:00
    end_hour = 13     # Завершаем в 11:59 следующего дня
    
    # Устанавливаем начальное и конечное время
    start_time = now.replace(hour=start_hour, minute=0, second=0, microsecond=0)
    if start_time < now:
        start_time += timedelta(days=1)  # Если уже прошла 12:00, переходим на следующий день
    
    for hour in range(24):
        # Вычисляем текущее время записи
        current_time = start_time + timedelta(hours=hour)
        filename = f"{hour + 1}_radioPITTSBURG.mp3"  # Имена файлов 1.mp3, 2.mp3, ..., 24.mp3

        # Ждем до времени начала записи
        time.sleep((current_time - now).total_seconds())
        
        record_radio(current_time, filename)

        # Обновляем текущее время после записи
        now = datetime.now()
    print('Запись радио завершена')

if __name__ == "__main__":
    main()
