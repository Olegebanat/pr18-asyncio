import asyncio
import time
import aiohttp

STUDENT = "Yulian Mykhalchuk"

urls = [
    "https://example.com",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/3",
]


async def fetch(session: aiohttp.ClientSession, url: str) -> None:
    print(f"Початок запиту: {url}")

    async with session.get(url) as response:
        text = await response.text()

    print(f"Готово: {url}, символів: {len(text)}")


async def main() -> None:
    print(f"Student: {STUDENT}")

    start = time.perf_counter()

    async with aiohttp.ClientSession() as session:
        tasks = []

        for url in urls:
            tasks.append(fetch(session, url))

        await asyncio.gather(*tasks)

    finish = time.perf_counter()

    print(f"\nЧас асинхронного завантаження: {finish - start:.2f}с")


asyncio.run(main())