"""Flash check for a boss victory video. Usage: python3 -I flash_check.py VIDEO [VIDEO ...]
1. Biggest change in average screen brightness between two frames (0 to 255, limit 51).
2. Small-area check: the screen is split into 128 x 72 spots. A flash is a swing of 10 percent of full relative
   luminance up and back down (darker side under 0.80), as in WCAG 2.3.1. Prints the largest share of the screen
   that has more than 3 flashes inside any one second (limit 25 percent), and the same for saturated red."""
import subprocess, sys
import numpy as np
W, H, FPS = 128, 72, 24
def frames(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={W}:{H}:flags=area', '-r', str(FPS), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)
def swings(sig, step, dark=None):
    """Marks the frame of each turn of at least `step` from the last extreme, per spot."""
    n = len(sig); ext = sig[0].copy(); d = np.zeros(sig[0].shape, int); out = np.zeros(sig.shape, bool)
    for t in range(1, n):
        s = sig[t]
        up = (s - ext >= step) & (d <= 0); dn = (ext - s >= step) & (d >= 0)
        if dark is not None:
            low = np.minimum(s, ext) < dark; up &= low; dn &= low
        out[t] = up | dn
        cont = ((d > 0) & (s > ext)) | ((d < 0) & (s < ext))
        ext = np.where(up | dn | cont, s, ext); d = np.where(up, 1, np.where(dn, -1, d))
    return out
for p in sys.argv[1:]:
    f = frames(p); y = f @ np.array([.299, .587, .114], np.float32); m = y.mean((1, 2)); j = np.abs(np.diff(m))
    c = f / 255; lin = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    lum = lin @ np.array([.2126, .7152, .0722], np.float32)
    red = np.where(lin[..., 0] / (lin.sum(-1) + 1e-6) >= .8, np.maximum(0, lin[..., 0] - lin[..., 1] - lin[..., 2]) * 320, 0)
    res = []
    for s in (swings(lum, .1, .8), swings(red, 20)):
        k = np.cumsum(np.concatenate([np.zeros((1, H, W), int), s]), 0); win = k[FPS:] - k[:-FPS]
        share = (win >= 7).mean((1, 2)); res.append((share.max() * 100, share.argmax() / FPS))
    print(f"{p.split('/')[-1]}: {len(f)} frames; biggest jump {j.max():.1f} of 255 at {(j.argmax() + 1) / FPS:.2f} s; "
          f"more than 3 flashes a second on {res[0][0]:.1f}% of the screen (near {res[0][1]:.1f} s); red {res[1][0]:.1f}%")
