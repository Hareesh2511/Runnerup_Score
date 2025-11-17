if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    my_array = list(arr)

    largest = max(my_array)

    second_largest_list = [x for x in my_array if x != largest]

    if n > 0:
        second_largest = max(second_largest_list)
    print(second_largest)


