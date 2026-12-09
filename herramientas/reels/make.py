import json,subprocess,sys,os
W='/home/claude/r/w'; U='/mnt/user-data/uploads'; D=U+'/Downloads'
cfg=json.load(open(W+'/cfg.json'))
def run(a): subprocess.run(a,check=True)
for rid in sys.argv[1:]:
  c=cfg[rid]; tmp=f'{W}/t_{rid}'; os.makedirs(tmp,exist_ok=True)
  parts=[]
  for i,(src,st,du) in enumerate(c['shots']):
    p=src if src.startswith('/') else f'{D}/{src}'
    o=f'{tmp}/c{i}.mp4'
    run(['ffmpeg','-v','error','-y']+(['-loop','1','-framerate','30','-t',str(du),'-i',p] if p.endswith('.png') else ['-ss',str(st),'-t',str(du),'-i',p])+['-an','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast',o+'.tmp.mp4']); os.rename(o+'.tmp.mp4',o); parts.append(o)
  open(f'{tmp}/l.txt','w').write(''.join(f"file '{x}'\n" for x in parts))
  run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{tmp}/l.txt','-c','copy',f'{tmp}/base.mp4'])
  total=sum(s[2] for s in c['shots'])
  ins=['-i',f'{tmp}/base.mp4']
  for k in range(4): ins+=['-i',f'{W}/{rid}_s{k+1}.png']
  ins+=['-loop','1','-framerate','30','-t',str(total),'-i',f'{W}/end.png','-i',f'{D}/sv-voz-{rid}.wav']
  f=''; prev='0'
  for k,(a,b) in enumerate(c['subs']):
    f+=f"[{prev}][{k+1}]overlay=enable='between(t,{a},{b})'[v{k}];"; prev=f'v{k}'
  e=c['end']
  f+=f"[5]format=rgba,fade=in:st={e}:d=0.4:alpha=1[e];[{prev}][e]overlay=shortest=1,format=yuv420p[v];[6]adelay=150|150,apad,loudnorm=I=-14:TP=-1.5,afade=out:st={total-0.5}:d=0.5[au]"
  out=f'{W}/out/{rid}.mp4'
  run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',f,'-map','[v]','-map','[au]','-t',str(total),'-c:v','libx264','-crf','19','-preset','veryfast','-c:a','aac','-b:a','160k','-movflags','+faststart',out+'.tmp.mp4']); os.rename(out+'.tmp.mp4',out)
  run(['ffmpeg','-v','error','-y','-i',out,'-vf',f'fps=10/{total},scale=160:-1,tile=10x1','-frames:v','1',f'{W}/out/{rid}_sheet.jpg'])
  run(['ffmpeg','-v','error','-y','-ss','1','-i',out,'-frames:v','1','-q:v','3',f'{W}/out/{rid}-portada.jpg'])
  print(rid,total)
