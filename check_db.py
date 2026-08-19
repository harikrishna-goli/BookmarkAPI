import asyncio
from sqlalchemy import text
from db import Session_local


async def main():
    async with Session_local() as session:
        result = await session.execute(text("SELECT 1"))
        print("Connected", result.scalar_one())

asyncio.run(main())