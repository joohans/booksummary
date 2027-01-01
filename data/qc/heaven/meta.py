import json,re,urllib.parse,sys
N='Eternal_Heaven';ch=sys.argv[1]
m=json.load(open('output/The_Restaurant_of_Love_Regained_kr.metadata.json'));d=m['description'];tail=d[d.index('━━━'):]
q=urllib.parse.quote('영원한 천국 정유정');tail=re.sub(r'SearchWord=[^&]+',lambda _:'SearchWord='+q,tail)
head=f'''0:00 요약 (Summary)
{ch} NotebookLM 상세 분석

아무도 죽지 않고 무엇이든 될 수 있는 세상에서, 한 남자가 고통스러웠던 자신의 삶으로 돌아가겠다고 한다. 왜일까?
정유정의 장편소설 「영원한 천국」을 기이한 의뢰부터 결말까지 따라갑니다. (결말 포함)

■ 이 책을 읽는 열쇠
· **정유정**이 2024년 발표한 장편 — 「완전한 행복」에 이은 욕망 3부작의 두 번째 작품
· 죽음이 없는 가상세계 **롤라**, 그리고 한 사람의 기억으로 만드는 극장 **드림시어터**
· 설계자 **해상**과, 서른다섯 살 이후를 백지로 비워 달라는 의뢰인 **경주**
· 유빙이 밀려오는 서해 끝의 노숙자 재활시설 **삼애원**과 롤라행 티켓의 소문
· 몰래 무언가를 찾던 동료 **제이** — 해상이 사랑한 사람
· 견디고 맞서고 이겨내려는 욕망, **야성**

**천국보다 자기 삶을 택한 사람의 이야기입니다.**

'''
t='[핵심 요약] 영원한 천국: 정유정 (Eternal Heaven · 줄거리 · 결말 · AI 심층 분석)'
m.update(title=t,video_path=f'output/{N}_kr.mp4',description=head+tail,publish_at='2027-02-16T09:00:00Z')
m['tags']=["영원한 천국","영원한 천국 줄거리","영원한 천국 요약","영원한 천국 결말","영원한 천국 해석","영원한 천국 책","영원한 천국 정유정","영원한 천국 독후감","정유정","정유정 소설","정유정 책 추천","욕망 3부작","완전한 행복","종의 기원","7년의 밤","한국 소설","한국 소설 추천","SF 소설","스릴러 소설","가상세계","Jeong You-jeong","Eternal Heaven","책요약","책리뷰","북튜브"]
m['localizations']={'ko':{'title':t,'description':m['description']}}
json.dump(m,open(f'output/{N}_kr.metadata.json','w'),ensure_ascii=False,indent=2)
print(json.dumps({k:v for k,v in m.items() if k not in('localizations','description')},ensure_ascii=False));print(m['description'])
print(len(t),len(m['description']),len(m['tags']),[w for w in ('달팽이','오가와','Restaurant','食堂') if w in json.dumps(m,ensure_ascii=False)])
