"""S-518 (look only, stage 6): the Nova Bomb's ball is dark after a shot and lights up as it loads; the calm-motion ring is wide enough to see on the pale road.
Usage: python3 s518_patch.py STUDIO_COPY"""
import sys
p = sys.argv[1] + '/src/game/CanvasBattleEngine.ts'; t = open(p, encoding='utf-8').read()
def sub(a, b):
    global t; assert t.count(a) == 1, (t.count(a), a[:90]); t = t.replace(a, b)
sub("""        if (loadEase > 0.02) {
          const coreSprite = this.getNovaCoreGlowSprite();""", """        // S-518 look: the painted ball is bright by itself, so a dark shade lies over it after a shot and lifts as it loads.
        if (loadEase < 0.98) {
          ctx.save();
          ctx.globalAlpha = 0.66 * (1 - loadEase);
          ctx.fillStyle = '#0b1220';
          ctx.beginPath();
          ctx.arc(0, -drawH * 0.6, drawH * 0.27, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
        }
        if (loadEase > 0.02) {
          const coreSprite = this.getNovaCoreGlowSprite();""")
sub("const gSize = drawW * (0.24 + loadEase * 0.2);", "const gSize = drawW * (0.24 + loadEase * 0.62); // S-518: wide enough to see")
sub("lineWidth: calm ? (isNovaShell ? 1.8 : 2.1) :", "lineWidth: calm ? (isNovaShell ? 3 : 3.4) :")
sub("const edgeExtra = r.still ? 2.4 : r.novaTight ? 2.8 : 3.8;", "const edgeExtra = r.still ? 4.4 : r.novaTight ? 3.6 : 4.2; // S-518: the dark edge shows on the pale road")
open(p, 'w', encoding='utf-8').write(t); print('S-518 on', sys.argv[1])
