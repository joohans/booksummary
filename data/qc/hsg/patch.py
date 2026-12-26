# NLM 구간 덮어쓰기: 음성 그대로, 화면만 검수된 이미지로
import subprocess,json,os
H=os.path.expanduser('~');S='Chronicle_of_a_Blood_Merchant'
src=f'{H}/booksummary_render/output/{S}_kr.mp4';out=f'{H}/booksummary_render/output/{S}_kr_v2.mp4';nlm=f'{H}/booksummary_render/assets/video/{S}_notebooklm_ko.mp4'
dur=lambda p:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
off=dur(src)-dur(nlm);print('NLM 시작',off)
G=[(122.083,147.542,[('A24_1',1),('A26_2',1),('B18_2',1)]),
(147.542,182.417,[('A08_2',4.5),('A09_1',4.5),('B04_1',8),('A13_2',9.5),('A14_1',8.4)]),
(232.792,264.042,[('B02_2',1),('B06_1',1),('B07_1',1),('A22_1',1)]),
(417.042,442.292,[('B13_1',1),('A43_1',1),('B15_2',1)]),
(442.292,473.375,[('B16_1',1),('A13_1',1),('B14_2',1)]),
(473.375,505.5,[('A37_2',1),('B12_2',1),('A36_1',1),('A36_2',1)])]
seg=[]
for a,b,l in G:
    t=a;w=sum(x[1] for x in l)
    for k,q in l: e=t+(b-a)*q/w;seg.append((k,t+off,e+off));t=e
cmd=['ffmpeg','-nostdin','-v','error','-y','-i',src]
for k,_,_ in seg: cmd+=['-loop','1','-framerate','30','-i',f'{H}/hsg_ov/{k}.jpg']
f='';p='0:v'
for i,(k,s,e) in enumerate(seg,1):
    f+=f"[{p}][{i}:v]overlay=0:0:shortest=1:enable='gte(t,{s:.3f})*lt(t,{e:.3f})'[v{i}];";p=f'v{i}'
f+=f'[{p}]format=yuv420p[vo]'
cmd+=['-filter_complex',f,'-map','[vo]','-map','0:a','-c:v','libx264','-crf','19','-preset','medium','-c:a','copy','-movflags','+faststart',out]
subprocess.check_call(cmd);print('길이',dur(src),dur(out));json.dump(seg,open(f'{H}/hsg_ov/seg.json','w'))
