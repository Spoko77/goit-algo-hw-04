"""
Завдання 3
Порівняйте три алгоритми сортування: злиттям, вставками та Timsort
за часом виконання. Заміри через модуль timeit на масивах різного розміру.
"""

import random
import timeit


def insertion_sort(arr):
    arr = arr[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def measure_time(sort_func, data, repeats=3):
    timer = timeit.Timer(lambda: sort_func(data))
    return min(timer.repeat(repeat=repeats, number=1))


def main():
    sizes = [100, 500, 1000, 5000, 10000]

    print(f"{'Розмір':>8} | {'Insertion':>12} | {'Merge':>12} | {'Timsort':>12}")
    print("-" * 56)

    for size in sizes:
        data = [random.randint(0, 10000) for _ in range(size)]

        t_ins = measure_time(insertion_sort, data)
        t_mrg = measure_time(merge_sort, data)
        t_tim = measure_time(sorted, data)

        print(f"{size:>8} | {t_ins:>12.6f} | {t_mrg:>12.6f} | {t_tim:>12.6f}")

    print("\nДетальні висновки наведено у файлі readme.md")


if __name__ == "__main__":
    main()
