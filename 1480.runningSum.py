from typing import List


def running_sum(nums: List[int]) -> list[int]:
    new_list = []
    total = 0

    for i in range(len(nums)):
        if len(new_list) == 0:
            new_list.append(nums[i])
            total += nums[i]
        else:
            new_value = nums[i] + total
            total += nums[i]
            new_list.append(new_value)

    return new_list


# buat array baru kosong
# append array(0)
# lalu iterate setiap array num
# setiap iterate tambahkan dengan array ke- (panjang array)
# return array baru

#
# def my_append(arr: list, value):
#     new_arr = [None] * (len(arr) + 1)
#     for i in range(len(arr)):
#         new_arr[i] = arr[i]
#     new_arr[len(arr)] = value
#     return new_arr
#


def main():
    # print(running_sum([1, 2, 3, 4]))
    print(running_sum([1, 1, 1, 1, 1]))
    # x = [1, 2, 3]
    # print(my_append(x, 20))


if __name__ == "__main__":
    main()
