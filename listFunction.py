# import random
# import time
import sys
#
# def unsortedList(x, y):
#     unsortedList1 = []
#     c = int(input("Enter the size of list: "))
#     for i in range(0, c):
#         n = random.randint(x, y)
#         unsortedList1.append(n)
#     return unsortedList1
#
#
# # Last in first out stack implementation (LIFO)
# def stack(listPopWithStacks):
#     counter = 0
#     lengthOfList = len(listPopWithStacks)
#     while counter < lengthOfList:
#         listPopWithStacks.pop()
#         counter = counter + 1
#
#
# # TODO: write algorithm
# def insertionSort(insertionList):
#     lenghtofList = len(insertionList)
#     rangeoflist = range(1, lenghtofList)
#     for i in rangeoflist:
#         numbertosort = insertionList[i]
#         while insertionList[i - 1] > numbertosort and i > 0:
#             temp = insertionList[i]
#             insertionList[i] = insertionList[i - 1]
#             insertionList[i - 1] = temp
#             i = i - 1
#     return insertionList
#     # print("With Insertion sortion method: ", insertionList)
#
#
# def bubbleSort(bubbleList):
#     listed = len(bubbleList)
#     isSorted = False
#     while not isSorted:
#         isSorted = True
#         for eachvalue in range(0, listed - 1):
#             if bubbleList[eachvalue] > bubbleList[eachvalue + 1]:
#                 isSorted = False
#                 temp = bubbleList[eachvalue]
#                 bubbleList[eachvalue] = bubbleList[eachvalue + 1]
#                 bubbleList[eachvalue + 1] = temp
#     # print("With Bubble Sortion method: ", bubbleList)
#     return bubbleList
#
#
# # TODO: write algorithm and pseudo code.
# # select first element.
# # compare it with every other element.
# # if smaller retain the value.
# # if bigger assign it to the last.
# def selectionSort(selectionList):
#     counter1 = 0
#     while counter1 < len(selectionList):
#         counter2 = counter1 + 1
#         while counter2 < len(selectionList):
#             if selectionList[counter1] > selectionList[counter2]:
#                 temp = selectionList[counter1]
#                 selectionList[counter1] = selectionList[counter2]
#                 selectionList[counter2] = temp
#             counter2 = counter2 + 1
#         counter1 = counter1 + 1
#     # print("With selection sortion Method: ", selectionList)
#     return selectionList
#
#
# # This function find the size of array.
# def sizeOfArray(listForSize):
#     size = sys.getsizeof(listForSize)
#     # print("Size of the Array is: ", size)
#     return size
#
#
# # This function find the total time.
# def ExecutionTime(method, List):
#     initialTime = time.time()
#     method(List)
#     finalTime = time.time()
#     totalTime = finalTime - initialTime
#     return totalTime


# from DataStructurePart import *
import random
import time


def List():
    # print("\n\n===================BEFORE SORTING=====================")
    # n = 1000
    # x = ['Ali', 'Ahmad', 'Arshad', 'Junaid', 'Hamza', 'Mustafa', 'Zartasha', 'Kanwal', 'Ibrar', 'Hanzla', 'Yaruk',
    #      'Shafia', 'Tehreem', 'Babar', 'Yasir']
    # list = [[] for i in range(n)]
    # for i in range(1000):
    #     L = random.randint(1, 1000)
    #     M = random.choice(x)
    #     N = random.randint(1, 1000)
    #     list[i].append(L)
    #     list[i].append(M)
    #     list[i].append(N)
    list = []
    for i in range(1000):
        L = random.randint(1, 1000)
        list.append(L)
    return list


def showlist():
    x = List()
    return x


def selection_sort(list):
    i = 0
    x = 0
    while i < len(list):
        j = i + 1
        while j < len(list):
            if list[i][x] > list[j][x]:
                temp = list[i]
                list[i] = list[j]
                list[j] = temp
            j = j + 1
        i = i + 1
    return list


def bubbleSort(list):
    listed = len(list)
    isSorted = False
    i = 0
    while not isSorted:
        isSorted = True
        for eachvalue in range(0, listed - 1):
            if list[eachvalue][i] > list[eachvalue + 1][i]:
                isSorted = False
                temp = list[eachvalue][i]
                list[eachvalue][i] = list[eachvalue + 1][i]
                list[eachvalue + 1][i] = temp
    # print("With Bubble Sortion method: ", bubbleList)
    return list


def insertionSort(insertionList):
    lenghtofList = len(insertionList)
    rangeoflist = range(1, lenghtofList)
    j = 0
    for i in rangeoflist:
        numbertosort = insertionList[i][j]
        while insertionList[i - 1][j] > numbertosort and i > 0:
            temp = insertionList[i][j]
            insertionList[i][j] = insertionList[i - 1][j]
            insertionList[i - 1][j] = temp
            i = i - 1
    return insertionList
