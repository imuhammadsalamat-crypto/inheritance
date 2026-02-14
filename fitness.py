class Activity:
    def stats(self):
        return "Daily steps"
class Cardio(Activity):
    def stats(self):
        return f"{super().stats()} + Heart rate"
class HIIT(Cardio):
    def stats(self):
        return f"{super().stats()} + Calories burned"
class FitnessWatch:
    def __init__(self):
        self.app = HIIT()
    def show_vitals(self):
        print(self.app.stats())
if __name__ == "__main__":
    FitnessWatch().show_vitals()
