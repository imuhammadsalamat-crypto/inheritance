class Vehicle:
    def assemble(self): pass

class SUV(Vehicle):
    def assemble(self): return "Installing 4WD chassis and suspension system."

class ElectricSUV(SUV): 
    def assemble(self): return f"{super().assemble()} + Installing 100kWh Battery."

class FactorySystem:
    def __init__(self):
        self.line = ElectricSUV()

    def produce(self):
        print(self.line.assemble())

if __name__ == "__main__":
    FactorySystem().produce()