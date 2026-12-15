#!/usr/bin/env bash
# cloudsound_999 launcher: ./run.sh   (set PORT=xxxx to change the port, NO_BROWSER=1 to skip opening it)
set -euo pipefail
cd "$(dirname "$0")"
PORT="${PORT:-9990}"
# The Mac app keeps the virtualenv in the user's data folder (the .app bundle may be read-only).
VENV="${CS999_VENV:-$PWD/.venv}"

# how to install a missing tool on this system
install_hint() {
  if [ "$(uname)" = Darwin ]; then echo "brew install $1"
  elif command -v apt-get >/dev/null; then echo "sudo apt install $2"
  elif command -v dnf >/dev/null; then echo "sudo dnf install $3"
  elif command -v pacman >/dev/null; then echo "sudo pacman -S $4"
  elif command -v zypper >/dev/null; then echo "sudo zypper install $3"
  else echo "your package manager ($1)"; fi
}

PY="$(command -v python3 || true)"
if [ -z "$PY" ]; then echo "python3 not found. Install it with: $(install_hint python 'python3 python3-venv' python3 python)" >&2; exit 1; fi
if ! "$PY" -c "import venv, ensurepip" 2>/dev/null; then
  echo "Python's venv module is missing. Install it with: $(install_hint python python3-venv python3 python)" >&2; exit 1
fi

if [ ! -x "$VENV/bin/python" ]; then
  echo "• creating virtualenv ($VENV)…"
  "$PY" -m venv "$VENV"
fi
if ! "$VENV/bin/python" -c "import fastapi, uvicorn" 2>/dev/null; then
  echo "• installing Python dependencies…"
  "$VENV/bin/pip" install -q -r requirements.txt
fi

for tool in yt-dlp ffmpeg; do
  if ! command -v "$tool" >/dev/null 2>&1 && [ ! -x "/opt/homebrew/bin/$tool" ] && [ ! -x "/usr/local/bin/$tool" ]; then
    if [ "$tool" = yt-dlp ] && [ "$(uname)" != Darwin ]; then
      hint="pipx install \"yt-dlp[default,curl-cffi]\"   (distro packages are often too old)"
    else
      hint="$(install_hint "$tool" "$tool" "$tool" "$tool")"
    fi
    echo "! $tool not found — install with: $hint   (the app will show this too)"
  fi
done

URL="http://127.0.0.1:$PORT"
echo "• cloudsound_999 → $URL   (Ctrl+C to stop)"
if [ -z "${NO_BROWSER:-}" ]; then
  if [ "$(uname)" = Darwin ]; then (sleep 1.2; open "$URL") &
  elif command -v xdg-open >/dev/null; then (sleep 1.2; xdg-open "$URL" >/dev/null 2>&1) &
  fi
fi
exec "$VENV/bin/python" -m uvicorn server:app --host 127.0.0.1 --port "$PORT" --log-level warning --timeout-graceful-shutdown 3
