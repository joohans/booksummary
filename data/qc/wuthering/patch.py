# NLM 원본(720p) 결함 구간을 검수된 이미지로 덮은 뒤 렌더에 넣는다 — 완성본 재인코딩보다 훨씬 빠르다
import subprocess,os
H=os.path.expanduser('~');V=f'{H}/booksummary_render/assets/video/Wuthering_Heights_notebooklm_ko'
G=[(169.333,200.625,'18_1 17_1 21_1 20_2 03_1'.split()),(349.0,370.292,'34_1 33_1 37_1'.split()),(370.292,400.208,'01_1 35_1 34_2 32_2 05_2'.split()),(417.667,439.333,'39_1 29_2 40_1 41_2'.split())]
seg=[(k,a+(b-a)*i/len(l),a+(b-a)*(i+1)/len(l)) for a,b,l in G for i,k in enumerate(l)]
c=['ffmpeg','-nostdin','-v','error','-y','-i',V+'.mp4'];f='';p='0:v'
for i,(k,s,e) in enumerate(seg,1):
    c+=['-loop','1','-framerate','24','-i',f'{H}/wh_ov/{k}.jpg']
    f+=f"[{i}:v]scale=1280:720[s{i}];[{p}][s{i}]overlay=0:0:shortest=1:enable='gte(t,{s:.3f}-0.02)*lt(t,{e:.3f}-0.02)'[v{i}];";p=f'v{i}'
f+=f'[{p}]format=yuv420p[vo]'
subprocess.check_call(c+['-filter_complex',f,'-map','[vo]','-map','0:a','-c:v','libx264','-crf','14','-preset','fast','-c:a','copy',V+'_v2.mp4'])
d=lambda x:subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',x]).decode().strip()
print(d(V+'.mp4'),d(V+'_v2.mp4'))
