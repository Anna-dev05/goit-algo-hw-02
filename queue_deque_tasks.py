from queue import Queue
from collections import deque
import random
import time


# =========================
# Завдання 1: Сервісний центр (Queue)
# =========================

request_queue = Queue()
_request_id = 0


def generate_request() -> dict:
    global _request_id
    _request_id += 1

    request = {
        "id": _request_id,
        "type": random.choice(["Repair", "Consultation", "Return", "Upgrade"]),
        "created_at": time.strftime("%H:%M:%S"),
    }

    request_queue.put(request)
    print(f"✅ Створено заявку #{request['id']} ({request['type']}) о {request['created_at']}")
    return request


def process_request() -> None:
    if not request_queue.empty():
        request = request_queue.get()
        print(f"🛠️ Обробка заявки #{request['id']} ({request['type']})...")
        time.sleep(0.3)  # імітація часу обробки
        print(f"✅ Заявку #{request['id']} оброблено.\n")
    else:
        print("ℹ️ Черга пуста — немає заявок для обробки.\n")


def service_center_demo(steps: int = 10, gen_probability: float = 0.7) -> None:
    print("=== Сервісний центр: старт ===\n")
    for step in range(1, steps + 1):
        print(f"--- Крок {step}/{steps} ---")
        if random.random() < gen_probability:
            generate_request()
        process_request()
    print("=== Сервісний центр: завершено ===\n")


# =========================
# Завдання 2: Паліндром (deque)
# =========================

def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch != " ")
    d = deque(cleaned)

    while len(d) > 1:
        left = d.popleft()
        right = d.pop()
        if left != right:
            return False
    return True


# =========================
# Запуск прикладів
# =========================
if __name__ == "__main__":
    # Завдання 1 (демо)
    service_center_demo(steps=8, gen_probability=0.8)

    # Завдання 2 (перевірки)
    tests = [
        "Казак",
        "А роза упала на лапу Азора",
        "Hello world",
        "Я несу гусеня",
        "12 21",
    ]

    print("=== Перевірка паліндромів ===")
    for s in tests:
        print(f"'{s}' -> {'ПАЛІНДРОМ' if is_palindrome(s) else 'не паліндром'}")
