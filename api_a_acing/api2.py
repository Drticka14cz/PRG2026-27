import asyncio
import httpx
import json

async def cat_fun_fact(i):
     async with httpx.AsyncClient() as client:
            response = await client.get("https://meowfacts.herokuapp.com/")
            data = response.json()
            print(f"{i+1}. fact is: {data["data"][0]}")
            return f"{i+1}. fact is: {data["data"][0]}"


async def main():
    cats = []
    
    for i in range(500):
        cats.append(cat_fun_fact(i))
    cats_facts = await asyncio.gather(*cats)
    funfact = []
    funfact.append(cats_facts)
    print(funfact)


if __name__ == "__main__":
      asyncio.run(main())
        