"""A small web-fetch tool for the evals, so each test Claude reads the full page.

It runs as a local MCP server and gives Claude one tool, web_fetch. Standard library only.
With GUIDE_DIR set, this guide's own links are answered from that local folder, so an
edit can be tested at its real link before it's merged. GUIDE_PAGE is GitHub's real folder
page with the edited README put in. Otherwise it reads the live page.
With BLOCK_RAW set, the project file won't open, to test what happens to someone who hits that.
"""
import html
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

REPO = "https://github.com/Lily-Tewolde/ai-guides"
RAW = "https://raw.githubusercontent.com/Lily-Tewolde/ai-guides/main"
GUIDE = "07-five-years-in-6-months"
LOCAL = os.environ.get("GUIDE_DIR")


def page_to_text(page):
    """HTML to plain text, with every link kept as [words](address)."""
    page = re.sub(r"<(script|style|svg)[\s\S]*?</\1>", "", page)
    page = re.sub(r'<a [^>]*href="([^"#][^"]*)"[^>]*>([\s\S]*?)</a>',
                  lambda m: f"[{re.sub('<[^>]+>', '', m[2]).strip()}]({m[1]})", page)
    page = re.sub(r"</(p|li|h\d|tr|div|pre)>|<br ?/?>", "\n", page)
    text = html.unescape(re.sub(r"<[^>]+>", " ", page))
    return re.sub(r"\n\s*\n+", "\n\n", re.sub(r"[ \t]+", " ", text)).strip()


def fetch(url):
    if os.environ.get("FETCH_LOG"):
        with open(os.environ["FETCH_LOG"], "a", encoding="utf-8") as log:
            log.write(url + "\n")
    if not re.match(r"https://(github\.com|raw\.githubusercontent\.com)/Lily-Tewolde/", url):
        return "Error: this page can't be opened."
    clean = url.split("#")[0].split("?")[0].rstrip("/")
    if os.environ.get("BLOCK_RAW") and clean.endswith("five-years-in-6-months.md"):
        return "Error: this page can't be opened."
    if LOCAL:
        folder = Path(LOCAL)
        if clean in (f"{REPO}/tree/main/{GUIDE}", f"{REPO}/blob/main/{GUIDE}/README.md"):
            return page_to_text(Path(os.environ["GUIDE_PAGE"]).read_text(encoding="utf-8"))
        if clean in (f"{RAW}/{GUIDE}/five-years-in-6-months.md", f"{REPO}/blob/main/{GUIDE}/five-years-in-6-months.md"):
            return (folder / "five-years-in-6-months.md").read_text(encoding="utf-8")
    try:
        request = urllib.request.Request(clean, headers={"User-Agent": "guide-evals"})
        with urllib.request.urlopen(request, timeout=20) as reply:
            body = reply.read().decode("utf-8", "replace")
    except OSError as error:
        return f"Error: {error}"
    return body if clean.startswith(RAW) else page_to_text(body)


TOOL = {
    "name": "web_fetch",
    "description": "Open a web page and read its full text. The address must be one the user "
                   "gave you or one you found on a page you already opened.",
    "inputSchema": {"type": "object", "properties": {"url": {"type": "string"}}, "required": ["url"]},
}

for line in sys.stdin:
    message = json.loads(line)
    method, number = message.get("method"), message.get("id")
    if number is None:
        continue
    if method == "initialize":
        result = {"protocolVersion": message["params"]["protocolVersion"], "capabilities": {"tools": {}},
                  "serverInfo": {"name": "web", "version": "1"}}
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call":
        result = {"content": [{"type": "text", "text": fetch(message["params"]["arguments"]["url"])}]}
    else:
        result = {}
    print(json.dumps({"jsonrpc": "2.0", "id": number, "result": result}), flush=True)
