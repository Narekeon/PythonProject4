class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class SleepAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):

        low_sleep = []
        high_sleep = []

        for s in self.students:
            try:

                hours = float(s['sleep_hours'])
                gpa = float(s['GPA'])
                if hours < 6:
                    low_sleep.append(gpa)
                else:
                    high_sleep.append(gpa)
            except (ValueError, KeyError):
                continue

        avg_low = sum(low_sleep) / len(low_sleep) if low_sleep else 0
        avg_high = sum(high_sleep) / len(high_sleep) if high_sleep else 0

        self.result = {
            "analysis": "Sleep vs GPA",
            "total_students": len(self.students),
            "low_sleep": {
                "students": len(low_sleep),
                "avg_gpa": round(avg_low, 2)
            },
            "high_sleep": {
                "students": len(high_sleep),
                "avg_gpa": round(avg_high, 2)
            },
            "gpa_difference": round(abs(avg_high - avg_low), 2)
        }


        self.stressed_count = len(list(filter(lambda x: float(x.get('mental_stress_level', 0)) > 7, self.students)))

    def print_results(self):
        print("==============================")
        print("SLEEP VS GPA ANALYSIS REPORT")
        print("==============================")
        super().print_results()
        print(f"High stress students: {self.stressed_count}")
        print("==============================")

    def __str__(self):
        return f"SleepAnalyser: Analysis by sleep hours, {len(self.students)} students"