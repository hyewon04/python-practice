# p02_log_format_run.py

import logging

logging.basicConfig(
    level=logging.DEBUG,
    format= "%(asctime)s [%(levelname)s] %(name)s %(filename)s %(funcName)s : %(lineno)d - %(message)s",
    datefmt= "%Y-%m-%d %H:%M:%S"
)

logging.debug("debug 메세지")  # noqa: LOG015
logging.info("info 메시지")  # noqa: LOG015
logging.warning("warning 메시지")  # noqa: LOG015
logging.error("errer 메시지")  # noqa: LOG015
