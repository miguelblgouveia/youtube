## Para iniciar o servidor
npx @modelcontextprotocol/inspector uv run server.py

## Necessário editar ficheiro de configuração de Claude Desktop (C:\Users\miguelbrunogouveia\AppData\Roaming\Claude\claude_desktop_config.json)
{
    "mcpServers": {
        "youtube": {
            "command": "uv",
            "args": [
                "--directory", 
                "D:/dev/PythonProjects/MCP Servers/youtube",
                "run", 
                "server.py"
            ]
        }
    }
}