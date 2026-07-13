import json
import os


class Helpers:

    @staticmethod
    def load_json(file_path):

        with open(file_path, "r") as file:
            return json.load(file) #Converts JSON into Python data

    @staticmethod
    # Check if a file exists at the given path
    def file_exists(file_path):

        return os.path.exists(file_path)