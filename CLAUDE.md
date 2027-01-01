# BookSummary 프로젝트 가이드

책 요약·리뷰 영상을 만들어 YouTube 에 올리는 파이프라인. 스타일은 두 가지다.
- **summary+video** (현재 주력): 짧은 요약 음성 + NotebookLM 해설 영상
- **일당백**: Part 1·2 영상과 인포그래픽을 이어 붙인 에피소드

가끔 쓰는 절차의 상세 명령어는 `docs/workflow_reference.md` 에 있다. 필요할 때 해당 절만 읽는다.

## 세션 시작 시

1. `history.md` **맨 위 체크리스트만** 읽는다 (`---` 이전까지). 전체를 읽지 않는다
2. 체크리스트를 확인하기 전에는 코드를 고치지 않는다
3. 이미 끝난 항목을 요청받으면 "이미 완료됨"을 먼저 알리고 현재 상태를 설명한다

## 승인이 필요한 것

- **YouTube 업로드**: "영상 만들어줘"만으로는 올리지 않는다. 명시적 업로드 요청이 있어야 하고, 올리기 전에 목록과 공개 설정을 확인받는다
- **커밋·푸시**: 실행 전에 확인받는다
- **영상·파일 삭제**: 목록을 먼저 보여주고 확인받는다
- **일당백 제목 포맷 변경**: 명시적 요청이 없으면 바꾸지 않는다
  - 한글 `[일당백] {한글제목}: {한글작가명} ({부제목})` / 영문 `[1DANG100] {영문제목}: {영문작가명} ({부제목})`
  - 언어를 섞지 않는다. 100자를 넘을 때만 자동 축약 (`src/20_create_episode_metadata.py`)

## summary+video 제작 순서

기본값: **한글판만**, OpenAI TTS `nova`, 요약 약 1분 30초(80~95초), 매일 18:00 KST 예약의 다음 빈 슬롯.
다르게 만들라는 말이 없으면 이 값으로 진행하고, 책 제목이 없으면 묻는다.

1. **재측정·중복 확인** — 수요·경쟁 게이트를 다시 재고, 채널 제목과 대조한다 (`shift_schedule.channel_video_ids()`)
2. **번역 매핑** — `src/utils/translations.py` 에 책·저자를 추가하고 GPU150 에 `src/` 를 rsync 한다
3. **NLM 소스** — `data/notebooklm_urls/{제목}_part1_ko.md`. 결말까지 담긴 작품 문서·서평 위주(장편 원문 전체는 넣지 않는다). `# FOCUS: …` 줄에 집중 주제를 적는다. 메모리 `project_gotchas_nlm` 을 먼저 읽는다
4. **요약 원고** — `assets/summaries/{영문제목}_summary_ko.md`. 메모리 `project_gotchas_tts` 를 먼저 읽는다
   - 책 제목·저자·설명 줄은 HTML 주석(`<!-- -->`)으로 감싼다 (음성에서 제외된다)
   - 구조는 `[HOOK]` / `[BODY]` / `[BRIDGE]`
5. **TTS** — `scripts/tts_check.sh <slug> <원고>` 로 3테이크를 만들고 받아쓰기로 고른다
6. **이미지** — Flux 장면 스크립트(`scripts/gen_flux_*.py`)로 만들고 `mood_*.jpg` 로 저장한다. 메모리 `project_gotchas_flux` 를 먼저 읽는다
   - 검수: 글자·워터마크 → 인체(`scripts/anatomy_sheet.py`) → 밝기
7. **NLM 구간 검수** — 오자, 틀린 인물 그림, 책과 다른 내용을 찾는다. 결함은 **720p 원본을 먼저 덮고** 렌더한다 (예: `data/qc/one_lie/patch.py`)
8. **렌더** — GPU 서버(192.168.0.150)의 `~/booksummary_render/`. **로컬 렌더 금지.** 기존 렌더 프로세스를 먼저 확인한다
9. **무결성 확인** — 디코드 오류 0, md5 대조, 주요 지점 화면 확인
10. **썸네일** — `src/utils/thumbnail_generator.py`. 훅·제목·저자가 합성됐는지 눈으로 본다. 메모리 `project_gotchas_thumbnail` 을 먼저 읽는다
11. **메타데이터** — `output/{영문제목}_kr.metadata.json` 에 맞춤 훅, 책·저자 태그, `publish_at`
12. **업로드** (승인 후) — `.venv/bin/python scripts/upload_scheduled.py <메타데이터>` → 재생목록 추가 → 태그·썸네일 반영 확인

## 다른 요청

| 요청 | 할 일 |
|---|---|
| "일당백 스타일" | `src/create_full_episode.py --title "책 제목" --language ko`. TTS·요약은 필요 없다 |
| YouTube URL + "스크립트 만들어줘" | `scripts/fetch_separate_scripts.py --urls "URL1" "URL2" --title "책 제목"` |
| 제휴 링크 일괄 수정 | `src/24_batch_update_affiliate_links.py` (기본 미리보기, `--apply` 로 적용) |
| 댓글 일괄 추가 | `src/25_batch_add_pinned_comments.py` (기본 미리보기, `--apply` 로 적용). 평소에는 16:10 cron 이 처리한다 |

## 커밋 전

1. **문서** — 바뀐 내용이 있는 것만 고친다
   - `history.md`: 날짜 섹션을 하나 추가하고, 맨 위 체크리스트는 **덧붙이지 말고 고쳐 쓴다**. 날짜는 `date +"%Y-%m-%d"` 로 확인한다
   - `TODO.md`: 완료 체크·새 항목. `README.md`: 기능·사용법·구조가 바뀌었을 때
   - 업로드했다면 `data/candidates.md` 와 `data/ildangbaek_books.csv`. CSV 갱신 스크립트(`src/13_update_csv_from_youtube.py`)는 잘못 짝짓는 일이 있으니 diff 를 확인한다
2. **테스트** — `.venv/bin/python -m pytest`. 실패하면 커밋하지 않는다
3. 새로 알게 된 함정은 `MEMORY.md` 가 아니라 해당 `project_gotchas_*` 메모리에 한 줄로 적는다

`history.md` 가 1,000줄을 넘으면 오래된 섹션을 `docs/history_archive_2026.md` 같은 보관본으로 옮긴다.

## 환경

- Python: `.venv/bin/python` (3.12). `python` 명령은 없다. NotebookLM 자동화만 시스템 `python3` (playwright 가 거기에만 있다)
- 인증 파일은 `secrets/` 에 둔다. **절대 커밋 금지.** OAuth 재발급은 `scripts/reauth_youtube.py`
- 주요 폴더: `input/`(준비 파일·NLM 원본) · `assets/`(음성·이미지·요약·영상) · `output/`(최종 영상·썸네일·메타데이터) · `data/`(후보표·NLM 소스·검수 스크립트) · `scripts/` · `src/`
