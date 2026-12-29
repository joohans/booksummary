# NLM 원본(720p) 결함 구간을 검수된 이미지로 덮은 뒤 렌더에 넣는다 — 완성본 재인코딩보다 훨씬 빠르다
import subprocess,os
H=os.path.expanduser('~');V=f'{H}/booksummary_render/assets/video/Who_Moved_My_Cheese_notebooklm_ko'
G=[(163.625,189.917,'13_2 08_2 20_2 22_2'.split()),(452.5,487.708,'32_1 25_2 42_2 28_1 40_1 37_2'.split())]
seg=[(k,a+(b-a)*i/len(l),a+(b-a)*(i+1)/len(l)) for a,b,l in G for i,k in enumerate(l)]
c=['ffmpeg','-nostdin','-v','error','-y','-i',V+'.mp4'];f='';p='0:v'
for i,(k,s,e) in enumerate(seg,1):
    c+=['-loop','1','-framerate','24','-i',f'{H}/chz_ov/{k}.jpg']
    f+=f"[{i}:v]scale=1280:720[s{i}];[{p}][s{i}]overlay=0:0:shortest=1:enable='gte(t,{s:.3f}-0.02)*lt(t,{e:.3f}-0.02)'[v{i}];";p=f'v{i}'
f+=f'[{p}]format=yuv420p[vo]'
subprocess.check_call(c+['-filter_complex',f,'-map','[vo]','-map','0:a','-c:v','libx264','-crf','14','-preset','fast','-c:a','copy',V+'_v2.mp4'])
d=lambda x:subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',x]).decode().strip()
print(d(V+'.mp4'),d(V+'_v2.mp4'))
