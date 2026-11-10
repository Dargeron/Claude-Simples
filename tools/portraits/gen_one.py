#!/usr/bin/env python3
# usage: gen_one.py name try first|set [extra text]
import sys, subprocess, time, os
S=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,S)   # raw/, final/, logs/ and refs/ are made beside this script
import people
name, t, mode = sys.argv[1:4]
import extras
extra = (" "+extras.EXTRA[(name,int(t))]) if (name,int(t)) in extras.EXTRA else ""
out=f"{S}/raw/{name}_t{t}.png"
p=people.prompt(name, first=(mode=='first'), extra=extra)
refs=[f"{S}/refs/snowhut.png"] if mode=='first' else [f"{S}/refs/anchor.png", f"{S}/refs/snowhut.png"]
open(f"{S}/logs/{name}_t{t}.prompt.txt","w").write(p+"\nREFS: "+" ".join(refs)+"\n")
for fail in range(4):
    r=subprocess.run(['python3','/home/user/Claude-Simples/tools/gen.py',out,'3:4','1K',p]+refs,capture_output=True,text=True)
    open(f"{S}/logs/{name}_t{t}.log","a").write(r.stdout+r.stderr+f"\nrc={r.returncode}\n")
    if r.returncode==0 and os.path.exists(out): print('OK',name,t); sys.exit(0)
    time.sleep(30)
print('FAILED',name,t); sys.exit(1)
