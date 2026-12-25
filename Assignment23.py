import asyncio
import time
import aiohttp



# 1

async def download(name: str, seconds: int) -> str:
    print(f"{name} START")
    await asyncio.sleep(seconds)
    print(f"{name} DONE")
    return f"{name} done"


async def run_sequential(files: list[tuple[str, int]]) -> tuple[float, list[str]]:
    print("--- await, სათითაოდ ---")
    start = time.perf_counter()
    results = []
    for name, seconds in files:
        res = await download(name, seconds)
        results.append(res)
    elapsed = time.perf_counter() - start
    print(results)
    return elapsed, results


async def run_create_task(files: list[tuple[str, int]]) -> tuple[float, list[str]]:
    print("\n--- create_task ---")
    start = time.perf_counter()
    tasks = [asyncio.create_task(download(name, seconds)) for name, seconds in files]
    results = [await task for task in tasks]
    elapsed = time.perf_counter() - start
    print(results)
    return elapsed, results


async def run_gather(files: list[tuple[str, int]]) -> tuple[float, list[str]]:
    print("\n--- gather ---")
    start = time.perf_counter()
    results = await asyncio.gather(*(download(name, seconds) for name, seconds in files))
    elapsed = time.perf_counter() - start
    print(list(results))
    return elapsed, list(results)


async def task_1():
    print("=== ამოცანა 1: await, create_task და gather ===")
    files = [("file_a", 3), ("file_b", 1), ("file_c", 2)]

    seq_time, _ = await run_sequential(files)
    task_time, _ = await run_create_task(files)
    gather_time, _ = await run_gather(files)

    print(f"\n{'ვარიანტი':<20} {'დრო (წმ)':>10}")
    print("-" * 31)
    print(f"{'await, სათითაოდ':<20} {seq_time:>10.2f}")
    print(f"{'create_task':<20} {task_time:>10.2f}")
    print(f"{'gather':<20} {gather_time:>10.2f}\n")



# 2

async def parse_age(value: str) -> int:
    await asyncio.sleep(0.5)
    if not value.isdigit():
        raise ValueError(f"'{value}' არ არის რიცხვი")
    return int(value)


async def task_2():
    print("=== ამოცანა 2: შეცდომების დამუშავება ===")
    values = ["25", "abc", "31", "-", "40"]


    try:
        await asyncio.gather(*(parse_age(v) for v in values))
    except ValueError as e:
        print(f"gather (return_exceptions=False): დაიჭირა ValueError: {e}")


    results = await asyncio.gather(*(parse_age(v) for v in values), return_exceptions=True)
    print(f"\nშედეგები: {results}")

    successes = [r for r in results if not isinstance(r, Exception)]
    errors = [r for r in results if isinstance(r, Exception)]
    print(f"წარმატებული: {successes}")
    print(f"შეცდომების რაოდენობა: {len(errors)}")


    print("\nჩავარდნილი მნიშვნელობები:")
    for val, res in zip(values, results):
        if isinstance(res, Exception):
            print(f"'{val}' -> {type(res).__name__}")
    print()



# 3

async def fetch_post(session: aiohttp.ClientSession, post_id: int) -> str:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    async with session.get(url) as response:
        response.raise_for_status()
        data = await response.json()
        return data["title"]


async def task_3():
    print("=== ამოცანა 3: aiohttp მოთხოვნები ===")
    post_ids = list(range(1, 51))
    timeout = aiohttp.ClientTimeout(total=10)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        # 1. თანმიმდევრულად
        start = time.perf_counter()
        seq_titles = []
        for pid in post_ids:
            seq_titles.append(await fetch_post(session, pid))
        seq_time = time.perf_counter() - start


        start = time.perf_counter()
        gather_titles = list(await asyncio.gather(*(fetch_post(session, pid) for pid in post_ids)))
        gather_time = time.perf_counter() - start

        assert seq_titles == gather_titles, "შედეგების სიები არ ემთხვევა!"

        print(f"\n{'ვარიანტი':<20} {'დრო (წმ)':>10}")
        print("-" * 31)
        print(f"{'თანმიმდევრული':<20} {seq_time:>10.2f}")
        print(f"{'gather':<20} {gather_time:>10.2f}\n")

       
        all_ids = post_ids + [9999, 10000]
        results = await asyncio.gather(
            *(fetch_post(session, pid) for pid in all_ids),
            return_exceptions=True,
        )

        success_count = sum(1 for r in results if not isinstance(r, Exception))
        failed = [(pid, r) for pid, r in zip(all_ids, results) if isinstance(r, Exception)]

        print(f"წარმატებული: {success_count}")
        print(f"ჩავარდა: {len(failed)}")
        for pid, err in failed:
            if isinstance(err, aiohttp.ClientResponseError):
                print(f"post {pid} -> {err.status}")
            else:
                print(f"post {pid} -> {err}")


async def main():
    await task_1()
    await task_2()
    await task_3()


if __name__ == "__main__":
    asyncio.run(main())
