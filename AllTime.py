from numpy1 import ArrayStack
from listFunction import *


class allTimeOfarrays:

    def timeFunction(self):
        initialtime_arrays_sorting = time.time()
        selection_sort(showlist())
        self.finaltime_arrays_sorting = time.time() - initialtime_arrays_sorting
        timetaken_arraysSorting = ("\nFinal time of Arrays Selection Sorting = " + str(
            self.finaltime_arrays_sorting))
        return timetaken_arraysSorting

    def timeFunction_BubbleSort(self):
        initialtime_arrays_bubblesorting = time.time()
        bubbleSort(showlist())
        self.finaltime_arrays_Bubble_sorting = time.time() - initialtime_arrays_bubblesorting
        timetaken_arrays_BubbleSorting = (
                "\n=======================================""\nFinal time of Arrays Bubble Sorting = " + str(
            self.finaltime_arrays_Bubble_sorting))
        return timetaken_arrays_BubbleSorting

    def timeFunctioon_InsertionSort(self):
        initialtime_arrays_bubblesorting = time.time()
        insertionSort(showlist())
        self.finaltime_arrays_Bubble_sorting = time.time() - initialtime_arrays_bubblesorting
        timetaken_arrays_BubbleSorting = (
                "\n=======================================""\nFinal time of Arrays Insertion Sorting = " + str(
            self.finaltime_arrays_Bubble_sorting))
        return timetaken_arrays_BubbleSorting

    def qeue_time(self):
        initialtime_QUEUS_Arrays = time.time()
        ArrayStack.QUEUES_Arrays()

        self.finaltime_QUEUS_Array = time.time() - initialtime_QUEUS_Arrays
        timetaken_QUEUS_ARRAY = (
                "\n=======================================""\nFinal time of QUEUS ARRAY = " + str(
            self.finaltime_QUEUS_Array))
        return timetaken_QUEUS_ARRAY

    def stacks_time(self):
        n = 1000000
        x = ['Ali', 'Ahmad', 'Arshad', 'Junaid', 'Hamza', 'Mustafa', 'Zartasha', 'Kanwal', 'Ibrar', 'Hanzla', 'Yaruk',
             'Shafia', 'Tehreem', 'Babar', 'Yasir']
        initial_time = time.time()
        list = [[] for i in range(n)]
        for i in range(1000000):
            L = random.randint(1, 1000000)
            M = random.choice(x)
            N = random.randint(1, 1000000)
            list[i].append(L)
            list[i].append(M)
            list[i].append(N)
        for i in range(1000000):
            list[i].pop()
        final_time = time.time()
        execution_time = final_time - initial_time
        show_message = ("Final time of STACKS ARRAY = " + str(execution_time))
        return show_message

    def stacks_array_time(self):
        initialtime_STACKS_Arrays = time.time()
        ArrayStack.STACKS_Arrays()

        self.finaltime_STACKS_Array = time.time() - initialtime_STACKS_Arrays
        timetaken_QUEUS_ARRAY = (
                "\n=======================================""\nFinal time of STACKS ARRAY = " + str(
            self.finaltime_STACKS_Array))
        return timetaken_QUEUS_ARRAY


alltimeArray = allTimeOfarrays()
