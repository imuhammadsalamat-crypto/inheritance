class Food:
    def describe(self): pass

class Pancake(Food):
    def describe(self): return "A fluffy pancake"

class BlueberryPancake(Pancake): 
    def describe(self): return f"{super().describe()} with sweet blueberries"

class Breakfast:
    def __init__(self):
        self.item = BlueberryPancake()
    
    def serve(self):
        print(f"Serving: {self.item.describe()}")

if __name__ == "__main__":
    Breakfast().serve()