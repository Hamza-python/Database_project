from tkinter import *
from DSA_Array_Sorting_Functions import *
from AllTime import *


class DSA:
    def DSA_window(self):
        self.root = Tk()
        self.root.state('zoomed')
        self.root.title("Algorithm and Ds Analysis")
        self.root.configure(background="Slate Gray4")

        Tops = Frame(self.root, bg='Black', bd=5, pady=5, relief=RIDGE)
        Tops.pack(side=TOP)

        lblTittle = Label(Tops, font=('arial', 60, 'bold'), text="      Algorithm and Ds Analysis      ", bd=14,
                          bg='ghost white', fg='Slate Gray4', justify=CENTER)
        lblTittle.grid(row=0, column=0)

        Button_F = Frame(self.root, bg='Slate Gray4', bd=10, relief=RIDGE)
        Button_F.pack(side=RIGHT)

        Button_F1 = Frame(Button_F, bg='ghost white', bd=3, relief=RIDGE)
        Button_F1.pack(side=BOTTOM)

        self.random_list = Button(Button_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                         text_ViewRecords.insert("1.0", showlist())
                                                         ], text="Random List", bd=7, width=15,
                             font=('arial', 15, 'bold')
                             , bg='light grey').pack(padx=20, pady=10)


        self.Sorting_time = Button(Button_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                          text_ViewRecords.insert("1.0", alltimeArray.timeFunction()),
                                                          text_ViewRecords.insert(END,
                                                                                  alltimeArray.timeFunction_BubbleSort()),
                                                          text_ViewRecords.insert(END,
                                                                                  alltimeArray.timeFunctioon_InsertionSort())
                                                          ],
                              text="SORTING TIME",
                              bd=7, width=15, font=('arial', 15, 'bold')
                              , bg='light grey').pack(padx=20, pady=10)

        self.stacks_time = Button(Button_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                         text_ViewRecords.insert("1.0", alltimeArray.stacks_time())],
                             text="STACKS TIME", bd=7, width=15, font=('arial', 15, 'bold')
                             , bg='light grey').pack(padx=20, pady=10)

        self.time_for_qeue = Button(Button_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                           text_ViewRecords.insert("1.0",
                                                                                   alltimeArray.qeue_time())],
                               text="QEUE TIME", bd=7, width=15, font=('arial', 15, 'bold')
                               , bg='light grey').pack(padx=20, pady=10)

        self.list_size = Button(Button_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                       text_ViewRecords.insert("1.0", size_Of_List(showlist()))],
                           text="SIZE OF LIST", bd=7, width=15, font=('arial', 15, 'bold')
                           , bg='light grey').pack(padx=20, pady=10)
        # time_for_bubble = Button(Button_F1, text="Bubble Time", bd=7, width=15, font=('arial', 15, 'bold')
        #                          , bg='light grey').pack(padx=20, pady=10)

        Buttons_F = Frame(self.root, bg='Slate Gray4', bd=10, relief=RIDGE)
        Buttons_F.pack(side=LEFT)

        Buttons_F1 = Frame(Buttons_F, bg='ghost white', bd=3, relief=RIDGE)
        Buttons_F1.pack(side=BOTTOM)

        self.random_array = Button(Buttons_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                           text_ViewRecords.insert("1.0", random_generation())],
                              text="Random Array", bd=7, width=15, font=('arial', 15, 'bold')
                              , bg='light grey').pack(padx=20, pady=10)

        self.selection_sort_array = Button(Buttons_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                                   text_ViewRecords.insert("1.0", ExecutionTime(SelectionSort,
                                                                                                                random_generation(),
                                                                                                                "selection sortin")),
                                                                   text_ViewRecords.insert("1.0", ExecutionTime(InsertionSort,
                                                                                                                random_generation(),
                                                                                                                "insertion sorting")),
                                                                   text_ViewRecords.insert("1.0", ExecutionTime(BubbleSort,
                                                                                                                random_generation(),
                                                                                                                "Bubble sorting"))],
                                      text="Sorting Time", bd=7, width=15, font=('arial', 15, 'bold')
                                      , bg='light grey').pack(padx=20, pady=10)

        self.time_for_stacks_array = Button(Buttons_F1, text="STACKS TIME",
                                       command=lambda: [text_ViewRecords.delete("1.0", END),
                                                        text_ViewRecords.insert("1.0", alltimeArray.stacks_array_time())], bd=7,
                                       width=15,
                                       font=('arial', 15, 'bold')
                                       , bg='light grey').pack(padx=20, pady=10)
        self.time_for_qeue_array = Button(Buttons_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                                  text_ViewRecords.insert("1.0", alltimeArray.qeue_time())],
                                     text="QEUE TIME",
                                     bd=7, width=15, font=('arial', 15, 'bold')
                                     , bg='light grey').pack(padx=20, pady=10)
        self.size_of_array = Button(Buttons_F1, command=lambda: [text_ViewRecords.delete("1.0", END),
                                                            text_ViewRecords.insert("1.0", sizeOfArray(random_generation()))],
                               text="ARRAY SIZE", bd=7, width=15, font=('arial', 15, 'bold')
                               , bg='light grey').pack(padx=20, pady=10)


        center_F = Frame(self.root, bg='Slate Gray4', bd=10, relief=RIDGE)
        center_F.pack(side=LEFT)

        center_F1 = Frame(center_F, bg='ghost white', bd=3, relief=RIDGE)
        center_F1.pack(side=TOP)

        scrollbar = Scrollbar(center_F1, orient=VERTICAL)
        scrollbar.pack(side=RIGHT, fill=Y)
        text_ViewRecords = Text(center_F1, yscrollcommand=scrollbar.set, width=150, height=100)
        text_ViewRecords.pack(side=TOP, fill=BOTH, expand=1, padx=10, pady=10)
        scrollbar.configure(command=text_ViewRecords.yview)

        self.root.mainloop()

object = DSA()
# object = DSA(root)