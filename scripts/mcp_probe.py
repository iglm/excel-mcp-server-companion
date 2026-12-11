"""Sonda MCP (stdio, JSON-RPC) para excel-mcp-server. NO ejecutada aún:
espera autorización expresa para correr el servidor upstream por vía oficial.
Uso previsto:  uvx excel-mcp-server stdio --allow-dir ./sintetico  (como subproceso)
y luego initialize -> tools/list -> create_workbook -> write_range -> describe_sheet -> read_range.
"""
import json, subprocess, sys

def send(p, obj):
    p.stdin.write(json.dumps(obj) + "\n"); p.stdin.flush()
    return json.loads(p.stdout.readline())

if __name__ == "__main__":
    cmd = sys.argv[1:] or ["uvx", "excel-mcp-server", "stdio", "--allow-dir", "./sintetico"]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    print(send(p, {"jsonrpc":"2.0","id":1,"method":"initialize","params":{
        "protocolVersion":"2025-06-18","capabilities":{},
        "clientInfo":{"name":"excel-mcp-companion","version":"0.1.0"}}}))
    p.stdin.write(json.dumps({"jsonrpc":"2.0","method":"notifications/initialized"})+"\n"); p.stdin.flush()
    print(send(p, {"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}))
    p.terminate()
