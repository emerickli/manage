#!/bin/bash
# Usage: qc_scan.sh <video>...  Prints duration, then any freeze/black/silence detections and integrated loudness.
# Clean result = only the duration and an "I: ... LUFS" line (aim about -20 LUFS).
for F in "$@"; do
  echo "== $F $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")s"
  ffmpeg -nostats -i "$F" -vf "scale=160:90,freezedetect=n=0.002:d=0.25,blackdetect=d=0.2" \
    -af "silencedetect=n=-45dB:d=1,ebur128" -f null - 2>&1 | grep -E "freeze_start|black_start|silence_start|^ +I:"
done
