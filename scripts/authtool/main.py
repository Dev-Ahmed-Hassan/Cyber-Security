#!/usr/bin/env python3
"""
authtool — single-file Python toolkit for auth-page checks.

Usage:
    python3 main.py                  # interactive menu
    python3 main.py target --base-url https://example.com
    python3 main.py fetch            # fetch login page & verify it is reachable
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import requests

CONFIG_PATH = Path.home() / ".authtool_target.json"


# ---------------------------------------------------------------------------
# Terminal colors (auto-disabled when output is redirected)
# ---------------------------------------------------------------------------
class C:
    _on = sys.stdout.isatty()
    RESET = "\033[0m" if _on else ""
    BOLD = "\033[1m" if _on else ""
    DIM = "\033[2m" if _on else ""
    RED = "\033[31m" if _on else ""
    GREEN = "\033[32m" if _on else ""
    YELLOW = "\033[33m" if _on else ""
    CYAN = "\033[36m" if _on else ""


# ---------------------------------------------------------------------------
# Target configuration
# ---------------------------------------------------------------------------
@dataclass
class Target:
    base_url: str = ""
    login_path: str = "/login"
    notes: str = ""

    @property
    def login_url(self) -> str:
        if not self.base_url:
            return ""
        return self.base_url.rstrip("/") + "/" + self.login_path.lstrip("/")

    def is_configured(self) -> bool:
        return bool(self.base_url.strip())

    def save(self, path: Path = CONFIG_PATH) -> None:
        path.write_text(json.dumps(asdict(self), indent=2))

    @classmethod
    def load(cls, path: Path = CONFIG_PATH) -> "Target":
        if not path.exists():
            return cls()
        try:
            data = json.loads(path.read_text())
            return cls(
                base_url=data.get("base_url", ""),
                login_path=data.get("login_path", "/login"),
                notes=data.get("notes", ""),
            )
        except Exception:
            return cls()


def configure_target_interactive(target: Target) -> Target:
    print(f"{C.BOLD}Target configuration{C.RESET}")
    if target.is_configured():
        print(f"  Current URL: {C.GREEN}{target.login_url}{C.RESET}")
        if target.notes:
            print(f"  Notes:       {target.notes}")
        if input("Keep this target? [Y/n]: ").strip().lower() != "n":
            return target
        target = Target()

    base_url = input("Base URL (e.g. https://example.com): ").strip()
    while not base_url:
        base_url = input("Base URL can't be empty: ").strip()
    target.base_url = base_url.rstrip("/")

    login_path = input(f"Login path [{target.login_path}]: ").strip()
    if login_path:
        target.login_path = login_path

    notes = input("Notes (optional): ").strip()
    if notes:
        target.notes = notes

    if input("Save target for next run? [Y/n]: ").strip().lower() != "n":
        target.save()
        print(f"{C.DIM}Saved to {CONFIG_PATH}{C.RESET}")

    return target


# ---------------------------------------------------------------------------
# Feature 1: Login fetcher & reachability verifier
# ---------------------------------------------------------------------------
def build_session(proxy: str | None = None, insecure: bool = False) -> requests.Session:
    session = requests.Session()
    if proxy:
        session.proxies.update({"http": proxy, "https": proxy})
    session.verify = not insecure
    if insecure:
        import urllib3

        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    return session


def fetch_and_verify(
    target: Target,
    proxy: str | None = None,
    insecure: bool = False,
    timeout: float = 10.0,
) -> bool:
    """Fetch target.login_url and verify that it is reachable and looks like a login page."""
    url = target.login_url
    session = build_session(proxy=proxy, insecure=insecure)

    print(f"[*] Checking {url}")
    try:
        t0 = time.perf_counter()
        resp = session.get(url, timeout=timeout, allow_redirects=True)
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
    except requests.RequestException as exc:
        print(f"{C.RED}[FAIL] Unreachable: {exc}{C.RESET}")
        return False

    reachable = 200 <= resp.status_code < 400
    status_color = C.GREEN if reachable else C.YELLOW
    print(
        f"    Status:   {status_color}{resp.status_code} {resp.reason}{C.RESET} "
        f"| Size: {len(resp.text)} bytes | Time: {elapsed_ms} ms"
    )

    if resp.history:
        chain = " -> ".join(f"{r.status_code} {r.url}" for r in resp.history)
        print(f"    Redirect: {chain} -> {resp.url}")

    has_form = bool(re.search(r"<form\b", resp.text, re.I))
    has_password = bool(re.search(r"<input\b[^>]*type=[\"']?password\b", resp.text, re.I))
    print(f"    Form:     {'yes' if has_form else 'no'} | Password input: {'yes' if has_password else 'no'}")

    if reachable and has_password:
        print(f"{C.GREEN}[OK] Login page is reachable and contains a password field.{C.RESET}")
    elif reachable:
        print(f"{C.YELLOW}[WARN] URL is reachable, but no password field was detected.{C.RESET}")
    else:
        print(f"{C.RED}[FAIL] Unexpected HTTP status {resp.status_code}.{C.RESET}")

    return reachable


# ---------------------------------------------------------------------------
# Interactive menu & CLI
# ---------------------------------------------------------------------------
def run_menu() -> None:
    target = Target.load()
    print(f"{C.CYAN}{C.BOLD}\n  authtool — single-file edition{C.RESET}\n")

    while True:
        print(f"{C.BOLD}Target:{C.RESET} {target.login_url or C.YELLOW + '(not set)' + C.RESET}")
        print()
        print("  t) Configure target")
        print("  1) Fetch & verify login page")
        print("  q) Quit")
        print()

        choice = input("Select: ").strip().lower()
        if choice == "q":
            print("Bye.")
            return
        if choice == "t":
            target = configure_target_interactive(target)
        elif choice == "1":
            if not target.is_configured():
                print(f"{C.RED}Set a target first (option 't').{C.RESET}")
            else:
                fetch_and_verify(target)
        else:
            print(f"{C.RED}Unrecognized choice.{C.RESET}")
        print()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="authtool", description="Single-file auth-page checker.")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("menu", help="Launch interactive menu (default)")

    target_p = sub.add_parser("target", help="Save target URL and login path")
    target_p.add_argument("--base-url", required=True)
    target_p.add_argument("--login-path", default="/login")
    target_p.add_argument("--notes", default="")

    fetch_p = sub.add_parser("fetch", help="Fetch login page and verify reachability")
    fetch_p.add_argument("--base-url", help="Override saved base URL for this run")
    fetch_p.add_argument("--login-path", help="Override saved login path for this run")
    fetch_p.add_argument("--proxy", help="Proxy URL (e.g. http://127.0.0.1:8080)")
    fetch_p.add_argument("--insecure", action="store_true", help="Disable TLS verification")
    fetch_p.add_argument("--timeout", type=float, default=10.0, help="Request timeout in seconds")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command in (None, "menu"):
        run_menu()
        return

    if args.command == "target":
        target = Target(base_url=args.base_url.rstrip("/"), login_path=args.login_path, notes=args.notes)
        target.save()
        print(f"Saved target: {target.login_url}")
        return

    if args.command == "fetch":
        target = Target.load()
        if args.base_url:
            target.base_url = args.base_url.rstrip("/")
        if args.login_path:
            target.login_path = args.login_path

        if not target.is_configured():
            parser.error("No target configured. Run `python3 main.py target --base-url https://...` or pass --base-url.")

        ok = fetch_and_verify(
            target,
            proxy=args.proxy,
            insecure=args.insecure,
            timeout=args.timeout,
        )
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
