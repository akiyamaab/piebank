import logging
from config import LOG_PATH

logging.basicConfig(filename=LOG_PATH, 
					filemode="a",
					datefmt="%d.%m.%y %H:%M:%S",
					encoding="utf-8",
					format="%(asctime)s [%(levelname)s]: %(message)r",
				)

pylog = logging.getLogger()
pylog.setLevel(logging.INFO)


uv_logger = logging.getLogger("uvicorn")
for handler in pylog.handlers:
	uv_logger.addHandler(handler)