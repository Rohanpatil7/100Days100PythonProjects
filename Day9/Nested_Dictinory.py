
# Simple Dictionary
dict1 = {
    'Name': 'John', 
    'Age': 25, 
    'City': 'New York'
    }

# Nested List Inside Dictionary
dict2 = {
    "key1":[1,2,3],
    "key2":[4,5,6]
}
# Accessing values from the nested dictionary
print(dict2['key1']) # Output: [1, 2, 3]
print(dict2['key1'][1]) # Output: 2

# Nested List
nest_list = [1, 2, [3, 4], 5]

# Accessing values from the nested list
print(nest_list[2]) # Output: [3, 4]
print(nest_list[2][1]) # Output: 4

# Nested Dictionary
travel_log = {
    "France": {"cities_visited": ["Paris", "Lille", "Dijon"], 
               "total_visits": 12    
               },

    "Germany": {"cities_visited": ["Berlin", "Hamburg", "Stuttgart"], 
                "total_visits": 5
                },
}

# Accessing values from the nested dictionary
print(travel_log["France"]["cities_visited"]) # Output: ['Paris', 'Lille', 'Dijon']
print(travel_log["Germany"]["total_visits"]) # Output: 5    
print(travel_log["Germany"]["cities_visited"][1]) # Output: Hamburg 
