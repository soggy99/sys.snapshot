import psutil
import shutil
import subprocess
import time
from time import gmtime, strftime

tid = strftime("%a, %d %b %Y %H:%M:%S", 
    gmtime(time.time() + 3600))
cpu = f"CPU = {psutil.cpu_percent(1)} %"
ram = f"RAM = {psutil.virtual_memory().used / (1024**3):.2f} GB"
disk = f"DISK = {psutil.disk_usage('/').free / (1024**3):.2f} GB"
raw_data = str(subprocess.run(["lsblk","-r"], capture_output=True).stdout)
split_data = str(raw_data).split("\\n")
count = 0
for a in split_data:
    if "/" in a:
        count += 1
filsystem = f"Externa filsystem = {count}"


mode = "a"
with open ("mitt_system.log",mode) as writer:
    writer.write(f"{tid} | {cpu}, {ram}, {disk}, {filsystem}\n")