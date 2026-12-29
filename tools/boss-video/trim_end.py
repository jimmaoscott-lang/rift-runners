"""Ends a finished boss video early with a fade to black, sound included. Loudness and everything before the fade stay as they were.
Usage: python3 -I trim_end.py IN OUT END FADE [KBITS] [ZOOM ANCHOR_Y]
END: new length in seconds. FADE: length of the fade in seconds. KBITS default 1800.
ZOOM (optional): a slow push in that hides the left edge of the picture, as time:cut pairs, e.g. 15:0,16:0.08,17:0.22
(cut is the share of the width taken off the left). ANCHOR_Y 0 keeps the top, 1 keeps the bottom."""
import subprocess, sys, tempfile, os
from PIL import Image
src, out, end, fade = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
kb = int(sys.argv[5]) if len(sys.argv) > 5 else 1800
keys = [tuple(map(float, k.split(':'))) for k in sys.argv[6].split(',')] if len(sys.argv) > 6 else []
ay = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
W, H, FPS = 1280, 720, 24
n = round(end * FPS); st = end - fade
def cut(t):
    if not keys or t <= keys[0][0]: return 0.0
    if t >= keys[-1][0]: return keys[-1][1]
    # smooth curve through the points (monotone cubic)
    x = [k[0] for k in keys]; y = [k[1] for k in keys]; m = len(x)
    s = [(y[i + 1] - y[i]) / (x[i + 1] - x[i]) for i in range(m - 1)]
    d = [0.0] + [0 if s[i - 1] * s[i] <= 0 else 2 * s[i - 1] * s[i] / (s[i - 1] + s[i]) for i in range(1, m - 1)] + [s[-1]]
    i = max(j for j in range(m - 1) if x[j] <= t); h = x[i + 1] - x[i]; u = (t - x[i]) / h
    return (2*u**3 - 3*u*u + 1)*y[i] + (u**3 - 2*u*u + u)*h*d[i] + (3*u*u - 2*u**3)*y[i + 1] + (u**3 - u*u)*h*d[i + 1]
with tempfile.TemporaryDirectory() as tmp:
    mid = os.path.join(tmp, 'mid.mkv')
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-qp', '0', '-preset', 'ultrafast', '-pix_fmt', 'yuv444p', mid], stdin=subprocess.PIPE)
    for i in range(n):
        b = dec.stdout.read(W * H * 3); assert len(b) == W * H * 3, f'only {i} frames'
        c = cut(i / FPS)
        if c > 0:
            w, h = W * (1 - c), H * (1 - c); top = (H - h) * ay
            b = Image.frombytes('RGB', (W, H), b).resize((W, H), Image.LANCZOS, box=(W - w, top, W, top + h)).tobytes()
        enc.stdin.write(b)
    enc.stdin.close(); assert enc.wait() == 0; dec.stdout.close(); dec.wait()
    vf = f'fade=t=out:st={st:.3f}:d={fade}'
    c = ['-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-b:v', f'{kb}k', '-maxrate', f'{kb*2}k', '-bufsize', f'{kb*4}k', '-passlogfile', os.path.join(tmp, 'p')]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mid, '-vf', vf, *c, '-pass', '1', '-an', '-f', 'null', '-'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mid, '-i', src, '-map', '0:v', '-map', '1:a', '-vf', vf, '-af', f'atrim=0:{end},afade=t=out:st={st:.3f}:d={fade}', *c, '-pass', '2',
                    '-c:a', 'aac', '-b:a', '128k', '-ar', '44100', '-ac', '2', '-t', str(n / FPS), '-map_metadata', '-1', '-movflags', '+faststart', out], check=True)
print(os.path.basename(out), os.path.getsize(out), 'bytes', n, 'frames')
