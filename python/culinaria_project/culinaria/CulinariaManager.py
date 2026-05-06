import json
from culinaria.Pantry import Pantry
from culinaria.Recipe import Recipe
class CulinariaManager:
    def __init__(self):
        self.configs = {}
        self.recipes = []
        self.pantry = None

    def set_configs(self):
        """Sets file pathes to pantry, recipes and reports. Gives error if couldn`t find config file"""
        try:
            with open("config.json") as configFile:
                self.configs = json.load(configFile)
        except FileNotFoundError:
            print("File for configs not found!")

    def get_recipe_and_pantry(self):
        """Sets pantry and list of avaliable recipies. Gives error if couldn`t find config file"""

        self.pantry = Pantry(self.configs["pantry_file"])
        try:
            with open(self.configs["recipe_file"]) as recipeFile:
                recipes_json = json.load(recipeFile)
                
        except FileNotFoundError:
            print("File for Recipes not found!")
        for resip in recipes_json:
            self.recipes.append(Recipe(resip['name'].strip(),resip["ingredients"])) 

    def manage(self):
        """Enters the interactive command loop. Takes input command. Ends if exit command is called"""
        print("Interactive mode is on")
        running = True
        while running:
            print("Enter command:")
            command = input(" > ")
            running=self.execute_one_command([word.strip() for word in command.split()])

    def execute_one_command(self,commands):
        """Processes input command by calling corresponding methods. Return to command input if unknown command was entered"""
        if len(commands)<1:
            print("No command was entered")
            return
        
        command = commands[0].lower()
        if command == "recipe":
            self.manage_recipe_commands(commands[1:])
            return True
        elif command == "pantry":
            self.manage_pantry_commands(commands[1:])
            return True
        elif command == "plan":
            print(self.plan())
            return True
        elif command == "exit":
            self.pantry.json_dump()
            print("Pantry saved. Goodbye!")
            return False
        else:
            print(f"Unknown command: {command}")
    
    def manage_recipe_commands(self, commands):
        """Processes recipe commands by calling corresponding methods. Return to command input if unknown command was entered"""
        # commands = commands.split(" ")
        if not commands[0]:
            print("No recipe command was entered")
        command = commands[0].lower()
        if command=="list":
            self.recipe_list()
        elif command=="view":
            self.recipe_view(" ".join(commands[1:]).strip('"'))
        elif command=="gap":
            print(self.recipe_gap(" ".join(commands[1:]).strip('"').strip("'")))
        elif command=="cook":
            print(self.recipe_cook(" ".join(commands[1:]).strip('"').strip("'")))
        else:
            print(f"Unknow command for recipe: {command}")
        
    def manage_pantry_commands(self, commands):
        """Processes pantry commands by calling corresponding methods. Return to command input if unknown command was entered"""
        # commands = commands.split(" ")
        if not commands[0]:
            print("No pantry command was entered")
        command = commands[0].lower()
        if command=="add":
            print(self.pantry.add(" ".join(commands[1:-1]).strip('"').strip("'"),int(commands[-1])))
        elif command=="use":
            print(self.pantry.use(" ".join(commands[1:-1]).strip('"').strip("'"),int(commands[-1])))
        elif command=="process":
            self.pantry.process(commands[1],self.configs['report_file'])
        else:
            print(f"Unknow command for pantry: {command}")
        
    def recipe_list(self):
        """Prints a simple, numbered list of all available recipe names."""
        for i in range(len(self.recipes)):
            print(f" {i+1}.",self.recipes[i].name)
    
    def recipe_view(self, recipe_name):
        """Prints the full details of a specific recipe, including its name and list of ingredients."""
        for res in self.recipes:
            if res.name.strip().lower() == recipe_name.lower():
                print(res)
                return
        print(f"Recipe: {recipe_name} is not in recipe book")
    
    def recipe_gap(self, recipe_name):
        """Performs a "gap analysis" and prints a shopping list of missing ingredients for a specific recipe. Or prints that all ingredients are in stock"""
        # recipe_name = " ".join(recipe_name).strip('"')
        needed_ingrs=None
        # origName = recipe_name
        for res in self.recipes:
            if res.name.lower() == recipe_name.lower():
                needed_ingrs = res.get_ingredients()
        if needed_ingrs==None:
            raise ValueError(f"Recipe: {recipe_name},is not in recipe book")
        out = f"Shopping List for '{recipe_name}':"
        ingrs =''
        for ingredient, required in needed_ingrs.items():
            if not self.pantry.check_ingredient_avalibility(ingredient, required):
            # in_stock = self.pantry.storage.get(ingredient,0)
            # if in_stock<required:
                ingrs += f"\n - {ingredient}: {required-self.pantry.storage.get(ingredient,0)}"
        if len(ingrs)<1:
            ingrs = "\nAll ingredients are in stock"
        return out + ingrs

    def plan(self):
        """This algorithm determines which recipes are fully cookable by iterating through collection 
        of recipes and, for each one, verify if the pantry's current inventory meets all of its ingredient requirements."""
        fully_cookable = []
        for res in self.recipes:
            gap_report = self.recipe_gap(res.name)
            if "All ingredients are in stock" in gap_report:
                fully_cookable.append(res.name)
        if fully_cookable!=[]:
            out = "Cookable Recipes:"
            for res_name in fully_cookable:
                out += f"\n - {res_name}"
        else:
            out = "No recipe can be cooked"

        return out

    def recipe_cook(self,recipe_name):
        """Checks if a recipe is cookable. If it is, it consumes the required ingredients from the pantry. If not, it reports an error."""
        # recipe_name = " ".join(recipe_name)
        gap_report = self.recipe_gap(recipe_name)
        if "All ingredients are in stock" not in gap_report:
            raise ValueError(f"Recipe is not cookable: {gap_report}")
        for res in self.recipes:
            if res.name==recipe_name:
                for ingr, quant in res.get_ingredients().items():
                    self.pantry.use(ingr,quant)
        return f"Successfully cooked '{recipe_name}'. Pantry has been updated. "
        
        