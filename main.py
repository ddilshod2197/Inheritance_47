# 47. Bog‘ parvarishi

class GardenCare:
    def __init__(self, plant_type, cost):
        self.plant_type = plant_type    # "Gul", "Daraxt", "Sabzavot" va h.k.
        self.cost = cost                # parvarish xarajati ($)

    def get_cost(self):
        """O‘simlik parvarishi xarajati"""
        return self.cost

    def __str__(self):
        return f"{self.plant_type:14} | {self.cost:7.2f}$"


# -----------------------------------------------
# Voris sinflar (emoji va chiroyli format bilan)
# -----------------------------------------------

class FlowerCare(GardenCare):
    def __str__(self):
        return f"🌸 {self.plant_type:12} → {self.cost:7.2f}$ (sug‘orish, o‘g‘it, kesish)"


class TreeCare(GardenCare):
    def __str__(self):
        return f"🌳 {self.plant_type:12} → {self.cost:7.2f}$ (kesish, sug‘orish, himoya)"


# Qo‘shimcha misollar uchun (foydali bo‘lishi mumkin)
class VegetableCare(GardenCare):
    def __str__(self):
        return f"🥕 {self.plant_type:12} → {self.cost:7.2f}$ (sug‘orish, o‘g‘it, zararkunandalarga qarshi)"


# --------------------------------------------------
# Bog‘ parvarishi xarajatlarini chiqarish
# --------------------------------------------------

def show_garden_care_costs(plants):
    print("\n" + "═" * 70)
    print("       BOG‘ PARVARISHI XARAJATLARI       ".center(70))
    print("═" * 70)
    print("O‘simlik turi                  Xarajat ($)")
    print("─" * 70)

    total_cost = 0

    for plant in plants:
        print(plant)
        total_cost += plant.get_cost()

    print("─" * 70)
    print(f"JAMI PARVARISH XARAJATI:                     {total_cost:10.2f}$")
    print("═" * 70 + "\n")


# Test ma'lumotlari
osimliklar = [
    FlowerCare("Atirgul", 18.50),
    TreeCare("Olma daraxti", 65.00),
    FlowerCare("Lola", 12.00),
    TreeCare("O‘rik daraxti", 55.00),
    VegetableCare("Pomidor", 28.00),
    FlowerCare("Romashka", 9.80),
]

show_garden_care_costs(osimliklar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol o‘simliklaringiz:\n")
misol_osimliklar = [
    FlowerCare("Gul", 20),
    TreeCare("Daraxt", 50),
]

show_garden_care_costs(misol_osimliklar)
