from dataclasses import dataclass

@dataclass

class Recipe():
    name: str
    ingredients: str 
    instructions: str
    serving_size: int 


my_recipes = []

def load_recipes_from_file(filename = 'recipes.txt'):
   
    try:
        with open(filename, 'r') as file: 
            for line in file:
                name, ingredients, instructions, serving_size = line.strip().split('|')
                my_recipes.append(Recipe(name, ingredients, instructions, int(serving_size)))
    except FileNotFoundError:
        print("This file does not exist.")

def save_recipes_to_file(filename = 'recipes.txt'):
    with open(filename, 'w') as file:
        for recipe in my_recipes: 
            file.write(f"{recipe.name}|{recipe.ingredients}|{recipe.instructions}|{recipe.serving_size}\n")



def see_all_recipes(recipes):
    # return my_recipes
    for recipe in recipes:
        print(f"\nName: {recipe.name}")
        print(f"Ingredients: {recipe.ingredients}")
        print(f"Instructions: {recipe.instructions}")
        print(f"Servings: {recipe.serving_size}")

def find_recipe(recipes): 
        find_input = input("Enter recipe name to locate recipe: ")
        for recipe in recipes:
            if recipe.name.lower() == find_input:
                print(f"\nName: {recipe.name}\nIngredients: {recipe.ingredients} \nInstructions: {recipe.instructions}\nServes: {recipe.serving_size}")
                return
        print("No recipe found under this name.")

def add_recipe() -> None:
    
    name = input("Recipe name: ").strip()
    ingredients = input("Ingredients: ").strip()
    instructions = input("Instructions: ").strip()
    serving_size = int(input("Serving size: "))
    
    new_recipe = Recipe(name, ingredients, instructions, serving_size)
    my_recipes.append(new_recipe)
    save_recipes_to_file()
    print(f"Recipe for {name} added!")


def update_recipe(recipes):
    update_input = input("Enter the name of the recipe you would like to update: ").lower()
    for recipe in recipes: 
        if recipe.name.lower() == update_input:
            print("Update recipe name: ") 
            recipe.name = input(" ")
            print("Update recipe ingredients: ")
            recipe.ingredients = input(" ")
            print("Update recipe instructions")
            recipe.instructions = input(" ")
            print("Update recipe servings: ")
            recipe.serving_size = int(input(""))
            save_recipes_to_file()
            print(f"{recipe.name} recipe updated!")
            return
    print("No recipe found to update.")

            #no append. Already an object. Duplicates will be created if a new version is appended. 



def remove_recipe(recipes):
    remove_input = input("Enter recipe name to locate recipe: ").lower()
    for recipe in recipes:
        if recipe.name.lower() == remove_input:
            my_recipes.remove(recipe)
            save_recipes_to_file()
            print(f"{recipe.name} was removed!")
            return 
    print("No recipe found under that name.")
    

def main():
    
    load_recipes_from_file()

    while True: 
        print("Welcome to Recipe Manager! Enter [see] to see all saved recipes, "
        "[add] to add a new recipe, [find] to find a recipe,"
        "[update] to update an existing recipe," 
        "or [remove] to remove a recipe. " 
        "Enter [q] to quit.")
        action = input("> ")
                
        if action == "q":
            print("Bon Appétit!")
            break

        elif action == "see":
            if not my_recipes:
                print("No recipes saved yet.")
            else:
                print("\nSaved Recipes:")
                see_all_recipes(my_recipes)

                
            
        elif action == "add":
            add_recipe()

        elif action == "update":
            update_recipe(my_recipes)

        elif action == "find":
            find_recipe(my_recipes)

        elif action == "remove":
            remove_recipe(my_recipes)
            

if __name__ == '__main__':
    main()