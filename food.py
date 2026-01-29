import time
import random

while True:
    carbohydrates = input(
        "Provide at least 7 carbohydrate foods separated by commas (e.g. ugali,potato,rice): "
    )

    carbs_list = [food.strip() for food in carbohydrates.split(",") if food.strip()]

    if len(carbs_list) < 7:
        print("Minimum of 7 carbohydrate items required.\n")
        continue

    while True:
        proteins = input(
            "Provide at least 7 protein foods separated by commas (e.g. beans,eggs,fish): "
        )

        protein_list = [food.strip() for food in proteins.split(",") if food.strip()]

        if len(protein_list) < 7:
            print(" Minimum of 7 protein items required.\n")
            continue

        print("\nCreating your menu, please wait...")
        time.sleep(3)

        res1 = random.choice(carbs_list)
        res2 = random.choice(protein_list)

        print(f"\n🍽️ Try **{res1.upper()}** with **{res2.upper()}** today!")
        break

    break
