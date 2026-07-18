import asyncio
from fastmcp import Client

client = Client("http://localhost:8000/mcp")

async def list_tools():
    async with client:
        tools = await client.list_tools()
        for tool in tools:
            print(f"Name: {tool.name}")
            print(f"Beschreibung: {tool.description}")
            print(f"Input-Schema: {tool.inputSchema}")
            print("---")

asyncio.run(list_tools())


async def call_tool(name: str):
    async with client:
        result = await client.call_tool("greet", {"name": name})
        print(result)
async def call_multiply(a:float, b:float):
    async with client:
        result = await client.call_tool("multiply", {"a": a, "b": b})
        print(result)

asyncio.run(call_tool("Ford"))
asyncio.run(call_multiply(3.0, 4))
