# Dùng chung cho ve-may.py và ve-anime.py: đợi máy rảnh, nhường người đang dùng máy.
import os, re, shutil, subprocess, time


def so(ten):
    return subprocess.check_output(["sysctl", "-n", ten], text=True)


def cang():  # 22/12/2026 máy 16 GB treo cứng rồi tự khởi động lại hai lần: swap lên 12 GB, và ổ đĩa đầy không ghi được swap. Mức căng 1 là bình thường
    return int(so("kern.memorystatus_vm_pressure_level")) > 1 or float(re.search(r"used = ([\d.]+)M", so("vm.swapusage"))[1]) > 10000 or shutil.disk_usage("/System/Volumes/Data").free < 12e9


def doi_may_ranh():
    while cang():
        print(time.strftime("%H:%M"), "máy căng bộ nhớ hoặc ổ đĩa sắp đầy, chờ 60 giây", flush=True)
        time.sleep(60)


def nguoi_dung():  # NHUONG=<giây>: vừa có người chạm phím, chuột trong chừng đó giây thì thôi, trả máy (mã thoát 75; hàng vẽ đợi máy rảnh rồi chạy lại, tấm nào có rồi thì bỏ qua)
    n = float(os.environ.get("NHUONG", 0))
    ra = subprocess.run(["ioreg", "-c", "IOHIDSystem", "-d", "4", "-r"], capture_output=True, text=True).stdout if n else ""
    k = re.search(r'"HIDIdleTime" = (\d+)', ra)
    return bool(k) and int(k[1]) / 1e9 < n
