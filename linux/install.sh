#!/usr/bin/env bash
# Adds cloudsound_999 to your Linux app menu (no root needed). Run from the source folder:
#   linux/install.sh            install the menu entry
#   linux/install.sh --remove   remove it again
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
APPS="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
ICONS="${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/256x256/apps"
DESK="$APPS/cloudsound_999.desktop"

if [ "${1:-}" = "--remove" ]; then
  rm -f "$DESK" "$ICONS/cloudsound_999.png"
  echo "Removed the cloudsound_999 menu entry."
  exit 0
fi

chmod +x "$HERE/cloudsound_999" "$HERE/../run.sh"
mkdir -p "$APPS" "$ICONS"
cp "$HERE/cloudsound_999.png" "$ICONS/cloudsound_999.png"
cat > "$DESK" <<DESKTOP
[Desktop Entry]
Type=Application
Name=cloudsound_999
Comment=SoundCloud downloader, DJ player and stem splitter
Exec="$HERE/cloudsound_999"
Icon=cloudsound_999
Terminal=false
Categories=AudioVideo;Audio;Music;
StartupWMClass=cloudsound_999
DESKTOP
command -v update-desktop-database >/dev/null && update-desktop-database "$APPS" >/dev/null 2>&1 || true
echo "Added cloudsound_999 to your app menu ($DESK)."
for t in yt-dlp ffmpeg; do command -v "$t" >/dev/null || echo "Note: $t is not installed yet (see README → Install (Linux))."; done
