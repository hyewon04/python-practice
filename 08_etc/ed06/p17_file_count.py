# p17_file_count.py

from pathlib import Path

directory = Path(r"C:\AI_CAMP_20260921\01_PYTHON\WORKSPACE")

file_count = 0
dir_count = 0

for path in directory.rglob("*.py"):

    # .venv 디렉터리 제외
    if ".venv" in path.parts: # path.parts는 경로를 구성하는 디렉터리와 파일이름을 튜플로 반환
        continue

    if path.is_file():
        file_count += 1
        print("="*80)
        print(f"경로: {path.resolve()}")
        print("="*80)
            
        try:
            with open(path.resolve(), mode="r", encoding="utf-8") as file:
                for no,line in enumerate(file,start=1):
                    print(f"{no:4d}|{line}",end="")
                    line_count+=1
        except FileNotFoundError as e:
            print("파일이 존재하지 않습니다.")
        except PermissionError:
            print("파일이 접근 권한이 없습니다.")    
        except LookupError:
            print("파일 인코딩을 확인하세요")  



print("파일 수:",file_count)
print("파일 라인수:",line_count)
