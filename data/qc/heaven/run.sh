cd ~/booksummary_render
python3 ~/heaven_patch.py > heaven_patch.log 2>&1 || { echo PATCH_FAIL >> heaven_patch.log; exit 1; }
~/render_venv/bin/python src/10_create_video_with_summary.py --book-title "영원한 천국" --author "정유정" --language ko --summary-duration 5.0 --summary-audio-volume 1.2 --skip-summary --image-dir "$HOME/booksummary_render/assets/images/Eternal_Heaven" --notebooklm-video "$HOME/booksummary_render/assets/video/Eternal_Heaven_notebooklm_ko_v2.mp4" --output "$HOME/booksummary_render/output/Eternal_Heaven_kr.mp4" > heaven.log 2>&1
echo "rc=$?" >> heaven_patch.log
