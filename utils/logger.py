import logging
import os


class Logger:

    @staticmethod
    def get_logger(name="Automation"):

        if not os.path.exists("logs"):
            os.makedirs("logs")
        # Creates a logger with the specified name
        logger = logging.getLogger(name)

        # Check if the logger already has handlers to avoid duplicate logs
        if logger.handlers:
            return logger
        #Sets which log messages to record
        logger.setLevel(logging.INFO)
        
        #Defines the log message format
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )
        #Writes logs into a file
        file_handler = logging.FileHandler("logs/automation.log")
        file_handler.setFormatter(formatter)
        
        #Prints logs on the terminal
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        #Attaches a file or console handler to the logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        return logger