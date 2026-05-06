import json

class Pantry:
    def __init__(self, file_path):
        """Reads dictionary of ingredients from json file. Gives error if couldn`t find file"""
        self.file_path = file_path
        try:
            with open(file_path, "r") as file:
                self.storage = json.load(file)
                
        except FileNotFoundError:
            print("File for Pantry not found!")
            # self.storage={}

    def add(self, ingredient_name, quantity):
        """Adds the specified quantity to an ingredient in the pantry. If the ingredient doesn't exist, adds it. Gives error if quantity is not integer"""
        try:
            quantity = int(quantity)
            
        except ValueError:
            print("Quantity must be integer")
        self.storage[ingredient_name] = self.storage.get(ingredient_name,0) + quantity
        self.json_dump()
        return f"Successfully added {ingredient_name}"

    def json_dump(self):
        """Saves pantry into json"""
        with open(self.file_path, "w") as file:
            json.dump(self.storage, file, indent=2)
    
    def check_ingredient_avalibility(self, ingredient_name, ingredient_quantity):
        """Checks if pantry has enough of ingredient"""
        try:
            ingredient_quantity = int(ingredient_quantity)
        except ValueError:
            print("Quantity must be integer")
            return False
        return self.storage.get(ingredient_name,0)>=ingredient_quantity

    def use(self, ingredient_name, quantity):
        """Reduces the quantity of an ingredient. Fails with an error if stock is insufficient."""
        try:
            quantity = int(quantity)
        except ValueError:
            print("Quantity must be integer")

        if self.check_ingredient_avalibility(ingredient_name, quantity):
            self.storage[ingredient_name] -= quantity
            self.json_dump()
            return f"Successfully used {quantity} of '{ingredient_name}'."
        return f"{quantity} '{ingredient_name}' is needed, only {self.storage[ingredient_name]} was found."

    def process(self, filepath,report_filepath):
        """Reads a text file where each line is a command (e.g., ADD sugar 300) and executes them sequentially by calling other pantry methods. At the end overrides pantry json"""
        try:
            with open(f"{filepath}","r") as file:
                with open(report_filepath,"w") as report:
                    for line in file:
                        lineSplit = line.strip().split(" ")
                        command = lineSplit[0]
                        ingredient = lineSplit[1]
                        quantity = int(lineSplit[2])
                        if command.lower() == "add":
                            self.add(ingredient,quantity)
                            report.write(f"SUCCESS: {command} {ingredient} {quantity}\n")
                        elif command.lower() == "use":
                            if self.check_ingredient_avalibility(ingredient, quantity):
                                s = self.use(ingredient,quantity)
                                report.write(f"SUCCESS: {command} {ingredient} {quantity}\n")
                            else: 
                                s = self.use(ingredient,quantity)
                                report.write(f"ERROR: {s}\n")
                        else:
                            report.write(f"ERROR: Unknown command '{command}'.\n")
                            # print("Unknown command '{command}'.")
            self.json_dump()
            print("Batch processing complete. See 'reports/report.txt' for details.")
        except FileNotFoundError:
            print("File for shopping list not found!")
