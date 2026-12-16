import asyncio

from fastmcp import Client

client = Client("http://localhost:8200/mcp")

async def call_list_employees():
    async with client:
        result = await client.call_tool("list_employees")
        print(result)
asyncio.run(call_list_employees())

async def get_employee(id:int):
    async with client:
        result = await client.call_tool("get_employee", {"id": id})
        print(result)
asyncio.run(get_employee(102))