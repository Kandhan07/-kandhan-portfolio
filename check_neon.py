
import asyncio
import os
import asyncpg


async def test_connection():
    try:
        database_url = os.environ["NEON_DATABASE_URL"]

        connection = await asyncpg.connect(
            database_url,
            ssl="require"
        )

        result = await connection.fetchval("SELECT 1")

        print("SUCCESS: Connected to Neon PostgreSQL!")
        print("Query result:", result)

        await connection.close()

    except Exception as error:
        print("DATABASE CONNECTION FAILED")
        print(type(error).__name__, str(error))


asyncio.run(test_connection())
