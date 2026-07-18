from fastmcp import FastMCP

mcp = FastMCP("My first FastMCP server ")
@mcp.tool
def greet (name: str):
    return f"Hello, {name}!"
@mcp.tool
def multiply(a: float, b: float) -> float:
    """Multiplies two numbers together."""
    return a * b


if __name__ == "__main__":
    mcp.run(transport="http", port=8000)

