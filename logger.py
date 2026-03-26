import csv
import os
from datetime import datetime

class Logger:
    def __init__(self, filename="drowsiness_log.csv"):
        self.filename = filename
        file_exists = os.path.isfile(self.filename)

        if not file_exists:
            with open(self.filename, mode='w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([
                    "timestamp",
                    "ear",
                    "eye_closed_seconds",
                    "drowsy"
                ])

    def log(self, ear, closed_time, drowsy):
        with open(self.filename, mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                round(ear, 3),
                round(closed_time, 2),
                drowsy
            ])
