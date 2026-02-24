# Task 1: Writing and Testing a Decorator
# one time setup
import logging
from functools import wraps
logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log","a"))

def logger_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        # To write a log record:
        logger.log(logging.INFO, f"function: {func.__name__}")

        if args:
            logger.log(logging.INFO, f"positional parameters: {list(args)}")
        else:
            logger.log(logging.INFO, "positional parameters: none")

        if kwargs:
            logger.log(logging.INFO, f"keyword parameters: {dict(kwargs)}")
        else:
            logger.log(logging.INFO, "keyword parameters: none")

        logger.log(logging.INFO, f"return: {result}")
        logger.log(logging.INFO, "-" * 40)

        return result
    return wrapper

@logger_decorator
def hello_world():
    print("Hello, World!")

@logger_decorator
def any_positional(*args):
    return True

@logger_decorator
def only_keywords(**kwargs):
    return logger_decorator

if __name__ == "__main__":
    hello_world()
    any_positional(1, "two", 3.0)
    only_keywords(name="Almas", course="Python100", done=True)