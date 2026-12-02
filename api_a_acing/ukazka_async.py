import asyncio

async def make_tea():
    print("Voda")
    await asyncio.sleep(3)
    print("čajík")
    return "Černý čajík s medem"

async def make_eggs():
    print("Vajca")
    await asyncio.sleep(2)
    print("volské voko")
    return "3 volksá oka s topinkou"

async def breakfast():
    tea, eggs = await asyncio.gather(make_tea(), make_eggs())
    print(f"Máme čajík {tea} a máme vajca {eggs}")

asyncio.run(breakfast())