# p05_path_home.py

from pathlib import Path

home_dir = Path.home()
print("홈 디렉터리: ",home_dir) # C:\Users\PC06

print("="*30)
current_dir = Path.cwd()
print("현재 작업 디렉터리: ",current_dir)