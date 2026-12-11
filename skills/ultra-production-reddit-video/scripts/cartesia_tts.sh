#!/bin/bash
# Usage: cartesia_tts.sh <text-file> <out.wav>
# Kyle, sonic-3.6, WAV 44.1 kHz, speed 0.8, volume 1.0, emotion angry.
# The key is read from ~/.api_keys/cartesia inside this script and never printed.
set -e
TXT="$1"; OUT="$2"
K=$(tr -d '[:space:]' < ~/.api_keys/cartesia)
P=$(mktemp)
python3 - "$TXT" "$P" <<'PY'
import json, sys
text = open(sys.argv[1]).read().strip()
json.dump({
  "model_id": "sonic-3.6",
  "transcript": text,
  "voice": {"mode": "id", "id": "c961b81c-a935-4c17-bfb3-ba2239de8c2f"},
  "output_format": {"container": "wav", "encoding": "pcm_s16le", "sample_rate": 44100},
  "language": "en",
  "generation_config": {"speed": 0.8, "volume": 1.0, "emotion": "angry"}
}, open(sys.argv[2], "w"))
PY
curl -sS -f -X POST https://api.cartesia.ai/tts/bytes \
  -H "Cartesia-Version: 2025-04-16" -H "X-API-Key: $K" -H "Content-Type: application/json" \
  --data @"$P" -o "$OUT"
rm -f "$P"
soxi -D "$OUT"
