# Usage (run from ~/Desktop/reddit_sample/shorts/mascot with a venv that has numpy):
#   venv/bin/python render_mascot.py <voice.wav> <timeline_frames> <voice_start_frame> <out.mov>
# Builds a 30fps ProRes 4444 (alpha) overlay of O Algo whose mouth opens on loud voice frames.
import sys, os, wave, subprocess, numpy as np
wav, total, off, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
OPEN, CLOSED = os.path.abspath("algo_open.png"), os.path.abspath("algo_closed_flag.png")
FPS, THRESH_DB, MIN_RUN = 30, 9, 2

w = wave.open(wav); sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
x = np.frombuffer(w.readframes(w.getnframes()), dtype={2: np.int16, 4: np.int32}[sw]).astype(float)
x = x.reshape(-1, ch).mean(1) / (32768 if sw == 2 else 2**31)
spf = sr / FPS; n = int(len(x) / spf)
db = np.array([20 * np.log10(np.sqrt(np.mean(x[int(i*spf):int((i+1)*spf)]**2) + 1e-12)) for i in range(n)])
ref = np.percentile(db[db > -60], 90)

state = np.zeros(total, bool)
for i, d in enumerate(db):
    if i + off < total: state[i + off] = d > ref - THRESH_DB

runs, i = [], 0
while i < total:
    j = i
    while j < total and state[j] == state[i]: j += 1
    runs.append([state[i], j - i]); i = j
merged = []
for s, l in runs:
    if merged and (l < MIN_RUN or merged[-1][0] == s): merged[-1][1] += l
    else: merged.append([s, l])

lst = out + ".txt"
with open(lst, "w") as f:
    for s, l in merged:
        f.write("file '%s'\nduration %.6f\n" % (OPEN if s else CLOSED, l / FPS))
    f.write("file '%s'\n" % CLOSED)
print("runs", len(merged), "open fraction %.2f" % (sum(l for s, l in merged if s) / total))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-r", str(FPS),
                "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", out], check=True)
