"""cloudsound_999 stems worker: splits one track into stems with Demucs (htdemucs, Meta, MIT).

Runs inside the app's separate stems environment (Python 3.11 + PyTorch + Demucs), started by
server.py. Audio is decoded and written with ffmpeg, so only torch and demucs are needed here.

Usage:
  stems_worker.py split <audio file> <out folder> <name prefix> <ffmpeg> [model]
  stems_worker.py warmup [model]        download the model weights (first-time setup)
Prints "PROGRESS <0..1>" lines while working and "DONE <stem file>|<stem file>…" at the end.
"""
import os
import subprocess
import sys

os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")  # Apple GPU: unsupported ops fall back to CPU

import numpy as np  # noqa: E402
import torch  # noqa: E402
from demucs.pretrained import get_model  # noqa: E402
import demucs.apply  # noqa: E402

NO_WINDOW = {"creationflags": 0x08000000} if os.name == "nt" else {}


def say(*parts):
    print(*parts, flush=True)


class _Progress:
    """Stands in for tqdm inside demucs.apply so progress reaches the app as plain lines."""

    def __init__(self, iterable, **_):
        self.items = list(iterable)

    def __iter__(self):
        n = len(self.items) or 1
        for i, item in enumerate(self.items):
            yield item
            say(f"PROGRESS {(i + 1) / n:.3f}")


class _TqdmShim:
    tqdm = _Progress


def device():
    if torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def load(model_name):
    model = get_model(model_name)
    model.eval()
    return model


def decode(path, ffmpeg, sr, channels):
    raw = subprocess.run([ffmpeg, "-v", "error", "-nostdin", "-i", path, "-ac", str(channels), "-ar", str(sr),
                          "-f", "f32le", "-"], capture_output=True, check=True, **NO_WINDOW).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, channels).T.copy()


def write_wav(path, audio, sr, ffmpeg):
    """audio: (channels, samples) float32 → 16-bit WAV via ffmpeg (with dither)."""
    ch = audio.shape[0]
    data = np.ascontiguousarray(audio.T, dtype=np.float32).tobytes()
    tmp = path + ".part"
    subprocess.run([ffmpeg, "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", str(ch), "-i", "-",
                    "-c:a", "pcm_s16le", "-af", "aresample=osf=s16:dither_method=triangular", "-f", "wav", tmp],
                   input=data, check=True, **NO_WINDOW)
    os.replace(tmp, path)


def write_mp3(path, audio, sr, ffmpeg):
    """audio: (channels, samples) float32 → 320 kbps MP3 via ffmpeg (LAME)."""
    ch = audio.shape[0]
    data = np.ascontiguousarray(audio.T, dtype=np.float32).tobytes()
    tmp = path + ".part"
    subprocess.run([ffmpeg, "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", str(ch), "-i", "-",
                    "-c:a", "libmp3lame", "-b:a", "320k", "-f", "mp3", tmp],
                   input=data, check=True, **NO_WINDOW)
    os.replace(tmp, path)


def split(src, out_dir, prefix, ffmpeg, model_name="htdemucs", fmt="mp3"):
    model = load(model_name)
    dev = device()
    say(f"DEVICE {dev}")
    wav = torch.from_numpy(decode(src, ffmpeg, model.samplerate, model.audio_channels))
    ref = wav.mean(0)
    mean, std = ref.mean(), ref.std() + 1e-8
    demucs.apply.tqdm = _TqdmShim  # progress lines instead of a terminal progress bar
    with torch.no_grad():
        try:
            sources = demucs.apply.apply_model(model, ((wav - mean) / std)[None], device=dev, split=True,
                                               overlap=0.25, shifts=1, progress=True)[0]
        except RuntimeError:
            if dev == "cpu":
                raise
            say("DEVICE cpu (GPU run failed, retrying on CPU)")
            sources = demucs.apply.apply_model(model, ((wav - mean) / std)[None], device="cpu", split=True,
                                               overlap=0.25, shifts=1, progress=True)[0]
    sources = (sources * std + mean).cpu().numpy()
    os.makedirs(out_dir, exist_ok=True)
    written = []
    for name, audio in zip(model.sources, sources):
        ext = "mp3" if fmt == "mp3" else "wav"
        path = os.path.join(out_dir, f"{prefix} ({name.capitalize()}).{ext}")
        (write_mp3 if ext == "mp3" else write_wav)(path, audio, model.samplerate, ffmpeg)
        written.append(path)
    say("DONE " + "|".join(written))


def main(argv):
    if argv and argv[0] == "warmup":
        load(argv[1] if len(argv) > 1 else "htdemucs")
        say(f"READY {device()}")
        return
    if argv and argv[0] == "split" and len(argv) >= 5:
        split(argv[1], argv[2], argv[3], argv[4], argv[5] if len(argv) > 5 else "htdemucs",
              argv[6] if len(argv) > 6 else "mp3")
        return
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
