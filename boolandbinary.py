# a = True
# b = False
# result1 = a and b
# print(result1)

# result2 = a or b
# print(result2)

# result3 = not a
# print(result3)

# result3 = not b
# print(result3)


# a =15
# if a >= 18 :
#     print("You are an adult")
# else:
#     print("You are not adult")


# for binary types

# Bytes
# my_num = b"Hello, World"
# print(my_num)
my_mes = "Hello, World"
print(bytes(my_mes, 'utf-8'))
print(bytes())


# in hexadecimal
# fromhex() decodes string with two hexadecimal digits per byte to return a bytes object
print(bytes.fromhex('FFFF F21E  '))
print(bytes.fromhex('2EF0 F1F2'))

#hex()-return string object with two hexadecimal digitd for each byte in instant
print(bytes.hex(b'\xff\xff\xf2\x1e').upper())

# bytearray

# my_bytearray = bytearray([1, 2, 3])
# print(my_bytearray)
my_bytearray = [1, 2, 3]
my_bytearray.append(5)
print(bytearray(my_bytearray))

my_bytearray.remove(5)
print(bytearray(my_bytearray))

my_bytearray.extend([2, 3])
print(bytearray(my_bytearray))


my_bytearray.extend(bytearray([2, 3]))
print(my_bytearray)


# for memoryview
my_bytearrays = bytearray([1, 2, 3, 4, 5])
my_memeryview = memoryview(my_bytearrays)
print(my_memeryview)

