"""Stdio bridge to the hosted FarsiRouter MCP server.

Each JSON-RPC line read from stdin is posted to the server and its answer is
written to stdout. FARSIROUTER_API_KEY is optional; only the get_balance tool
needs it.
"""

import json
import os
import sys
import urllib.error
import urllib.request

__version__ = "1.0.0"

URL = "https://farsirouter.ir/mcp"
TIMEOUT_SECONDS = 60


def _write(message):
    data = json.dumps(message, ensure_ascii=False, separators=(",", ":")) + "\n"
    sys.stdout.buffer.write(data.encode("utf-8"))
    sys.stdout.buffer.flush()


def _failure(message_id, code, text):
    return {"jsonrpc": "2.0", "id": message_id, "error": {"code": code, "message": text}}


def _post(body, protocol_version):
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "farsirouter-mcp-pypi/" + __version__,
    }
    key = os.environ.get("FARSIROUTER_API_KEY", "").strip()
    if key:
        headers["Authorization"] = "Bearer " + key
    if protocol_version:
        headers["MCP-Protocol-Version"] = protocol_version
    request = urllib.request.Request(URL, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        # The server explains a refusal (429, 413) in a JSON-RPC body.
        return error.code, error.read()


def main():
    if "--version" in sys.argv[1:]:
        print(__version__)
        return

    protocol_version = None
    # One message at a time, so answers keep the order of the requests.
    for raw in iter(sys.stdin.buffer.readline, b""):
        line = raw.strip()
        if not line:
            continue
        try:
            message = json.loads(line.decode("utf-8"))
        except ValueError:
            _write(_failure(None, -32700, "Parse error"))
            continue

        # A notification has no id and must get no answer, not even an error.
        is_batch = isinstance(message, list)
        is_request = isinstance(message, dict) and "id" in message and "method" in message
        message_id = message["id"] if is_request else None
        try:
            status, body = _post(line, protocol_version)
        except OSError as error:
            if is_batch or is_request:
                _write(_failure(message_id, -32000, "Could not reach %s: %s" % (URL, error)))
            continue
        if not body or not (is_batch or is_request):
            continue
        try:
            answer = json.loads(body.decode("utf-8"))
        except ValueError:
            _write(_failure(message_id, -32000, "The FarsiRouter MCP server answered HTTP %d." % status))
            continue
        if isinstance(answer, dict):
            # Errors raised before the message was read (429, 413) carry no id.
            if answer.get("id") is None:
                answer["id"] = message_id
            if is_request and message["method"] == "initialize" and "result" in answer:
                protocol_version = answer["result"].get("protocolVersion")
        _write(answer)
