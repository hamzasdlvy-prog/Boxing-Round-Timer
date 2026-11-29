import time


def countdown(seconds, label):
  while seconds > 0:
    # Переводим секунды в формат ММ:СС (например, 02:45)
    mins = seconds // 60
    secs = seconds % 60
    print(f"{label} | Осталось: {mins:02d}:{secs:02d}")
    time.sleep(1)
    seconds -= 1


rounds = int(input("Сколько раундов? "))
work_sec = int(input("Длительность раунда (в секундах): "))
rest_sec = int(input("Отдых между раундами (в секундах): "))

for r in range(1, rounds + 1):
  print(f"\n--- РАУНД {r} из {rounds} — БОЙ! ---")
  countdown(work_sec, f"Раунд {r}")
  print("ГОНГ! Конец раунда!\a")

  # Если это не последний раунд — запускаем отдых
  if r < rounds:
    print(f"\n--- ОТДЫХ ({rest_sec} сек.) ---")
    countdown(rest_sec, "Отдых")
    print("ПРИГОТОВИТЬСЯ К СЛЕДУЮЩЕМУ РАУНДУ!\a")

print("\nТренировка окончена! Отличная работа!")

