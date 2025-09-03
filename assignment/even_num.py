
# numbers = [2, 10, 1, 13, 17, 18, 30, 15, 47, 38]
# def filter_even_numbers(data):
#     even_num = []
#     non_int = []
#     for item in data:
#         try:
#            if item % 2 == 0:
#             even_num.append(item)
#         except:
#               pass
#     return even_num
# result_even = filter_even_numbers(numbers)
# print(result_even)



def main():
    try:
        num_list = int(input("Enter how many numbers you want to enter."))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return
    datas = []
    even_num =[]
    while len(datas) < num_list:
        try:
            numbers = int(input("Enter numbers."))
            datas.append(numbers)
            if numbers % 2 == 0:
                even_num.append(numbers)
        except ValueError:
            print("Invalid number. Please enter an integer.")
    print("All numbers has been listed.")
    return even_num


if __name__ == "__main__":
    result = main()
    print("Even numbers: ", result)
    
