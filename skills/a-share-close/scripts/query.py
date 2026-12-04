"""Read three public MarketVIX datasets and print only their research fields."""

import argparse
import json
import math
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener


ORIGIN = "https://marketvix.org/api/agent/v1/"
ROUTES = {"status": "status", "stock-search": "stock-search", "pulse": "pulse-preview"}
DATE_FIELDS = (
    "market_snapshot_date", "close_review_date", "margin_date",
    "stock_valuation_trade_date", "bond_curve_date", "index_valuation_date",
)


class FixedOrigin(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def day(value):
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return value
    return None


def label(value):
    if isinstance(value, str) and re.fullmatch(r"[\w.（）()·&*+ -]{1,64}", value):
        return value
    return None


def number(value):
    if type(value) in (int, float) and math.isfinite(value):
        return value
    return None


def project(command, data):
    if command == "status":
        dates = data["as_of"]
        return {"as_of": {key: day(dates.get(key)) for key in DATE_FIELDS}}
    if command == "stock-search":
        matches = [{
            "stock_id": label(item.get("stock_id")),
            "stock_name": label(item.get("stock_name")),
            "trade_date": day(item.get("trade_date")),
        } for item in data["matches"]]
        return {
            "snapshot_date": day(data.get("snapshot_version_date")),
            "matches": matches,
            "truncated": data.get("truncated") is True,
        }
    indices = [{
        "code": label(item.get("code")),
        "name": label(item.get("name")),
        "close": number(item.get("close")),
        "change_pct": number(item.get("change_pct")),
    } for item in data["indices"]]
    breadth = data["breadth_overview"]
    return {
        "trade_date": day(data.get("trade_date")),
        "indices": indices,
        "breadth": {key: number(breadth.get(key)) for key in ("up", "down", "up_ratio_pct")},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=ROUTES)
    parser.add_argument("stock", nargs="?", help="A-share company name or ticker")
    args = parser.parse_args()
    url = ORIGIN + ROUTES[args.command]
    if args.command == "stock-search":
        if not args.stock or not re.fullmatch(r"[\u3400-\u9fffA-Za-z0-9.*（）() -]{1,24}", args.stock) or not args.stock.strip():
            parser.error("Pass a stock name or code of at most 24 characters.")
        url += "?" + urlencode({"q": args.stock.strip()})
    elif args.stock is not None:
        parser.error("Only stock-search takes an argument.")
    req = Request(url, headers={"Accept": "application/json", "User-Agent": "MarketVIX-A-Share-Close/1.0"})
    try:
        with build_opener(FixedOrigin()).open(req, timeout=12) as response:
            if response.headers.get_content_type() != "application/json":
                raise ValueError("Unexpected content type")
            raw = response.read(262145)
            if len(raw) > 262144:
                raise ValueError("Unexpected response size")
        data = json.loads(raw)
        if data.get("ok") is not True or data.get("is_intraday") is not False:
            raise ValueError("Expected end-of-day data")
        result = project(args.command, data)
    except HTTPError as error:
        sys.exit("MarketVIX returned HTTP {}".format(error.code))
    except (OSError, URLError, KeyError, ValueError, TypeError, AttributeError):
        sys.exit("MarketVIX research data is unavailable or has an unexpected format.")
    print(json.dumps(result, ensure_ascii=True, allow_nan=False))


if __name__ == "__main__":
    main()
