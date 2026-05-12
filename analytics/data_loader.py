import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("\nLoading data...")
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
        except FileNotFoundError:
            print("Error: File not found.")
        return self.students

    def preview(self, n=5):
        print(f"\nFirst {n} rows:")
        for s in self.students[:n]:
            print(f"{s.get('student_id')} | GPA: {s.get('GPA')}")