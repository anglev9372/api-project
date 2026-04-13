# @author = Aldrin Torres
# @class = AP CSA "Learning API with Python!"
# Class of 2025

import requests
# this library is not available in codeHS
import sys
import numpy as np
import pandas as pd

def getNutritionFacts(food):
    print("\nGetting nutrition facts for " + food + "...")
    api_url = (
        f"https://world.openfoodfacts.net/cgi/search.pl"
        f"?search_terms={food}"
        f"&search_simple=1&action=process&json=1&lc=en"
        f"&fields=product_name,nutriments,serving_size"
    )
    
    response = requests.get(api_url)
    response.raise_for_status()
    datta = response.json()
    products = datta.get("products", [])
    index = 0

    if len(products) == 0:
        print("Sorry, we couldn't find any products matching " + food + ". Please try again with a different food item.")
        sys.exit()
    blankFrame = pd.DataFrame(ignore_index=True)
    while index < len(products):
        name = products[index].get("product_name")
        if len(products) > 5:
            for i in range(5):
                curName = products[i ].get("product_name")
                if products[i].get("product_name") is not None:
                    blankFrame = blankFrame.append({"{products[i].get("product_name")}", ignore_index=True)
        print("\nClosest product found: " + name)
        print("------------------------" + "-" * len(name))
        if products[index].get("nutriments") is None:
            print("Sorry, we couldn't find any nutritional information for " + name + ".\nSearching next product...")
            index += 1
            continue
        if products[index].get("serving_size") is not None:
            try:
                print(name + " has a serving size of " + str(products[index].get("serving_size")) + ".")
                print(
                    "It has " +  str(round(products[index].get("nutriments", {}).get("energy-kcal_serving"), 1)) + " kcal per serving" + 
                    " as well as " + str(round(products[index].get("nutriments", {}).get("sugars_serving"), 1)) + " grams of sugar per serving."
                )
            except TypeError:
                print("Sorry, we couldn't find the sugar or energy information for " + name + ".")
        else:
            print("Sorry, we couldn't find the serving size for " + food + ".")
            try:
                if str(products[index].get("nutriments", {}).get("energy_unit")) == "kJ":
                    print(
                    "It has " +  str(round(products[index].get("nutriments", {}).get("energy_100g") / 4.184, 1)) + " kcal per 100g" + 
                    " as well as " + str(round(products[index].get("nutriments", {}).get("sugars_100g"), 1)) + " grams of sugar per 100g."
                    )
                else:
                    print(
                        "It has " +  str(round(products[index].get("nutriments", {}).get("energy_100g"), 1)) + " " + str(products[index].get("nutriments", {}).get("energy_unit")) + " per 100g" + 
                        " as well as " + str(round(products[index].get("nutriments", {}).get("sugars_100g"), 1)) + " grams of sugar per 100g."
                    )
            except TypeError:
                print("Sorry, we couldn't find the sugar or energy information for " + name + ".")
        userOpinion = input("Would you like to search the next product matching " + food + "? (yes/no) ")
        if userOpinion.lower() == "no":
            print("Okay, stopping search for " + food + ".")
            break
        else:
            index += 1
            if index < len(products):
                print("\nSearching next product...\n")
            else:
                print("\nNo more products found matching " + food + ". Stopping search.")
            continue
    
getNutritionFacts(input("What food would you like to get the sugar and calorie content for? "))