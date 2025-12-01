import timeit
import random


def insertion_sort(arr):
    """
    Реалізація алгоритму сортування вставками (Insertion Sort).
    Складність: O(n^2).
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr):
    """
    Реалізація алгоритму сортування злиттям (Merge Sort).
    Складність: O(n log n).
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left, right):
    """
    Допоміжна функція для злиття двох відсортованих масивів.
    """
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def measure_time(sort_func, data):
    """
    Вимірює час виконання функції сортування.
    """
    # Робимо копію даних, щоб сортування не впливало на наступні запуски (якщо in-place)
    # і щоб кожен алгоритм працював з однаковими вхідними даними.
    data_copy = data.copy()
    
    # Використовуємо timeit для одного запуску, оскільки для великих масивів це може бути довго
    return timeit.timeit(lambda: sort_func(data_copy), number=1)


def main():
    # Налаштування тестів
    sizes = [100, 1000, 5000, 10000]
    results = {}

    print(f"{'Algorithm':<20} | {'Size':<10} | {'Time (sec)':<15}")
    print("-" * 50)

    for size in sizes:
        # Генеруємо випадковий масив
        data = [random.randint(0, 100000) for _ in range(size)]

        # Тестуємо Insertion Sort
        # Для великих розмірів Insertion Sort дуже повільний, можна пропустити або попередити
        if size <= 10000: 
            t_insertion = measure_time(insertion_sort, data)
            print(f"{'Insertion Sort':<20} | {size:<10} | {t_insertion:.6f}")
        else:
            print(f"{'Insertion Sort':<20} | {size:<10} | {'Skipped (>10k)':<15}")

        # Тестуємо Merge Sort
        t_merge = measure_time(merge_sort, data)
        print(f"{'Merge Sort':<20} | {size:<10} | {t_merge:.6f}")

        # Тестуємо Timsort (sorted)
        t_timsort = measure_time(sorted, data)
        print(f"{'Timsort (Built-in)':<20} | {size:<10} | {t_timsort:.6f}")
        
        print("-" * 50)

    print("\nВИСНОВКИ:")
    print("1. Insertion Sort (Сортування вставками) є ефективним лише на дуже малих наборах даних.")
    print("   Зі зростанням розміру масиву час виконання зростає квадратично O(n^2), що робить його непридатним для великих даних.")
    print("\n2. Merge Sort (Сортування злиттям) показує стабільну ефективність O(n log n).")
    print("   Він значно швидший за Insertion Sort на великих масивах.")
    print("\n3. Timsort (вбудований sorted) є найшвидшим.")
    print("   Він поєднує найкращі риси обох алгоритмів: використовує Insertion Sort для малих підмасивів (де він швидкий)")
    print("   та Merge Sort для об'єднання відсортованих частин.")
    print("   Крім того, Timsort реалізований на C, що дає йому значну перевагу в швидкості виконання порівняно з чистою реалізацією на Python.")


if __name__ == "__main__":
    main()
