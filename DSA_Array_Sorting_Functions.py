import numpy as np
import random
import time
# import sys


# generate random numbers between the given range
def random_generation():
    # zeros is a function use to append the value in numpy array.
    unsortedArray = np.zeros(1000, dtype=np.int8)  # int8 is datatype in numpy use for integer value.
    # Use loop to append numbers of elements in the array.
    for i in range(0, 1000):
        unsortedArray[i] = random.randint(1, 100)
    return unsortedArray

# Last in first out stack implementation (LIFO)
def stack(arrayPopWithStacks):
    initial_time = time.time()
    counter = 0
    lengthOfList = len(arrayPopWithStacks)
    # Pop is use to delete the last element of the list.
    while counter < lengthOfList:
        del arrayPopWithStacks[-1]
        counter = counter + 1
    final_time = time.time()
    execution_time = final_time - initial_time
    return_statement = ("Time taking by stacks: " + str(execution_time))
    return return_statement


# TODO: write algorithm for Insertion Sorting.
# 1. Set a maker for the sorting section after the first element.
# 2. Repeat the following until the unsorted section is empty.
#     i.   Select the first unsorted element.
#     ii.  Swap other element to the right to create the correct position and shift the unsorted element.
#     iii. Advance the marker to the right one element.
# Link of Insertion Sorting: https://www.youtube.com/watch?v=OGzPmgsI-pQ
def InsertionSort(insertionArray):
    lenghtofList = len(insertionArray)
    rangeoflist = range(1, lenghtofList)
    for i in rangeoflist:
        numbertosort = insertionArray[i]
        while insertionArray[i - 1] > numbertosort and i > 0:
            temp = insertionArray[i]
            insertionArray[i] = insertionArray[i - 1]
            insertionArray[i - 1] = temp
            i = i - 1
    return insertionArray


# TODO: Write the algorithm for the Bubble Sorting.
# In the bubble sort algorithm, we compare from left to right.
# In the first step we move largest value in the right side by comparing every element.
# Link of the bubble sort is: https://www.youtube.com/watch?v=nmhjrI-aW5o
def BubbleSort(bubbleArray):
    listed = len(bubbleArray)
    isSorted = False
    while not isSorted:
        isSorted = True
        for eachvalue in range(0, listed - 1):
            if bubbleArray[eachvalue] > bubbleArray[eachvalue + 1]:
                isSorted = False
                temp = bubbleArray[eachvalue]
                bubbleArray[eachvalue] = bubbleArray[eachvalue + 1]
                bubbleArray[eachvalue + 1] = temp
    return bubbleArray


# TODO: write algorithm and pseudo code.
# select first element.
# compare it with every other element.
# if smaller retain the value.
# if bigger assign it to the last.
def SelectionSort(Array):
    counter1 = 0
    while counter1 < len(Array):
        counter2 = counter1 + 1
        while counter2 < len(Array):
            if Array[counter1] > Array[counter2]:
                temp = Array[counter1]
                Array[counter1] = Array[counter2]
                Array[counter2] = temp
            counter2 = counter2 + 1
        counter1 = counter1 + 1
    return Array


# This function find the size of array.
def sizeOfArray(arrayForSize):
    size = np.size(arrayForSize)
    # print("Size of the Array is: ", size)
    return size


# This function find the total execution time of any algorithm.
# Method is the function i.e Bubble or Insertion or Selection Sort.
# Array is any Array which you want to find the time of sorting.
# Use of decorator here.
def ExecutionTime(method, Array, name):
    initialTime = time.time()
    method(Array)
    finalTime = time.time()
    totalTime = finalTime - initialTime
    return_statement = ("Total time taking by " + str(name) + " : " + str(totalTime) + "\n")
    return return_statement
