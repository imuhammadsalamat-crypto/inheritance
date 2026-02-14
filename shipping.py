class Shipping:
    def get_cost(self): pass
class International(Shipping):
    def get_cost(self): return 50
class PriorityInternational(International): # Deep Inheritance
    def get_cost(self): return super().get_cost() + 100
class LogisticsApp:
    def __init__(self):
        self.service = PriorityInternational()
    def calculate(self):
        print(f"Total Shipping Fee: ${self.service.get_cost()}")
if __name__ == "__main__":
    LogisticsApp().calculate()