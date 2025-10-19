# src/cypher_utils/decorators.py
import logging
import functools
import time

logger = logging.getLogger("cypher_utils")
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def log_function(func):
    """Decorator to log function entry, exit, duration, and errors."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        func_name = func.__name__
        logger.info(f"➡️ Entering {func_name}")
        start = time.time()
        try:
            result = func(*args, **kwargs)
            duration = (time.time() - start) * 1000
            logger.info(f"✅ Exiting {func_name} (took {duration:.2f} ms)")
            return result
        except Exception as e:
            logger.exception(f"💥 Error in {func_name}: {e}")
            raise
    return wrapper
