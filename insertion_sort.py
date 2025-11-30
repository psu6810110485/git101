def insertion_sort(x):
    for i in range(1, len(x)):
        key = x[i]
        j = i - 1

        
        while j >= 0 and x[j] > key:
            x[j + 1] = x[j]
            j -= 1

        
        x[j + 1] = key

    return x


data = [12, 11, 13, 5, 6]
sorted_data = insertion_sort(data)
print(sorted_data)
