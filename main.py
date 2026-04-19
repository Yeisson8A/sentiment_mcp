import asyncio
from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
import mcp.types as types

from application.service import SentimentService
from infrastructure.hf_client import HuggingFaceClient

# Inyección de dependencias simple
client = HuggingFaceClient()
service = SentimentService(client)
server = Server("layered-sentiment-server")

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="analyze_text",
            description="Analiza profesionalmente el sentimiento de un texto.",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {"type": "string"}
                },
                "required": ["text"],
            },
        )
    ]

@server.call_tool()
async def handle_call_tool(name: str, arguments: dict | None) -> list[types.TextContent]:
    if name == "analyze_text":
        text = arguments.get("text", "")
        summary = await service.analyze(text)
        return [types.TextContent(type="text", text=summary)]
    raise ValueError("Tool not found")

async def main():
    async with stdio_server() as (read, write):
        await server.run(read, write, InitializationOptions(
            server_name="sentiment-server",
            server_version="1.0.0",
            capabilities=server.get_capabilities(
                notification_options=NotificationOptions(),
                experimental_capabilities={},
            ),
        ))

if __name__ == "__main__":
    asyncio.run(main())