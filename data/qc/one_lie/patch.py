# NLM 원본(720p) 결함 구간을 검수된 이미지로 덮은 뒤 렌더에 넣는다 — 완성본 재인코딩보다 훨씬 빠르다
import subprocess,os
H=os.path.expanduser('~');V=f'{H}/booksummary_render/assets/video/One_of_Them_Is_a_Lie_notebooklm_ko'
G=[(217.083,253.042,'20_1 08_1 19_1 09_1 28_2'.split()),(253.042,292.958,'21_2 24_2 25_2 29_2 32_1'.split()),(292.958,317.333,['typo_fix'])]  # typo_fix = 「해 줍니다다.」 오자 지운 슬라이드(erase_typo.py)
seg=[(k,a+(b-a)*i/len(l),a+(b-a)*(i+1)/len(l)) for a,b,l in G for i,k in enumerate(l)]
c=['ffmpeg','-nostdin','-v','error','-y','-i',V+'.mp4'];f='';p='0:v'
for i,(k,s,e) in enumerate(seg,1):
    c+=['-loop','1','-framerate','24','-i',f'{H}/lie_ov/{k}.jpg']
    f+=f"[{i}:v]scale=1280:720[s{i}];[{p}][s{i}]overlay=0:0:shortest=1:enable='gte(t,{s:.3f}-0.02)*lt(t,{e:.3f}-0.02)'[v{i}];";p=f'v{i}'
f+=f'[{p}]format=yuv420p[vo]'
subprocess.check_call(c+['-filter_complex',f,'-map','[vo]','-map','0:a','-c:v','libx264','-crf','14','-preset','fast','-c:a','copy',V+'_v3.mp4'])
d=lambda x:subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',x]).decode().strip()
print(d(V+'.mp4'),d(V+'_v3.mp4'))
