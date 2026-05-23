import asyncio

STUDENT = "Yulian Mykhalchuk"

async def greet(name: str) -> str:
    await asyncio.sleep(1)
    return f"Hello, {name}"

async def main() -> None:
    print(f"Student: {STUDENT}")
    message = await greet("asyncio")
    print(message)

asyncio.run(main())