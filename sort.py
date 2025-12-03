list_of_bodged_ascii_values ={
"A": 0, "B": 1, "C": 2, "D": 3, "E": 4,
"F": 5, "G": 6, "H": 7, "I": 8, "J": 9,
"K": 10, "L": 11, "M": 12, "N": 13, "O": 14,
"P": 15, "Q": 16, "R": 17, "S": 18, "T": 19,
"U": 20, "V": 21, "W": 22, "X": 23, "Y": 24,
"Z": 25, "Å": 26, "Ä": 27, "Ö": 28
}


def hero_sort(list_of_strings : list) -> list:
    new_list = list_of_strings
    for index in range(0,6):
        cup_0 = []
        cup_1 = []
        

        for item in new_list:
            character = item[0]
            ascii_character = list_of_bodged_ascii_values[character]
            value_to_and = ascii_character >> index
            if value_to_and & 1:
                cup_1.append(item)
            else:
                cup_0.append(item)
        new_list  = cup_0
        new_list += cup_1

    return new_list


        


        







