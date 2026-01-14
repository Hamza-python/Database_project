import numpy as np
from collections import deque
import random


class ArraysofStackQueus:
    def __init__(self):
        i = 0
        self.listed = []
        while i < 1000:
            l = random.randint(1, 9)
            ans = ['Ali', 'Ahmad', 'Arshad', 'Junaid', 'Babar', 'Yasir']
            m = random.choice(ans)
            n = random.randint(1, 9)
            list = np.append(l, m)
            list2 = np.append(list, n)
            (self.listed.append(list2))
            i = i + 1

    def QUEUES_Arrays(self):
        #
        queus = deque()
        i = 0
        while i < 1000:
            queus.appendleft(self.listed[i])
            print(queus)
            i = i + 1
        for i in range(1000):
            queus.pop()
        return queus

    def STACKS_Arrays(self):
        forStacks = []
        i = 0
        while i < 1000:
            forStacks.append(self.listed[i])
            i = i + 1
        for i in range(1000):
            forStacks.pop()
        return forStacks


ArrayStack = ArraysofStackQueus()
