def selection_sort(x):
    n = len(x)
    for i in range(n):
        min = i
        for j in range(i + 1, n):
            if x[j] < x[min]:
                min = j

        x[i], x[min] = x[min], x[i]

    return x


data = [64, 25, 12, 22, 11]
sorted_data = selection_sort(data)
print(sorted_data)