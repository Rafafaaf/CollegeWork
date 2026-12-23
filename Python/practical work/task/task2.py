my_list = [1, 2, 3]
print(my_list)
my_list[0] = 100
print(my_list)

my_tuple = (1, 2, 3)
print(my_tuple)
try:
    my_tuple[0] = 100
except TypeError as error:
    print("TypeError:", error)

my_string = "cat"
print(my_string)
try:
    my_string[0] = "b"
except TypeError as error:
    print("TypeError:", error)

new_string = "b" + my_string[1:]
print(new_string)
