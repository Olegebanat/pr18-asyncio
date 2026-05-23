import asyncio
import time

STUDENT = "Yulian Mykhalchuk"

async def fake_download(url: str, delay: int) -> None:
    print(f"Початок завантаження {url}")
    await asyncio.sleep(delay)
    print(f"Завершено {url} за {delay}с")

async def main() -> None:
    print(f"Student: {STUDENT}")

    urls = [
        ("file1", 3),
        ("file2", 2),
        ("file3", 1),
    ]

    start = time.perf_counter()

    for url, delay in urls:
        await fake_download(url, delay)

    finish = time.perf_counter()

    print(f"\nПослідовний час: {finish - start:.2f}с")

asyncio.run(main())