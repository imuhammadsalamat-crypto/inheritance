class Ticket:
    def get_perks(self): return "Standard Seat"
class BusinessClass(Ticket):
    def get_perks(self): return f"{super().get_perks()} + Extra Legroom"
class FirstClass(BusinessClass):
    def get_perks(self): return f"{super().get_perks()} + Private Suite"

class AirlineSystem:
    def __init__(self): self.booking = FirstClass()
    def check_perks(self): print(self.booking.get_perks())
if __name__ == "__main__":
    AirlineSystem().check_perks()
