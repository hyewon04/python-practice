# p03_encoding_run.py

message = "안녕"

encoded = message.encode(encoding="utf-8")

print("encoded:\n", encoded)
print(encoded.hex(" "))

# 디코딩: 바이트 데이터 문자열

decoded = encoded.decode(encoding="utf-8")
print("decoded:",decoded)