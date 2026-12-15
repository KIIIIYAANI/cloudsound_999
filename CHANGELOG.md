# Changelog

## Unreleased — pocket sampler (mobile)

- **New: cloudsound_999 for your phone** (`mobile/`). A 4-track looper and sampler that installs to the home screen. Record from the phone mic or a plugged-in mic, or import audio. Loop tracks in sync, chop them automatically by low/mid/high frequency or by hand (cut, drag, scrub), keep every cut in the Sound Bay, and play them on 9 pads in a pull-up drawer. Master record saves the whole mix as a WAV tape.
- The desktop app serves it at http://127.0.0.1:9990/mobile/, and a GitHub Pages workflow publishes it for phones.

## 3.3.0 — Any link, MP3 and drag-out stems

- **Paste links from almost any site, not only SoundCloud:** YouTube, Bandcamp, Mixcloud, Vimeo, Audiomack and the ~1,800 other sites yt-dlp supports. Artist pages, channels, albums and playlists expand into one row per track.
- **Spotify, Apple Music, Tidal, Deezer and Amazon Music links are refused with a clear message.** These services lock their audio with DRM, so no app can save it. Paste a SoundCloud, Bandcamp, YouTube or Mixcloud link to the same song.
- **YouTube needs Deno** (a small JavaScript runtime). The Windows app ships with it. On Mac run `brew install deno`. On Linux see deno.com. Node or Bun also work. The status bar shows *YouTube ok* or *YouTube needs Deno*.
- **Downloads are now MP3 at 320 kbps by default.** If you never changed the format, your setting moves from *Original* to MP3. You can still pick Original, M4A, Opus, FLAC or WAV in Settings.
- **Stems are MP3 (320 kbps) by default.** Settings → Stems → *Stems file type* switches back to 16-bit WAV.
- **Drag out:** click a track's **✓ 4** in the Stems column (or right-click → *Drag out song / stems…*). Drag **Whole song**, **All stems** or a single stem into your DAW, Finder or the desktop. On the Mac, *All stems* drags every stem file in one go. On Windows a drag carries one file, so *All stems* arrives as one zip, and *Show in Explorer* gives you the separate files.
- **Update notices:** the app checks GitHub at start and every 12 hours and shows a banner when a new version is out, with **Download**, **What's new** and **Later**. Settings has *Check now* and a switch to turn it off.
- **Faster stems on NVIDIA GPUs:** on Windows and Linux PCs with an NVIDIA graphics card, the stems engine installs the CUDA build of PyTorch, so splits run on the GPU.
- **Linux:**
  - `linux/install.sh` adds cloudsound_999 to the app menu. It opens in its own window and starts the server for you.
  - *Show in folder* highlights the file in your file manager, and **Browse…** opens a folder picker (zenity or kdialog).
  - The stems engine uses the CPU-only PyTorch build on PCs without an NVIDIA GPU: about 3 GB less to download.
  - `run.sh` gives apt / dnf / pacman install hints and opens the browser with `xdg-open`.
- **Builds:** GitHub now tests every change on Linux (including a real stem split) and builds the Mac app. Releases get the Mac DMG and zip automatically, next to the Windows zip.

## 3.2.0 — Stems

