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

    await asyncio.gather(
        fake_download(urls[0][0], urls[0][1]),
        fake_download(urls[1][0], urls[1][1]),
        fake_download(urls[2][0], urls[2][1]),
    )

    finish = time.perf_counter()

    print(f"\nКонкурентний час: {finish - start:.2f}с")

asyncio.run(main())