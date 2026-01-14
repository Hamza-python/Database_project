from tkinter import *
import tkinter.messagebox
from Stock_DB import *
from RMS_Bill_DB import *



class stock:
    def stockWindow(self):
        self.rootnext=Tk()
        self.rootnext.state("zoomed")
        self.rootnext.title("RMS stock Data")
        self.rootnext.config(background="Slate Gray4")


        E_Egg_Fried_Rice = StringVar()
        E_Chicken_Manchurian = StringVar()
        E_Chicken_Biryani = StringVar()
        E_Soup = StringVar()
        E_Club_sandwitch = StringVar()
        E_Platter = StringVar()
        E_shawarma = StringVar()
        E_Fruit_chat = StringVar()

        E_Coke = StringVar()
        E_Sprite = StringVar()
        E_Mango_Shake = StringVar()
        E_Banana_shake = StringVar()
        E_Orange_Juice = StringVar()
        E_Green_tea = StringVar()
        E_Tea = StringVar()
        E_Coffee = StringVar()



        self.frame = Frame(self.rootnext, bg="Slate Gray4", bd=20, relief=RIDGE)
        self.frame.place(x = 2, y = 1, width = 560, height = 712)


        self.frame1 = Frame(self.rootnext, bg="Slate Gray4", bd=20, relief=RIDGE)
        self.frame1.place(x=570, y=1, width=795, height=565)
        self.frame_buttons = Frame(self.rootnext, bg="Slate Gray4", bd=20, relief=RIDGE)
        self.frame_buttons.place(x=570, y=571, width=794, height=142)

        self.lbl_egg_fried_rice=Label(self.frame,text="Egg Fried Rice",fg="black",bg="Slate Gray4",font=("arial",15,"bold"))
        self.lbl_egg_fried_rice.grid(row=0,column=0,sticky="w")
        self.Entry_egg_fried_rice = Entry(self.frame,font=("times new roman", 17,"bold"),width=7,bd=7,relief=RIDGE, textvariable = E_Egg_Fried_Rice)
        self.Entry_egg_fried_rice.grid(row=0, column=1, padx=5,pady=2)

        self.lbl_Chicken_Manchurian = Label(self.frame, text="Chicken Manchurian", fg="black", bg="Slate Gray4",
                                        font=("arial", 15, "bold"))
        self.lbl_Chicken_Manchurian.grid(row=1, column=0, padx=2, sticky="w")
        self.Entry_Chicken_Manchurian = Entry(self.frame,
                                          font=("times new roman", 17,"bold"), width=7,bd=7,relief=RIDGE,textvariable = E_Chicken_Manchurian)
        self.Entry_Chicken_Manchurian.grid(row=1, column=1, padx=5,pady=2)

        self.lbl_Chicken_Biryani = Label(self.frame, text="Chicken Biryani", fg="black", bg="Slate Gray4",
                                        font=("arial", 15, "bold"))
        self.lbl_Chicken_Biryani.grid(row=2, column=0, padx=2,sticky="w")
        self.Entry_Chicken_Biryani = Entry(self.frame,
                                        font=("times new roman", 17,"bold"),width=7,bd=7,relief=RIDGE,textvariable = E_Chicken_Biryani)
        self.Entry_Chicken_Biryani.grid(row=2, column=1, padx=5,pady=2)

        self.lbl_Soup = Label(self.frame, text="Soup", fg="black", bg="Slate Gray4",
                                        font=("arial", 15, "bold"))
        self.lbl_Soup.grid(row=3, column=0, padx=2,sticky="w")
        self.Entry_Soup= Entry(self.frame,
                                        font=("times new roman", 17,"bold"),width=7,bd=7,relief=RIDGE,textvariable = E_Soup)
        self.Entry_Soup.grid(row=3, column=1, padx=5,pady=2)

        self.lbl_Club_sandwitch = Label(self.frame, text="Club sandwitch", fg="black", bg="Slate Gray4",
                                         font=("arial", 15, "bold"))
        self.lbl_Club_sandwitch.grid(row=4, column=0, padx=2, sticky="w")

        self.Entry_Club_sandwitch = Entry(self.frame,
                                        font=("times new roman", 17,"bold"),width=7,bd=7,relief=RIDGE,textvariable = E_Club_sandwitch)
        self.Entry_Club_sandwitch.grid(row=4, column=1, padx=5,pady=2)

        self.lbl_Platter = Label(self.frame, text="Platter", fg="black", bg="Slate Gray4",
                                         font=("arial", 15, "bold"))
        self.lbl_Platter.grid(row=5, column=0, padx=2, sticky="w")
        self.Entry_Platter = Entry(self.frame,
                                        font=("times new roman", 17,"bold"),width=7,bd=7,relief=RIDGE,textvariable = E_Platter)
        self.Entry_Platter.grid(row=5, column=1, padx=5,pady=2)

        self.lbl_Shawarma = Label(self.frame, text="Shawarma", fg="black", bg="Slate Gray4",
                                         font=("arial", 15, "bold"))
        self.lbl_Shawarma.grid(row=6, column=0, padx=2, sticky="w")
        self.Entry_Shawarma = Entry(self.frame,
                                        font=("times new roman", 17,"bold"),width=7,bd=7,relief=RIDGE,textvariable = E_shawarma)
        self.Entry_Shawarma.grid(row=6, column=1, padx=5,pady=2)
            #
        self.lbl_Fruit_chat = Label(self.frame, text="Fruit chat", fg="black", bg="Slate Gray4",
                                         font=("arial", 15, "bold"))
        self.lbl_Fruit_chat.grid(row=7, column=0, padx=2, sticky="w")
        self.Entry_Fruit_chat = Entry(self.frame,
                                          font=("times new roman", 17,"bold"), width=7,bd=7,relief=RIDGE,textvariable = E_Fruit_chat)
        self.Entry_Fruit_chat.grid(row=7, column=1, padx=5,pady=2)
            #
        self.lbl_Coke = Label(self.frame, text="Coke", fg="black", bg="Slate Gray4",
                                         font=("arial", 15, "bold"))
        self.lbl_Coke.grid(row=8, column=0, padx=2, sticky="w")
        self.Entry_Coke = Entry(self.frame,
                                          font=("times new roman", 17,"bold"), width=7,bd=7,relief=RIDGE,textvariable = E_Coke)
        self.Entry_Coke.grid(row=8, column=1, padx=5,pady=2)

        self.lbl_Sprite = Label(self.frame, text="Sprite", fg="black", bg="Slate Gray4",
                                         font=("arial", 15, "bold"))
        self.lbl_Sprite.grid(row=9, column=0, padx=2, sticky="w")
        self.Entry_Sprite= Entry(self.frame,
                                          font=("times new roman", 17,"bold"), width=7,bd=7,relief=RIDGE,textvariable = E_Sprite)
        self.Entry_Sprite.grid(row=9, column=1, padx=5,pady=2)

        self.lbl_Mango_Shake = Label(self.frame, text="Mango Shake", fg="black", bg="Slate Gray4",
                                         font=("arial", 15, "bold"))
        self.lbl_Mango_Shake.grid(row=10, column=0, padx=2, sticky="w")
        self.Entry_Mango_Shake = Entry(self.frame,
                                          font=("times new roman", 17,"bold"), width=7, bd=7, relief=RIDGE,textvariable = E_Mango_Shake)
        self.Entry_Mango_Shake.grid(row=10, column=1, padx=5, pady=2)

        self.lbl_Banana_Shake = Label(self.frame, text="Banana Shake", fg="black", bg="Slate Gray4",
                                         font=("arial", 15, "bold"))
        self.lbl_Banana_Shake.grid(row=11, column=0, padx=2, sticky="w")
        self.Entry_Banana_Shake = Entry(self.frame,
                                          font=("times new roman", 17,"bold"), width=7, bd=7, relief=RIDGE,textvariable = E_Banana_shake)
        self.Entry_Banana_Shake.grid(row=11, column=1, padx=5, pady=2)


        self.lbl_Orange_Juice = Label(self.frame, text="Orange Juice", fg="black", bg="Slate Gray4",
                                      font=("arial", 15, "bold"))
        self.lbl_Orange_Juice.grid(row=12, column=0, padx=2, sticky="w")
        self.Entry_Orange_Juice = Entry(self.frame,
                                        font=("times new roman", 17,"bold"), width=7, bd=7, relief=RIDGE,textvariable = E_Orange_Juice)
        self.Entry_Orange_Juice.grid(row=12, column=1, padx=5, pady=2)

        self.lbl_Green_tea = Label(self.frame, text="Green tea", fg="black", bg="Slate Gray4",
                                      font=("arial", 15, "bold"))
        self.lbl_Green_tea.grid(row=13, column=0, padx=2, sticky="w")
        self.Entry_Green_tea = Entry(self.frame,
                                        font=("times new roman", 17,"bold"), width=7, bd=7, relief=RIDGE,textvariable = E_Green_tea)
        self.Entry_Green_tea.grid(row=13, column=1, padx=5, pady=2)


        self.lbl_tea = Label(self.frame, text="Tea", fg="black", bg="Slate Gray4",
                                      font=("arial", 15, "bold"))
        self.lbl_tea.grid(row=0, column=3, padx=2, sticky="w")
        self.Entry_tea = Entry(self.frame,
                                        font=("times new roman", 17,"bold"), width=7, bd=7, relief=RIDGE,textvariable = E_Tea)
        self.Entry_tea.grid(row=0, column=4, padx=5, pady=2)

        self.lbl_Coffee = Label(self.frame, text="Coffee", fg="black", bg="Slate Gray4",
                                      font=("arial", 15, "bold"))
        self.lbl_Coffee.grid(row=1, column=3, padx=2, sticky="w")
        self.Entry_Coffee = Entry(self.frame,
                                        font=("times new roman", 17,"bold"), width=7, bd=7, relief=RIDGE,textvariable = E_Coffee)
        self.Entry_Coffee.grid(row=1, column=4, padx=5, pady=2)


        self.ShowJoin = Button(self.frame, text="Show Join", fg="black", bg="Slate Gray4",
                                    font=("Times new roman", 15, "bold")
                                    , relief=GROOVE, width=7, bd=7, command = lambda :  [
            self.text_BillBox.delete('1.0', 'end'),
            self.text_BillBox.insert("1.0", createjoinString())
        ])
        self.ShowJoin.grid(row=3, column=4, padx=5, pady=2)


        scroll = Scrollbar(self.frame1, orient=VERTICAL)
        scroll.pack(side=RIGHT, fill=Y)
        scroll_horizontal = Scrollbar(self.frame1, orient=HORIZONTAL)
        scroll_horizontal.pack(side=BOTTOM, fill=X)
        self.text_BillBox = Text(self.frame1,wrap = "none", font=("times new roman", 12), relief=GROOVE, bd=7, yscrollcommand=scroll.set,xscrollcommand=scroll_horizontal.set)
        self.text_BillBox.pack(fill=BOTH, expand=1)
        scroll.config(command=self.text_BillBox.yview)
        scroll_horizontal.config(command=self.text_BillBox.xview)


        self.AddButton=Button(self.frame_buttons,text="Add Data",fg="black",bg="Slate Gray4",font=("Times new roman",15,"bold")
                                  ,relief=GROOVE,width=12,bd=9,
                              command=lambda:[tkinter.messagebox.showinfo("Added","Your Record has been saved sucessfully")
                                             ,addbutton()])
        self.AddButton.grid(row=0,column=1,padx=10,pady=30)

        self.Showitems = Button(self.frame_buttons, text="Show stock", fg="black", bg="Slate Gray4",
                                    font=("Times new roman", 15, "bold")
                                    , relief=GROOVE, width=12, bd=9,
        command = lambda: [
            self.text_BillBox.delete('1.0', 'end'),
            self.text_BillBox.insert("1.0", createString())
        ]
        )
        self.Showitems.grid(row=0, column=2, padx=10, pady=30)

        self.ShowtotalcostButton = Button(self.frame_buttons, text="Sum of Total Cost", fg="black", bg="Slate Gray4",
                                    font=("Times new roman", 15, "bold" )
                                    , relief=GROOVE, width=12, bd=9, command=lambda :[
            self.text_BillBox.delete('1.0', 'end'),
                self.text_BillBox.insert("1.0", "\t\tDaily sale amount Report\n"),
                self.text_BillBox.insert(END, "=====================================================\n"),
            self.text_BillBox.insert(END, "Total Cost = "+(showsumoftotalcost()))
        ])
        self.ShowtotalcostButton.grid(row=0, column=3, padx=10, pady=30)

        self.ExitButton = Button(self.frame_buttons, text="Exit", fg="black", bg="Slate Gray4",
                                    font=("Times new roman", 15, "bold")
                                    , relief=GROOVE, width=12, bd=9, command = lambda : iExit())
        self.ExitButton.grid(row=0, column=4, padx=10, pady=30)

        def addbutton():
            adddataintostock(E_Egg_Fried_Rice.get(), 1)
            adddataintostock(E_Chicken_Manchurian.get(), 2)
            adddataintostock(E_Chicken_Biryani.get(),3)
            adddataintostock(E_Soup.get(), 4)
            adddataintostock(E_Club_sandwitch.get(),5)
            adddataintostock(E_Platter.get(),6)
            adddataintostock(E_shawarma.get(),7)
            adddataintostock(E_Fruit_chat.get(),8)
            adddataintostock(E_Coke.get(),9)
            adddataintostock(E_Sprite.get(),10)
            adddataintostock(E_Mango_Shake.get(),11)
            adddataintostock(E_Banana_shake.get(),12)
            adddataintostock(E_Orange_Juice.get(),13)
            adddataintostock(E_Green_tea.get(),14)
            adddataintostock(E_Tea.get(),15)
            adddataintostock(E_Coffee.get(),16)


        def iExit():
            iExit = tkinter.messagebox.askyesno("RMS stock Data", "Confirm you want to exit")
            if iExit > 0:
                self.rootnext.destroy()

        self.rootnext.mainloop()

obj = stock()
# obj.stockWindow()

