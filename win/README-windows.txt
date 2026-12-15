cloudsound_999 for Windows
==========================

INSTALL
1. Right-click the downloaded zip > Extract All. Keep the extracted folder somewhere
   permanent, such as Documents or C:\Programs. Don't run it from inside the zip.
2. Open the folder and double-click cloudsound_999.exe.
3. Windows may show "Windows protected your PC" because the app isn't code-signed.
   Click "More info", then "Run anyway". You only need to do this once.
4. The app opens in its own window. Close the window to quit. Downloads that weren't
   finished come back as Paused next time.

Tip: right-click cloudsound_999.exe > Show more options > Send to > Desktop (create
shortcut), or pin it to Start.

INCLUDED
yt-dlp (downloading), FFmpeg (conversion, tags, cover art), Deno (lets yt-dlp read
YouTube) and uv (sets up the optional stems engine) are in the "tools" folder.
You don't need to install anything else. yt-dlp updates itself about once a week so
downloads keep working.

USING IT
- Paste SoundCloud, YouTube, Bandcamp or Mixcloud links (tracks, playlists, albums,
  channels or profiles) and click Add to queue. You can also drop links onto the window.
- Spotify, Apple Music, Tidal, Deezer and Amazon Music lock their audio (DRM). The app
  can't save from them and tells you so. Paste a link to the same song from another site.
- Completed tracks play in the built-in player. The Organize tab lists title, artist,
  BPM and key (Camelot), sortable by any column. Search with Ctrl+F.
- Downloads are saved as MP3 (320 kbps). Settings can change the format.
- Stems: in Organize, click Split (or right-click a track > Split into stems) to get
  vocals, drums, bass and the rest as MP3 files (or WAV, see Settings) in a "Stems"
  folder next to the track. The first time, the app asks to download its stems engine
  (Demucs, in %LOCALAPPDATA%\cloudsound_999\stems). With an NVIDIA graphics card it gets
  the GPU version (about 2.5 GB, fast). Otherwise it is a few hundred MB, runs on the
  CPU and takes a few minutes per track. Settings > Stems can remove it again.
- Drag out: click a track's stems count (for example "✓ 4") and drag the whole song or
  one stem into your DAW, a folder or the desktop. "All stems" arrives as one zip; for
  separate stem files, click Show in Explorer and drag them from the folder.

UPDATES
The app tells you when a new version is out (a banner with Download). To update,
quit the app, extract the new zip over the old folder, and start it again. Your
settings, tracks and stems engine stay.
- Skins: User menu, or Ctrl+1 to Ctrl+7.
- Your music goes to Music\cloudsound_999. Change it with Folder... or in Settings.
- BPM/key: values already written by DJ software (Mixed In Key, rekordbox, Serato...)
  are used first. Otherwise the app's built-in analyser estimates them. The Mac version
  uses Essentia, which has no Windows build.

FILES
App data and log: %LOCALAPPDATA%\cloudsound_999
To uninstall, delete the app folder and that data folder.

Only download audio you have the rights to. cloudsound_999 is not affiliated with SoundCloud, YouTube, Bandcamp or Mixcloud.
Source and license (MIT): https://github.com/KIIIIYAANI/cloudsound_999
