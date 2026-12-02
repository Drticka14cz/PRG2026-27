import asyncio
import httpx

async def fetch_cat(id):
    async with httpx.AsyncClient() as client:
        response = await client.get("https://cataas.com/cat")

        cat = f"H:\\programovani25\\PRG_4.G\\api_a_acing\\cats\\cat{id}.jpg"

        with open(cat, "wb") as f:
            f.write(response.content)
        print("Kočka")
        return cat


async def main():
    cats = []

    for i in range(400):
        cats.append(fetch_cat(i))
    cats_names = await asyncio.gather(*cats)
    print(f"Stáhnuto {len(cats)} koček")

if __name__ == "__main__":
    asyncio.run(main())