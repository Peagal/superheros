import json
from sort import hero_sort



def sort(hero_dict : dict) -> list:
    hero_list = []
    for i in hero_dict["superheroes"]:
        hero_list.append(hero_dict["superheroes"][i]["origin"])
    sorted_hero_list = hero_sort(hero_list)
    return sorted_hero_list
   

def match_hero_list_with_hero_dict(hero_dict : dict, hero_list : list) -> dict:
    new_hero_dict = {"superheroes" : {}}
    while len(hero_list) != 0:
        for heroes in hero_dict["superheroes"]:
            if len(hero_list) == 0:
                break

            for j in hero_dict["superheroes"][heroes]:
                if hero_dict["superheroes"][heroes][j] == hero_list[0]:
                    new_hero_dict["superheroes"][heroes] = hero_dict["superheroes"][heroes]
                    hero_list.pop(0)
                    break
    return new_hero_dict




def print_file_contents(file : dict) :
    
    for heroes in file["superheroes"]:
        print(heroes)
        for item in file["superheroes"][heroes]:
            if (item) == "powers":
                for sub_item in file["superheroes"][heroes][item]:
                    print("    ", sub_item)
                print("\n")
          

with open("superheros/superheroes.json", "r", encoding = "utf-8") as file:
    JASON = json.load(file)
    list_to_match = sort(JASON)
    new_dict = match_hero_list_with_hero_dict(JASON, list_to_match)
    print_file_contents(new_dict)