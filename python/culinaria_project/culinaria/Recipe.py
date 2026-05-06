class Recipe:
    def __init__(self, name, ingredients):
        """ Takes string as name and dictionary as ingredients"""
        self.name = name
        self._ingredients = ingredients

    def __str__(self):
        ingredients_string = ""
        for ingr, quvant in self._ingredients.items():
            ingredients_string += f"\n - {ingr}: {quvant}"
        return f"Recipe: {self.name}\nIngredients:{ingredients_string}"

    def get_ingredients(self):
        return self._ingredients