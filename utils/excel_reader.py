import csv
from utils.logger import Logger

class ExcelReader:
    def __init__(self):
        self.logger = Logger(__name__)
    
    def read_csv(self, file_path):
        self.logger.info(f"Reading CSV file: {file_path}")
        data = []
        try:
            with open(file_path, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    data.append(row)
            self.logger.info(f"Successfully read {len(data)} rows")
            return data
        except FileNotFoundError:
            self.logger.error(f"File not found: {file_path}")
            raise
        except Exception as e:
            self.logger.error(f"Error reading CSV file: {str(e)}")
            raise