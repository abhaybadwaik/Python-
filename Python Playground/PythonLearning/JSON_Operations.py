import json
json_string = '{"name": "John", "age": 30, "city": "New York"}'
python_dict = json.loads(json_string)
print(python_dict)

# with open('data.json') as file:
#     python_dict = json.load(file)
# print(python_dict)
#
python_dict = {"name": "John", "age": 30, "city": "New York"}
json_string = json.dumps(python_dict)
print(json_string)
