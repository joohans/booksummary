#!/usr/bin/env python3
"""예약(비공개) 영상 교체 업로드 — 기존 영상의 제목·설명·태그·현지화·예약시각을 그대로 복사해
새 파일을 올리고 썸네일·재생목록까지 맞춘다. 기존 영상 삭제는 하지 않는다(승인 후 별도).

사용: .venv/bin/python scripts/reupload_replace.py [--playlist PL...] -- <old_video_id> <mp4> <thumbnail.jpg>
  ⚠️ 영상 ID가 '-'로 시작할 수 있으므로 위치 인자 앞에 '--' 를 붙인다(2026-12-18 「댈러웨이 부인」 실측).
  썸네일 403 forbidden 은 업로드 직후 일시 오류일 수 있다 — 재시도하면 된다.
"""
import argparse, importlib.util, json, sys
from pathlib import Path
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('m', ROOT / 'src/28_fix_video_language_tags.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

SNIP_KEYS = ('title', 'description', 'tags', 'categoryId', 'defaultLanguage', 'defaultAudioLanguage')
STATUS_KEYS = ('privacyStatus', 'publishAt', 'license', 'embeddable', 'publicStatsViewable', 'selfDeclaredMadeForKids')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('old_vid'); ap.add_argument('mp4'); ap.add_argument('thumb')
    ap.add_argument('--playlist', action='append', default=[])
    a = ap.parse_args()
    yt = m.get_youtube_client()
    old = yt.videos().list(part='snippet,status,localizations', id=a.old_vid).execute()['items'][0]
    if old['status']['privacyStatus'] != 'private' or not old['status'].get('publishAt'):
        sys.exit(f"중단: 기존 영상이 예약 비공개가 아님 {old['status']}")
    body = {
        'snippet': {k: old['snippet'][k] for k in SNIP_KEYS if k in old['snippet']},
        'status': {k: old['status'][k] for k in STATUS_KEYS if k in old['status']},
    }
    if old.get('localizations'):
        body['localizations'] = old['localizations']
    parts = ','.join(body.keys())
    req = yt.videos().insert(part=parts, body=body,
                             media_body=MediaFileUpload(a.mp4, chunksize=50 * 1024 * 1024, resumable=True))
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    new = resp['id']
    print('NEW', new)
    yt.thumbnails().set(videoId=new, media_body=MediaFileUpload(a.thumb)).execute()
    for pl in a.playlist:
        yt.playlistItems().insert(part='snippet', body={'snippet': {
            'playlistId': pl, 'resourceId': {'kind': 'youtube#video', 'videoId': new}}}).execute()
    v = yt.videos().list(part='snippet,status,localizations', id=new).execute()['items'][0]
    ok = (v['snippet']['title'] == old['snippet']['title']
          and v['status'].get('publishAt') == old['status']['publishAt']
          and v['status']['privacyStatus'] == 'private')
    print(json.dumps({'old': a.old_vid, 'new': new, 'publishAt': v['status'].get('publishAt'),
                      'title_ok': v['snippet']['title'] == old['snippet']['title'],
                      'tags': len(v['snippet'].get('tags', [])), 'ok': ok}, ensure_ascii=False))


if __name__ == '__main__':
    main()
