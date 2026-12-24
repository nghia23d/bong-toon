#!/usr/bin/env bash
# Hàng vẽ trên máy Mac, chạy nền cả ngày mà không giành máy: chỉ vẽ khi không ai chạm máy 5 phút, có người chạm thì nghỉ ngay sau tấm đang vẽ.
# Bỏ việc vào .may-ve/viec/<thứ tự>-<tên>.jsonl (mỗi dòng một ảnh, "out" ghi đường dẫn tuyệt đối). Tên có ".anime-turbo." hay ".anime-aesthetic." thì vẽ bằng Anima (ve-anime.py), còn lại là FLUX klein (ve-may.py).
# Xong thì việc chuyển sang .may-ve/viec-xong/. Tạo .may-ve/DUNG để dừng hẳn, .may-ve/CU-VE để vẽ cả lúc có người dùng máy.
# Chạy từ gốc repo: nohup caffeinate -is bash tools/ve-anh/hang-ve.sh >> .may-ve/ve.log 2>&1 &
cd "$(dirname "$0")/../.."; M=.may-ve; mkdir -p $M/viec $M/viec-xong; export HF_HOME=$PWD/$M/hf HF_HUB_OFFLINE=1
ranh() { [ -e $M/CU-VE ] || [ "$(ioreg -c IOHIDSystem -d 4 -r | grep -o '"HIDIdleTime" = [0-9]*' | head -1 | grep -o '[0-9]*$')" -ge 300000000000 ]; }
cang() { PYTHONDONTWRITEBYTECODE=1 python3 -c "import sys; sys.path.insert(0, 'tools/ve-anh'); import may_ranh; sys.exit(not may_ranh.cang())"; }
while [ ! -e $M/DUNG ]; do
  f=$(ls $M/viec/*.jsonl 2>/dev/null | head -1)
  if [ -z "$f" ] || ! ranh || cang; then sleep 30; continue; fi
  t=$(basename "$f"); echo "$(date +%H:%M) bắt đầu $t"
  case $t in *.anime-*) K=${t#*.anime-}; export KIEU=${K%%.*}; ve=ve-anime.py ;; *) ve=ve-may.py ;; esac
  NHUONG=$([ -e $M/CU-VE ] && echo 0.001 || echo 60) nice -n 10 $M/venv/bin/python -B tools/ve-anh/$ve < "$f" 2> $M/ve.err; r=$?
  if [ $r = 75 ]; then sleep 60; continue; fi
  [ $r = 0 ] || { echo "LỖI $r $t: $(/usr/bin/tail -n 2 $M/ve.err)"; }
  mv "$f" $M/viec-xong/; echo "$(date +%H:%M) xong $t"
done
