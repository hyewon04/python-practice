# p08_console_file_excepton_run.py

import logging
import sys
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

logger = logging.getLogger("member_app")
logger.setLevel(logging.DEBUG)
logger.propagate = False

formatter = logging.Formatter(
    "%(asctime)s [%(levelname)s] %(name)s %(funcName)s : %(lineno)d - %(message)s"
)

# 콘솔 Handler
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(formatter)

# 파일 Handler
file_handler = logging.FileHandler("logs/member.log", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(formatter)

# 중복 Handler 등록 방지
if not logger.handlers:
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

try:
    result = 10/0

except ZeroDivisionError as e:
    logger.error("계산 오류:%s",e)

