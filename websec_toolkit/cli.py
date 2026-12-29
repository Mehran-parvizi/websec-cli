"""Command line interface."""
import argparse

from .headers import check_headers
from .robots import disallowed_paths, fetch_robots


def cmd_headers(args) -> int:
    try:
        results = check_headers(args.url)
    except Exception as exc:
        print(f"Request failed: {exc}")
        return 1
    for name, value in results.items():
        status = "present" if value else "MISSING"
        print(f"[{status:7}] {name}")
        if value:
            print(f"          {value}")
    return 0


def cmd_robots(args) -> int:
    try:
        text = fetch_robots(args.url)
    except Exception as exc:
        print(f"Request failed: {exc}")
        return 1
    for path in disallowed_paths(text):
        print(path)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="websec-toolkit",
        description="Web security checks",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_headers = sub.add_parser("headers", help="check security headers")
    p_headers.add_argument("url")
    p_headers.set_defaults(func=cmd_headers)

    p_robots = sub.add_parser("robots", help="list disallowed paths from robots.txt")
    p_robots.add_argument("url")
    p_robots.set_defaults(func=cmd_robots)

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
