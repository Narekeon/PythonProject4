from analytics import FileManager, DataLoader, SleepAnalyser, DataAnalyser, ResultSaver, Report


def main():

    fm = FileManager('students.csv')
    if not fm.check_file():
        return
    fm.create_output_folder()


    dl = DataLoader('students.csv')
    data = dl.load()

    if not data:
        return


    analysers = [DataAnalyser(data), SleepAnalyser(data)]

    print("\n--- Running Polymorphism Demo ---")
    for a in analysers:
        print(a)  # Вызов __str__
        a.analyse()
        print("-" * 20)


    print("\n--- Running Association Demo (Report) ---")
    specific_analyser = SleepAnalyser(data)
    saver = ResultSaver({}, 'output/result.json')
    report = Report(specific_analyser, saver)
    report.generate()


if __name__ == "__main__":
    main()