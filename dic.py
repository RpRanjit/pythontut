#dictionary  = a collection of {key:value} pairs ordered and cangeable. No duplicates
capitals = {
    "USA" : "Washington D.C",
    "India" : "New Delhi",
    "China" : "Beijing",
    "Russia" : "Moscow"
}
# print(dir(capitals))
# print(help(capitals))

# print(capitals.get("USA"))
# print(capitals.get("Japan"))

# if capitals.get("USA"):
#     print("That capital exists")
# else:
#     print("That capital doesn't exists")

# capitals.update({"Germany" : "Berlin"})

# capitals.update({"USA" :"Detroit"})
# print(capitals)

# capitals.popitem()
# capitals.clear()


# keys = capitals.keys()
# print(keys)

# for keys in capitals:
#     print(keys)
# for values in capitals.values():
#     print(values)

# item = capitals.items()
# print(item)

for keys, values in capitals.items():
    print(f"{keys} : {values}")





# print(capitals)