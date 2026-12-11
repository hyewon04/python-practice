# p01_log_level.rin.py
import logging

logging.basicConfig(level = logging.DEBUG)

logging.debug("debug 메세지")
logging.info("info 메시지")
logging.warning("warning 메시지")
logging.error("errer 메시지")
logging.critical("critical 메시지")