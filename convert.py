import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

SOURCE_URL = "http://141.164.53.195/live/korea-live.json"
OUTPUT_FILE = Path(__file__).resolve().parent / "korea-live.m3u"
TIMEOUT = 60


def clean(value):
    return str(value or "").replace('"', "'").replace("\r", " ").replace("\n", " ").strip()


def fetch_channels():
    request = urllib.request.Request(
        SOURCE_URL,
        headers={"User-Agent": "Mozilla/5.0 (compatible; M3U-Converter/1.0)"},
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            data = json.load(response)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP error {e.code}: {e.reason}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"Network error: {e.reason}") from e
    except TimeoutError:
        raise RuntimeError(f"Request timed out after {TIMEOUT}s") from None
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Invalid JSON from source: {e}") from e

    if not isinstance(data, list):
        raise RuntimeError(f"Expected a JSON list, got {type(data).__name__}")
    if not data:
        raise RuntimeError("Source returned an empty channel list")

    return data


def build_m3u(channels):
    lines = ["#EXTM3U"]
    entry_count = 0

    for channel in channels:
        if not isinstance(channel, dict):
            continue

        title = clean(channel.get("title") or channel.get("name") or "Unnamed")
        name = clean(channel.get("name") or title)
        group = clean(channel.get("group"))
        logo = clean(channel.get("logo"))
        headers = channel.get("headers") or {}
        if not isinstance(headers, dict):
            headers = {}

        for uri in channel.get("uris") or []:
            uri = str(uri).strip()
            if not uri:
                continue
            lines.append(
                f'#EXTINF:-1 tvg-name="{name}" tvg-logo="{logo}" '
                f'group-title="{group}",{title}'
            )
            if headers.get("user-agent"):
                lines.append(
                    f'#EXTVLCOPT:http-user-agent={str(headers["user-agent"]).strip()}'
                )
            if headers.get("cookie"):
                lines.append(
                    f'#EXTVLCOPT:http-cookie={str(headers["cookie"]).strip()}'
                )
            lines.append(uri)
            entry_count += 1

    if entry_count == 0:
        raise RuntimeError("No valid stream URIs found in source data")

    return lines, entry_count


def main():
    try:
        channels = fetch_channels()
        lines, entry_count = build_m3u(channels)
        OUTPUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(
            f"Updated {OUTPUT_FILE.name}: "
            f"{len(channels)} channels, {entry_count} stream entries"
        )
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"File write error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
