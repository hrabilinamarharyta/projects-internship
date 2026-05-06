from culinaria.CulinariaManager import CulinariaManager
import sys

culinaria_controll = CulinariaManager()

if len(sys.argv)<2:
    raise ValueError("No command was entered")
user_command = sys.argv[1].lower().strip()
culinaria_controll.set_configs()
culinaria_controll.get_recipe_and_pantry()
if user_command.lower() == "manage":
    culinaria_controll.manage()
else:
    culinaria_controll.execute_one_command(sys.argv[1:])