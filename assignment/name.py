first_name  = input("Enter your first name: ")
last_name  = input("Enter your last name: ")


# using % formatting

print("Using %% format method: Hello %s %s" % (first_name, last_name))

# using str.format() method

print("Using str.format(): Hello! {} {}".format(first_name, last_name))

# Using f-string method
print(f"Using f-string: Hello! {first_name} {last_name}")


 