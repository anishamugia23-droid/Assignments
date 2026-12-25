import time
import threading
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import requests



# 1

def fetch_post(post_id: int) -> str:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()["title"]


def run_task_1():
    print("=== ამოცანა 1: თანმიმდევრული და პარალელური მოთხოვნები ===")
    post_ids = list(range(1, 51))
    results = []

    # 1. თანმიმდევრული
    start = time.perf_counter()
    seq_titles = [fetch_post(pid) for pid in post_ids]
    seq_time = time.perf_counter() - start
    results.append(("თანმიმდევრული", seq_time))

    # 2-5. ThreadPoolExecutor სხვადასხვა worker-ების რაოდენობით
    for workers in (1, 5, 10, 25):
        start = time.perf_counter()
        with ThreadPoolExecutor(max_workers=workers) as executor:
            titles = list(executor.map(fetch_post, post_ids))
        elapsed = time.perf_counter() - start


        assert titles == seq_titles, f"შეუსაბამობა workers={workers}-ზე!"
        results.append((f"ThreadPool, workers={workers}", elapsed))

    print(f"\n{'ვარიანტი':<25} {'დრო (წმ)':>10}")
    print("-" * 36)
    for name, elapsed in results:
        print(f"{name:<25} {elapsed:>10.2f}")
    print()



# 2

class BankAccount:
    def __init__(self, balance: float = 0, use_lock: bool = True):
        self.balance = balance
        self._lock = threading.Lock()
        self.use_lock = use_lock

    def _update_balance(self, delta: float):
        if delta < 0 and self.balance + delta < 0:
            raise ValueError("არასაკმარისი თანხა ანგარიშზე")
        current = self.balance
        time.sleep(0.0001)
        self.balance = current + delta

    def deposit(self, amount: float):
        if self.use_lock:
            with self._lock:
                self._update_balance(amount)
        else:
            self._update_balance(amount)

    def withdraw(self, amount: float):
        if self.use_lock:
            with self._lock:
                self._update_balance(-amount)
        else:
            self._update_balance(-amount)


def run_task_2():
    print("=== ამოცანა 2: Lock და Race Condition ===")

    def deposit_worker(acc: BankAccount):
        for _ in range(100):
            acc.deposit(10)

    def withdraw_worker(acc: BankAccount):
        for _ in range(100):
            acc.withdraw(10)

    # 1. Lock-ის გარეშე
    acc_no_lock = BankAccount(balance=0, use_lock=False)
    threads = [threading.Thread(target=deposit_worker, args=(acc_no_lock,)) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"Lock-ის გარეშე: მოსალოდნელი 10000, მივიღეთ {acc_no_lock.balance}")

    # 2. Lock-ით
    acc_with_lock = BankAccount(balance=0, use_lock=True)
    threads = [threading.Thread(target=deposit_worker, args=(acc_with_lock,)) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"Lock-ით:        მოსალოდნელი 10000, მივიღეთ {acc_with_lock.balance}")


    acc_mixed = BankAccount(balance=5000, use_lock=True)
    threads = [threading.Thread(target=deposit_worker, args=(acc_mixed,)) for _ in range(5)]
    threads += [threading.Thread(target=withdraw_worker, args=(acc_mixed,)) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"შეტანა + გატანა: საბოლოო ბალანსი {acc_mixed.balance}\n")



# 3

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def count_primes(start: int, end: int) -> int:
    return sum(1 for n in range(start, end) if is_prime(n))


def run_task_3():
    print("=== ამოცანა 3: CPU ამოცანა (Thread vs Process) ===")
    ranges = [
        (0, 500_000),
        (500_000, 1_000_000),
        (1_000_000, 1_500_000),
        (1_500_000, 2_000_000),
    ]
    starts = [r[0] for r in ranges]
    ends = [r[1] for r in ranges]

    results = []


    start_time = time.perf_counter()
    seq_total = sum(count_primes(s, e) for s, e in ranges)
    seq_time = time.perf_counter() - start_time
    results.append(("თანმიმდევრული", seq_time, seq_total))


    start_time = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        thread_total = sum(executor.map(count_primes, starts, ends))
    thread_time = time.perf_counter() - start_time
    results.append(("Threads (4)", thread_time, thread_total))


    start_time = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as executor:
        proc_total = sum(executor.map(count_primes, starts, ends))
    proc_time = time.perf_counter() - start_time
    results.append(("Processes (4)", proc_time, proc_total))

    # შემოწმება
    assert seq_total == thread_total == proc_total == 148933, "მარტივი რიცხვების რაოდენობა არ ემთხვევა!"

    print(f"\n{'ვარიანტი':<18} {'დრო (წმ)':>10} {'მარტივი რიცხვები':>18}")
    print("-" * 48)
    for name, elapsed, total in results:
        print(f"{name:<18} {elapsed:>10.2f} {total:>18}")


if __name__ == "__main__":
    run_task_1()
    run_task_2()
    run_task_3()