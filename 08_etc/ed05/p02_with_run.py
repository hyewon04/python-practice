# p02_with_run.py

with open("pcwk.txt","w",encoding="utf-8") as f:
    f.write("with문을 이용한 파일 처리\n")
    f.write("자동으로 파일이 닫힙니다.\n")

print("파일 저장 완료")
print("파일 닫힘 여부:", f.closed)