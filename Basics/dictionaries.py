# Use to store key : value pairs
customer = {
    "name" : "rashmika",
    "age" : 24,
    "phone" : 760586534
}

print(customer["name"])
print(customer.get("name"))#This gives same output

#To add new key : value pair to this dictionary

customer["B_day"] = "2002/11/18"

print(customer["B_day"])