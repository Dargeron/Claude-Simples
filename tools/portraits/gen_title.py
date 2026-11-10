#!/usr/bin/env python3
# usage: gen_title.py try left|right [extra]
import sys, subprocess, time, os
S=os.path.dirname(os.path.abspath(__file__))
t, side = sys.argv[1:3]; extra=(" "+sys.argv[3]) if len(sys.argv)>3 else ""
other={'left':'right','right':'left'}[side]
p=("A wide linocut print, hand-carved, in THREE flat colours only: deep navy-blue ink on cream paper, with small touches of flat amber-orange. "
   f"Scene: a small crooked timber-framed medieval house with a snow-laden roof on a snowy lane at night, seen from outside, standing at the far {side.upper()} of the picture; "
   "its plank door has an open upper hatch spilling warm amber light; a cloaked, hooded figure holding a lantern stands at the door with their back to us, small beside the house. "
   f"Far off on the {other} and lower down, in a hollow, a small distant village of snow-roofed gables and a church spire, with a few tiny amber-lit windows. "
   "Tall dark pines at the two edges. Above everything a huge quiet night sky made of long carved horizontal lines, with a little falling snow. "
   "The whole centre and lower-centre of the picture is calm and nearly empty: a smooth open slope of bare snow below and plain carved sky above, no objects there (a title panel will be laid over the centre). "
   "Amber is used ONLY for the lantern, the light from the hatch and the far windows; nothing else is amber. "
   "Style: linocut print, bold gouged lines, strong solid navy areas, bare cream paper for snow, visible carving marks, no grey tones, no pale blue-grey mid tone, no washes, no gradients, "
   "no text, no lettering, no border, no frame, no signature, no paper margin: the picture runs right to all four edges. "
   "The attached reference print shows the game's carving style: match its carving and its navy, cream and amber, but leave out its grey-blue mid tone, its moon and its border." + extra)
out=f"{S}/raw/title_t{t}.png"; refs=[f"{S}/refs/snowhut.png"]
open(f"{S}/logs/title_t{t}.prompt.txt","w").write(p+"\nREFS: "+" ".join(refs)+"\n")
for fail in range(4):
    r=subprocess.run(['python3','/home/user/Claude-Simples/tools/gen.py',out,'16:9','2K',p]+refs,capture_output=True,text=True)
    open(f"{S}/logs/title_t{t}.log","a").write(r.stdout+r.stderr+f"\nrc={r.returncode}\n")
    if r.returncode==0 and os.path.exists(out): print('OK title',t); sys.exit(0)
    time.sleep(30)
print('FAILED title',t); sys.exit(1)
