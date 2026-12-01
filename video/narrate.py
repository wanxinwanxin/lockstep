"""Narration clips for the demo video, spoken offline by Piper (stdlib only, plus a Python that has piper-tts).

  python3 video/narrate.py <python-with-piper> <voice.onnx> [length_scale]

Reads video/narration/lines.json (written by a first `node video/record.mjs` pass), writes one NN.wav per line and
durations.json, which the second recording pass uses to give each scene time for what is said. Voice used for the
committed video: Piper's en_US-ljspeech-high (the LJ Speech dataset is public domain).
"""
import json
import subprocess
import sys
import wave
from pathlib import Path

NARR = Path(__file__).resolve().parent / "narration"


def main() -> None:
    py, voice = sys.argv[1], sys.argv[2]
    scale = sys.argv[3] if len(sys.argv) > 3 else "0.92"
    lines = json.loads((NARR / "lines.json").read_text())
    durations = {}
    for item in lines:
        n, text = item["n"], item["text"].strip()
        if not text:
            continue
        out = NARR / f"{n:02d}.wav"
        subprocess.run([py, "-m", "piper", "-m", voice, "-f", str(out), "--length-scale", scale, "--sentence-silence", "0.25"],
                       input=text, text=True, check=True, capture_output=True)
        with wave.open(str(out)) as w:
            durations[n] = round(w.getnframes() / w.getframerate(), 2)
        print(f"{n:02d} {durations[n]:5.1f} s  {text[:90]}")
    (NARR / "durations.json").write_text(json.dumps(durations) + "\n")
    print(f"total speech {sum(durations.values()):.1f} s")


if __name__ == "__main__":
    main()
