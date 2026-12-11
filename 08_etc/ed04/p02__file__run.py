# p01_file_run.py

from pathlib import Path

# 회원 데이터파일에 접근하기
# C:\AI_CAMP_20260921\01_PYTHON\WORKSPACE\member\data
BASE_DIR=Path(__file__).resolve().parent.parent.parent
print("__file__:",__file__) # 현재 실행 파일 위치
print("BASE_DIR:",BASE_DIR)

# 워크스페이스까지 빠져 나온 뒤(BASE_DIR) 경로 작성 
FILE_PATH = BASE_DIR / "member" / "data" / "members.json"
print(FILE_PATH)

# 파일 존재 확인
print(Path(FILE_PATH).exists())