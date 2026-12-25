#!/usr/bin/env bash
# YouTube Studio 로그인 창 — 일반 Chrome 을 :99 에 띄우고 VNC(Tailscale 주소만)로 연다.
# Playwright 로 띄운 창은 Google 이 「This browser or app may not be secure」로 로그인을 막는다(2026-12-24 실측).
# 패스키(폰) 로그인은 폰이 이 머신 가까이(블루투스) 있어야 한다. 끝나면 x11vnc 를 끌 것.
export DISPLAY=:99
IP=$(tailscale ip -4 | head -1)
[ -n "$IP" ] || { echo "Tailscale 주소 없음"; exit 1; }
if ! pgrep -x Xvfb >/dev/null; then
  setsid nohup Xvfb :99 -screen 0 1400x960x24 >/dev/null 2>&1 &
  sleep 2
fi
if ! pgrep -x x11vnc >/dev/null; then
  setsid nohup x11vnc -display :99 -listen "$IP" -no6 -noipv6 -rfbportv6 -1 -rfbport 5900 \
    -rfbauth ~/.vnc/passwd -skip_lockkeys -forever -shared >/tmp/x11vnc.log 2>&1 &
fi
setsid nohup google-chrome --user-data-dir="$HOME/.youtube_studio_chrome" --no-first-run --no-default-browser-check \
  --password-store=basic --window-position=0,0 --window-size=1400,960 \
  "https://studio.youtube.com/channel/UCxOcO_x_yW6sfg_FPUQVqYA" >/tmp/studio_chrome.log 2>&1 &
echo "vnc://$IP:5900"