- **Split any download into stems**: vocals, drums, bass and the rest (or 6 stems, adding guitar and piano). Use the new **Stems** column in Organize, or right-click a track → *Split into stems*. Stems are 16-bit WAV files in a `Stems/<track>` folder next to the track; **✓ 4** opens it.
- Settings → Stems: split every finished download automatically, choose 4 or 6 stems, and see or remove the stems engine.
- Stems use [Demucs](https://github.com/facebookresearch/demucs) (Meta's open-source model, MIT) on your own computer. Nothing is uploaded. The engine is not part of the app download: the first time you ask for stems, the app asks, then downloads it once (a few hundred MB, under 1 GB on disk) into its own data folder. On Apple Silicon it uses the GPU: a 4-minute track takes about a minute.
- Splitting runs one track at a time at low priority. A split that the app quit in the middle of starts again next launch. Removing a track with "delete files" also deletes its stems.

## 3.1.1

- HotFries is on fire throughout: tall flickering flames rise up the whole window behind the panels, sparks drift to the top, and a flame trim licks along the top of the player and track list. It all burns faster while downloads run (and stays still if your system has Reduce Motion on).

## 3.1.0 — Windows

- **cloudsound_999 now runs on Windows 10 and 11** (64-bit). Download `cloudsound_999-3.1.0-windows.zip`, extract it and run `cloudsound_999.exe`. yt-dlp and FFmpeg are included, and yt-dlp updates itself weekly.
- The Windows app opens in its own window and quits when you close it. Pause and resume, Show in Explorer, the folder picker and Ctrl+1–7 skin switching all work.
- On Windows, BPM and key come from tags first, then from the built-in analyser (Essentia, used on the Mac, has no Windows build).
- `run.bat` runs from source on Windows.
- An end-to-end test (download, pause and resume, analysis, playback, delete) now runs on every Windows build.

## 3.0.1

- Skins renamed: **Matrix** (was 2001), **LymeWire**, **Napsterr**, **JoeKool**, **POSTAL**. A skin you already picked carries over automatically.
- The User menu closes as soon as you pick a skin.
- The selected and playing track's title stays readable in every skin (it was hard to see in Napsterr and Noir).
- The page accepts `?skin=`, `?view=` and `?play=1` link parameters.
- Screenshots in the README.
- Released under the MIT license.

## 3.0.0 — first public release

cloudsound_999 is a local SoundCloud downloader and DJ-minded player for macOS.

**Download**
- Queue SoundCloud tracks, playlists, sets and profiles. Each row shows progress, speed and ETA, with pause, resume and remove (optionally deleting the files).
- Drop links onto the Dock icon or the window, or use right-click → Services → *Add to cloudsound_999 Queue*.
- Choose the output folder, the number of simultaneous downloads, a speed limit and the audio format (original, MP3, M4A, Opus, FLAC or WAV). Metadata and cover art are embedded.

**Play**
- A built-in player for finished tracks: play, pause, previous and next, with a seek bar, album art and an **Auto** toggle for auto-play. Space plays and pauses, and the media keys work.
- A live oscilloscope drawn in each skin's own style.

**Organize (for DJs)**
- A tab listing title, artist, BPM and key, with keys shown as colour-coded Camelot badges.
- Sort by any column. Sorting by Key follows the Camelot wheel, so compatible keys sit together.
- Search (⌘F) by name, BPM (`128`, `120-130`), Camelot key (`8A`) or key name (`Fm`, `Abmaj`).

**BPM and key accuracy**
- Values already written by a DJ tool are used first. That covers Mixed In Key, rekordbox, Serato, Traktor and Mixxx, in MP3, M4A and other tag formats, including Open Key notation.
- Otherwise the app detects them with Essentia. Tempo is cross-checked by two independent estimators, and key is voted on by three key profiles (general, electronic and KeyFinder's).
- `?` marks results the detectors disagreed on, and `TAG` marks values that came from the file's tags.
- A **BPM range** setting (like DJ software) fixes half- and double-speed readings. There are presets for hip-hop, general, drum & bass and hardcore.
- Hover a BPM to use ½ / ×2, double-click it to type a value, or use *Analyse BPM/key again* to re-read tags after running files through a DJ tool.

**Skins**
- Matrix (Y2K techno), LymeWire, Napsterr, HotFries, JoeKool, POSTAL and Noir.
- Switch with ⌘1–⌘7 or the User menu.

**Requirements**
- macOS 12 or later, on Apple Silicon or Intel.
- Homebrew packages: `python`, `yt-dlp` and `ffmpeg`.
- On first launch the app adds its Python packages, plus Essentia (about 60 MB), to its own folder in `~/Library/Application Support/cloudsound_999`.
