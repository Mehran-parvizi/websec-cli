# websec-cli

A small command-line toolkit for web security checks.

## Commands

### headers

Check whether common security headers are present on a URL.

    websec-toolkit headers https://example.com

### robots

List the disallowed paths from a site's `robots.txt`.

    websec-toolkit robots https://example.com

## Install

    pip install -e .

## Tests

    python -m pytest

## Disclaimer

Use only on targets you are authorized to test.
