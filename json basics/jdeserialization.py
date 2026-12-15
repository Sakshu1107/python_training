import json
json_var = """
{
"country" : {
"name": "INDIA",
"Languages_spoken": [
{
"names" : ["hindi", "English", "Bengali", "Telgu"]
}
]
}
}
"""
var = json.loads(json_var)
print(var)