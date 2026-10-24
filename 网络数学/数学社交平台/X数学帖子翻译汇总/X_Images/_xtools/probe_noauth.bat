@echo off
cd /d c:\MathTrans\downloads\_xtools
python -m gallery_dl --simulate -o sleep-request=0.3 https://x.com/matheorems/media > _probe_noauth.txt 2>&1
echo ----EXIT=%ERRORLEVEL%---- >> _probe_noauth.txt
