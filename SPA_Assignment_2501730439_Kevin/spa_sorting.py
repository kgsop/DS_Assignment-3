import time
import random
import sys

sys.setrecursionlimit(15000)

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0

        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def quick_sort_wrapper(arr):
    quick_sort(arr, 0, len(arr) - 1)

def measure_time(sort_func, arr):
    arr_copy = arr.copy()
    start_time = time.time()
    sort_func(arr_copy)
    end_time = time.time()
    return (end_time - start_time) * 1000

def generate_datasets():
    sizes = [1000, 5000, 10000]
    datasets = {}
    
    random.seed(42)
    
    for size in sizes:
        base_list = [random.randint(1, 100000) for _ in range(size)]
        
        datasets[size] = {
            "Random": base_list.copy(),
            "Sorted": sorted(base_list),
            "Reverse": sorted(base_list, reverse=True)
        }
    return datasets

if __name__ == "__main__":
    print("--- Correctness Check ---")
    test_arr = [5, 2, 9, 1, 5, 6]
    
    arr1 = test_arr.copy(); insertion_sort(arr1)
    arr2 = test_arr.copy(); merge_sort(arr2)
    arr3 = test_arr.copy(); quick_sort_wrapper(arr3)
    
    print(f"Original:  {test_arr}")
    print(f"Insertion: {arr1}")
    print(f"Merge:     {arr2}")
    print(f"Quick:     {arr3}\n")

    print("--- Performance Analysis (Time in ms) ---")
    datasets = generate_datasets()
    sizes = [1000, 5000, 10000]
    
    print(f"{'Input Type':<15} | {'Size':<8} | {'Insertion Sort':<16} | {'Merge Sort':<12} | {'Quick Sort':<12}")
    print("-" * 75)
    
    algorithms = [
        ("Insertion Sort", insertion_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort_wrapper)
    ]
    
    for input_type in ["Random", "Sorted", "Reverse"]:
        for size in sizes:
            arr = datasets[size][input_type]
            
            times = {}
            for name, func in algorithms:
                times[name] = measure_time(func, arr)
                
            print(f"{input_type:<15} | {size:<8} | {times['Insertion Sort']:<16.2f} | {times['Merge Sort']:<12.2f} | {times['Quick Sort']:<12.2f}")
        print("-" * 75)