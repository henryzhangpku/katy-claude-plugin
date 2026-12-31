#!/usr/bin/env python3
"""Validate connector templates; optionally check anonymous public discovery."""
import argparse
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
SITE = "https://research.quantsignals.xyz"
READ_TOOLS = {
    "qs-research": ["qs_research_katy_forecast", "qs_research_options_iv", "qs_research_news"],
    "fst": ["qs_fst_read", "qs_fst_track_record"],
}


def load(path):
    return json.loads(path.read_text())


def validate_templates():
    native = load(HERE / "mcp-servers.json")["mcpServers"]
    stdio = load(HERE / "stdio-servers.json")["mcpServers"]
    jarvis = {s["name"]: s for s in load(HERE / "openjarvis-servers.json")}
    assert set(native) == set(stdio) == set(jarvis) == set(READ_TOOLS)
    for name, plugin in (("qs-research", "katy"), ("fst", "fst")):
        manifest = load(HERE.parent / "plugins" / plugin / "mcp.json")["mcpServers"][name]
        url = manifest["url"]
        assert native[name] == {"type": "streamable-http", "url": url}
        for cfg in (stdio[name], jarvis[name]):
            assert cfg["command"] == "mcp-remote"
            assert cfg["args"][:3] == [url, "--transport", "http-only"]
            assert not {"token", "headers", "env"}.intersection(cfg)
        assert jarvis[name]["include_tools"] == READ_TOOLS[name]
        auth = manifest["extensions"]["com.openai"]["auth"]
        assert auth["type"] == "oauth" and auth["client"]["mode"] == "dcr"
    assert stdio["qs-research"]["args"][-2:] == ["--ignore-tool", "qs_research_my_*"]
    print("PASS: native, stdio and OpenJarvis templates match KATY/FST manifests")
    return native


def get_public_json(url):
    with urlopen(url, timeout=10) as response:
        assert response.status == 200
        return json.load(response)


def check_discovery(native):
    issuer = get_public_json(SITE + "/.well-known/oauth-authorization-server")
    assert issuer["issuer"] == SITE
    for key, path in (("authorization_endpoint", "/oauth/authorize"),
                      ("token_endpoint", "/oauth/token"),
                      ("registration_endpoint", "/oauth/register")):
        assert issuer[key] == SITE + path
    assert "S256" in issuer["code_challenge_methods_supported"]
    assert "authorization_code" in issuer["grant_types_supported"]
    assert "none" in issuer["token_endpoint_auth_methods_supported"]
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
        "protocolVersion": "2025-03-26", "capabilities": {},
        "clientInfo": {"name": "QS Local AI discovery check", "version": "1"}}}).encode()
    for name, server in native.items():
        url = server["url"]
        metadata_url = SITE + "/.well-known/oauth-protected-resource" + ("/mcp/fst" if name == "fst" else "")
        request = Request(url, data=payload, method="POST", headers={
            "Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
        try:
            with urlopen(request, timeout=10) as response:
                raise AssertionError(f"{name}: expected 401, got {response.status}")
        except HTTPError as error:
            assert error.code == 401, f"{name}: expected 401, got {error.code}"
            assert f'resource_metadata="{metadata_url}"' in error.headers.get("WWW-Authenticate", "")
            error.close()
        metadata = get_public_json(metadata_url)
        assert metadata["resource"] == url and SITE in metadata["authorization_servers"]
        print(f"PASS: {name} 401; protected-resource metadata and OAuth issuer verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="check public anonymous OAuth discovery")
    args = parser.parse_args()
    native = validate_templates()
    if args.online:
        check_discovery(native)
