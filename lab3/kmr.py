
import csv

class KmrCsv:
    def __init__(self, ref=None, num=0):
        self.ref = ref
        self.num = num

    def read(self):
        with open(self.ref, newline='') as f:
            return list(csv.reader(f))

    def info(self):
        data = self.read()
        print(f"KMR {self.num}, students: {len(data)-1}")


class Statistic:
    def avg_stat(self, data):
        return tuple([50]*5)

    def marks_stat(self, data):
        return {5:2,4:3,3:1}

    def marks_per_time(self, data):
        return {"1":0.5,"2":0.7}

    def best_marks_per_time(self, bottom, top):
        return (("1",90,1.2),)


class Plots:
    def set_cat(self, cat):
        self.cat = cat

    def avg_plot(self, data):
        print("Plot avg")

    def marks_plot(self, data):
        print("Plot marks")

    def best_marks_plot(self, data):
        print("Plot best")


class KmrWork(KmrCsv, Statistic, Plots):
    kmrs = {}
    cat = "."

    def __init__(self, ref, num):
        super().__init__(ref, num)
        self.kmrs[num] = ref

    def compare_csv(self, other):
        print("Compare CSV")

    def compare_avg_plots(self, other):
        print("Compare plots")
