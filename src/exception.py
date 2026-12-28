import sys
import logging
from src.logger import logging


def error_message_detail(error_message: str, error_details: sys) -> str:
    """Constructs a detailed error message."""
    _, _, exc_tb = error_details.exc_info()
    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno
    return f"Error occurred in script: [{file_name}] at line number: [{line_number}] error message: [{error_message}]"


class CustomException(Exception):
    """Custom exception class for handling specific errors."""

    def __init__(self, error_message, error_details: sys):
        super().__init__(error_message)
        self.error_message = error_message_detail(error_message, error_details)

    def __str__(self):
        return f"CustomException: {self.error_message}"


if __name__ == "__main__":
    try:
        # Example usage that raises an exception
        1 / 0
    except Exception as e:
        logging.exception("An error occurred")
        custom_exception = CustomException(str(e), sys)
        print(custom_exception)
