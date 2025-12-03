import json
import tabulate




# Load the json-file and turn it into a dictionary
# TODO load the JSON file into the variable (dictionary) "s_dict"

with open("superheros/superheroes.json","r", encoding = "utf-8", ) as file:
    s_dict = json.load(file)


# Creates the heading of the table, with the superhero and its information categories
def create_table_heading(superheroes_dict):
    heading = list(superheroes_dict["superheroes"]["Superman"].keys())
    heading.insert(0, "Superhero")
    return heading


# This method should create a matrix where each row should correspond to the information given about each superhero
# Example of a row: ['Superman', 'Clark Kent', 'Flight\nSuper Strength\nX-Ray Vision\nHeat Vision\n', 'Kryptonite\nMagic\n', 'Justice League', 'Krypton']
# Should return a matrix where each row is the information about a superhero.
def create_all_hero_information(superheroes_dict):
    global s_dict
    hero_data = []
    for hero_keys in s_dict["superheroes"]:
        hero_data_row = []
        hero_data_row.append(hero_keys)
        for attribute_key in s_dict["superheroes"][hero_keys]:
            atributte = s_dict["superheroes"][hero_keys][attribute_key]
            type_of = type(atributte)
            if type_of == list or type_of == dict:
                powers_string = ""
                for sub_atributte in atributte:
                    powers_string += sub_atributte + "\n"
                hero_data_row.append(powers_string)
                    
            else:
                hero_data_row.append(atributte)
        hero_data.append(hero_data_row)
        



    return hero_data





# Creates a table from the matrix with the superhero information
def create_table(hero_information):
    print(tabulate.tabulate(hero_information, headers=create_table_heading(s_dict), tablefmt="grid"))

create_table(create_all_hero_information(s_dict))
