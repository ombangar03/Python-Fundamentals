
def merge_sorted_lists(list_1: list[int], list_2: list[int]) -> list[int]:
    i = 0
    j = 0
    combine_list = []

    while i < len(list_1) and j < len(list_2):

        if list_1[i] < list_2[j]:
            combine_list.append(list_1[i])
            i += 1

        else:
            combine_list.append(list_2[j])
            j += 1
    
    while i < len(list_1):
        combine_list.append(list_1[i])
        i += 1

    while j < len(list_2):
        combine_list.append(list_2[j])
        j += 1


    return combine_list


list_1 = [1, 3, 5]
list_2 = [2, 4, 6]

print(merge_sorted_lists(list_1, list_2))
print(merge_sorted_lists([1, 4, 7], [2, 3, 8]))
# [1, 2, 3, 4, 7, 8]

print(merge_sorted_lists([], [1, 2, 3]))
# [1, 2, 3]

print(merge_sorted_lists([1, 2, 3], []))
# [1, 2, 3]

print(merge_sorted_lists([1, 3, 5], [1, 3, 5]))