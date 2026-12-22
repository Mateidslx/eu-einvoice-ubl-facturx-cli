#!/usr/bin/env python3
"""Zero-dependency CLI to validate EU E-Invoices (UBL 2.1 / Factur-X / EN 16931) via RapidAPI."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

RAPIDAPI_HOST = "eu-e-invoice-factur-x-ubl-validator-api.p.rapidapi.com"


def call_api(endpoint: str, xml_content: str, api_key: str) -> dict:
    url = f"https://{RAPIDAPI_HOST}{endpoint}"
    payload = json.dumps({"xml": xml_content}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": RAPIDAPI_HOST,
            "User-Agent": "eu-einvoice-ubl-facturx-cli/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:300]
        raise RuntimeError(f"HTTP {exc.code}: {body}") from exc
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Request failed: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate EU e-invoices (UBL 2.1 / EN 16931 / Factur-X) or convert UBL XML to JSON."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    for cmd in ("validate", "to-json"):
        p = sub.add_parser(cmd)
        p.add_argument("xml_file", help="Path to the UBL 2.1 / CII e-invoice XML file")

    args = parser.parse_args()
    api_key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not api_key:
        print("Error: RAPIDAPI_KEY environment variable is required.", file=sys.stderr)
        print(f"Get a free API key at https://rapidapi.com/MateiDeSaintLeger/api/eu-e-invoice-factur-x-ubl-validator-api", file=sys.stderr)
        return 2

    if not os.path.isfile(args.xml_file):
        print(f"Error: file not found: {args.xml_file}", file=sys.stderr)
        return 2
    if os.path.getsize(args.xml_file) > 256 * 1024:
        print("Error: XML file exceeds 256 KB limit.", file=sys.stderr)
        return 2
    with open(args.xml_file, "r", encoding="utf-8") as fh:
        xml_content = fh.read()

    endpoint = "/v2/einvoice/validate-ubl" if args.command == "validate" else "/v2/einvoice/xml-to-json"
    try:
        result = call_api(endpoint, xml_content, api_key)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.command == "validate" and result.get("valid") is False:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
