"""Real-site check against a running cloudsound_999 server. Stdlib only.

Adds one short public test link per site (the same links yt-dlp uses in its own tests), waits for each
download, and checks that an audio file lands on disk. It also checks that a Spotify link is refused with
a clear DRM message. Sites change and some block cloud machines, so CI treats a failure here as a warning.

Usage: python tests/sites.py <app url>
"""
import json
import os
import sys
import time
import urllib.request

APP = sys.argv[1].rstrip("/")
SITES = [
    ("SoundCloud", "https://soundcloud.com/ethmusic/lostin-powers-she-so-heavy"),
    ("YouTube", "https://www.youtube.com/watch?v=jNQXAC9IVRw"),
    ("Bandcamp", "https://youtube-dl.bandcamp.com/track/youtube-dl-test-song"),
    ("Mixcloud", "https://www.mixcloud.com/dholbach/cryptkeeper/"),
]


def api(path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(APP + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"null")


def jobs():
    return api("/api/state")["jobs"]


def try_site(name, url, timeout=600):
    before = {j["id"] for j in jobs()}
    api("/api/add", {"urls": [url]})
    end = time.time() + timeout
    while time.time() < end:
        mine = [j for j in jobs() if j["id"] not in before]
        if mine and all(j["status"] in ("done", "error") for j in mine):
            j = mine[0]
            if j["status"] == "error":
                return False, j.get("error") or "error"
            path = j.get("final_path") or ""
            if path and os.path.exists(path) and os.path.getsize(path) > 10_000:
                return True, f"{os.path.basename(path)} ({os.path.getsize(path) // 1024} KB)"
            return False, f"finished but no audio file: {path!r}"
        time.sleep(1)
    return False, "timed out"


def main():
    results = []
    api("/api/add", {"urls": ["https://open.spotify.com/track/4uLU6hMCjMI75M1A2tKUQC"]})
    time.sleep(0.5)
    notice = api("/api/state").get("notice") or ""
    results.append(("Spotify refused", "Spotify" in notice and "DRM" in notice, notice[:90]))
    for name, url in SITES:
        ok, detail = try_site(name, url)
        if not ok and ("not a bot" in detail or "anti-bot" in detail):
            ok, detail = None, "skipped: the site blocks this cloud machine (" + detail[:60] + ")"
        results.append((name, ok, detail))
    print("\nSite check:")
    for name, ok, detail in results:
        print(f"  {'SKIP' if ok is None else 'PASS' if ok else 'FAIL'}  {name:16} {detail}")
    if any(ok is False for _, ok, _ in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
