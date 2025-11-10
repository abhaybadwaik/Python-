def calculate_total_runs(arr):
    total_runs = arr[1] * 4 + arr[2] * 6 + arr[3] * 2 + arr[4] * 3 + arr[5] * 1
    return total_runs

arr = ['sachin', 10, 6, 2, 3, 5]

total_runs = calculate_total_runs(arr)

print("Total runs scored by", arr[0], ":", total_runs)
