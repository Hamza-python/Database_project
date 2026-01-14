# from RMS_database import database
from tkinter import *
import tkinter.messagebox
import random
import time
from stockWindow import *
from RMS_Bill_DB import *
from DSA_Analysis_Window import *

class Window1:
    def __init__(self, master):
        self.master = master
        self.master.title("Restaurant Login System")
        self.master.state('zoomed')
        self.master.config(bg='Slate Gray4')
        self.frame = Frame(self.master, bg='Slate Gray4')
        self.frame.pack()

        self.Username = StringVar()
        self.Password = StringVar()

        self.lblTitle = Label(self.frame, text='Restaurant Login System', font=('arial', 70, 'bold'), relief='ridge',bd=20, bg='ghost white',
                              fg='Slate Gray4')
        self.lblTitle.grid(row=0, column=0, columnspan=2, pady=40)
        # ====================================================================================================
        self.LoginFrame1 = LabelFrame(self.frame, width=1350, height=600
                                      , font=('arial', 20, 'bold'), relief='ridge', bg='light grey', bd=20)
        self.LoginFrame1.grid(row=1, column=0)

        self.LoginFrame2 = LabelFrame(self.frame, width=1000, height=600
                                      , font=('arial', 20, 'bold'), relief='ridge', bg='light grey', bd=20)
        self.LoginFrame2.grid(row=2, column=0)
        # ==============================Label And Entry=======================================================
        self.lblUsername = Label(self.LoginFrame1, text='Username', font=('arial', 20, 'bold'), padx=22,pady=22,
                                 bg='light grey', fg='Black')
        self.lblUsername.grid(row=0, column=0)
        self.txtUsername = Entry(self.LoginFrame1, font=('arial', 20, 'bold'),width=19 ,textvariable=self.Username)
        self.txtUsername.grid(row=0, column=1,padx=22,pady=22)

        self.lblPassword = Label(self.LoginFrame1, text='Password', font=('arial', 20, 'bold'), padx=22,pady=22,
                                 bg='light grey', fg='Black')
        self.lblPassword.grid(row=1, column=0)
        self.txtPassword = Entry(self.LoginFrame1, font=('arial', 20, 'bold'),width=19, show="*", textvariable = self.Password)
        self.txtPassword.grid(row=1, column=1,padx=22,pady=22)

        # ==============================Buttons===============================================================

        self.btnLogin = Button(self.LoginFrame2, text='Login', width=17, font=('arial', 20, 'bold'),
                               command=self.Login_System)
        self.btnLogin.grid(row=3, column=0, pady=20, padx=8)

        self.btnReset = Button(self.LoginFrame2, text='Reset', width=17, font=('arial', 20, 'bold'),
                               command=self.Reset)
        self.btnReset.grid(row=3, column=1, pady=20, padx=8)

        self.btnExit = Button(self.LoginFrame2, text='Exit', width=17, font=('arial', 20, 'bold'),
                              command=self.iExit)
        self.btnExit.grid(row=3, column=2, pady=20, padx=8)


    def Login_System(self):
        u = (self.Username.get())
        p = (self.Password.get())
        if (u == str("worker")) and (p == str(12345)):
            tkinter.messagebox.showinfo("Login", "Login Successfully")
            self.master.destroy()

        #----------------------interface-code---------------------------
            root = Tk()
            root.state('zoomed')
            root.title("Restaurant Management System")
            root.configure(background='SLate Gray4')

            Tops = Frame(root, bg='black', bd=5, pady=5, relief=RIDGE)
            Tops.pack(side=TOP)

            lblTittle = Label(Tops, font=('arial', 60, 'bold'), text="Restaurant Management System", bd=21,
                              bg='ghost white', fg='Slate Gray4', justify=CENTER)
            lblTittle.grid(row=0, column=0)

            ReceiptCal_F = Frame(root, bg='Slate Gray4', bd=10, relief=RIDGE)
            ReceiptCal_F.pack(side=RIGHT)

            Buttons_F = Frame(ReceiptCal_F, bg='light grey', bd=3, relief=RIDGE)
            Buttons_F.pack(side=BOTTOM)

            Cal_F = Frame(ReceiptCal_F, bg='light grey', bd=6, relief=RIDGE)
            Cal_F.pack(side=TOP)

            Receipt_F = Frame(ReceiptCal_F, bg='light grey', bd=4, relief=RIDGE)
            Receipt_F.pack(side=BOTTOM)

            MenuFrame = Frame(root, bd=10, bg="light grey", relief=RIDGE)
            MenuFrame.pack(side=LEFT)

            Cost_F = Frame(MenuFrame, bg='SlateGray4', bd=4)
            Cost_F.pack(side=BOTTOM)

            Food_Frame_1 = Frame(MenuFrame, bg='light grey', bd=10)
            Food_Frame_1.pack(side=TOP)

            Food_Frame_1 = Frame(MenuFrame, bg='light grey', bd=10, relief=RIDGE)
            Food_Frame_1.pack(side=LEFT)

            Food_Frame_2 = Frame(MenuFrame, bg='light grey', bd=10, relief=RIDGE)
            Food_Frame_2.pack(side=LEFT)
            # ---------------------------------varaibles------------------------------------------------------------------
            var1 = IntVar()
            var2 = IntVar()
            var3 = IntVar()
            var4 = IntVar()
            var5 = IntVar()
            var6 = IntVar()
            var7 = IntVar()
            var8 = IntVar()
            var9 = IntVar()
            var10 = IntVar()
            var11 = IntVar()
            var12 = IntVar()
            var13 = IntVar()
            var14 = IntVar()
            var15 = IntVar()
            var16 = IntVar()

            # variableList = {"Egg_Fried_Rice":IntVar(),"Chicken_Manchurian":IntVar(),"Chicken_Biryani":IntVar(),"Soup":IntVar(),
            #                 "Club_sandwitch":IntVar(),"Platter":IntVar(),"shawarma":IntVar(),"Fruit_Chat":IntVar(),"Coke":IntVar(),"Sprite":IntVar(),
            #                 "Mango_Shake":IntVar(),"Banana_shake":IntVar(),"Orange_Juice":IntVar(),"Green_Tea":IntVar(),"Tea":IntVar(),"Coffee":IntVar()}

            dateoforder = StringVar()
            Receipt_Ref = StringVar()
            paidTax = StringVar()
            SubTotal = StringVar()
            TotalCost = StringVar()
            CostofFooditems = StringVar()
            CostofDrinks = StringVar()
            ServiceCharges = StringVar()

            text_input = StringVar()
            operator = ""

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

            E_Egg_Fried_Rice.set("0")
            E_Chicken_Manchurian.set("0")
            E_Chicken_Biryani.set("0")
            E_Soup.set("0")
            E_Club_sandwitch.set("0")
            E_Platter.set("0")
            E_shawarma.set("0")
            E_Fruit_chat.set("0")

            E_Coke.set("0")
            E_Sprite.set("0")
            E_Mango_Shake.set("0")
            E_Banana_shake.set("0")
            E_Orange_Juice.set("0")
            E_Green_tea.set("0")
            E_Tea.set("0")
            E_Coffee.set("0")

            dateoforder.set(time.strftime("%d/%m/%y"))



            def iExist():
                iExit = tkinter.messagebox.askyesno("Exit Restuarant System", "Confirm if you want to Exit")
                if iExit > 0:
                    root.destroy()
                    return

            def reset():
                paidTax.set("")
                SubTotal.set("")
                TotalCost.set("")
                CostofFooditems.set("")
                CostofDrinks.set("")
                ServiceCharges.set("")
                txt_Receipt.delete("1.0", END)

                E_Egg_Fried_Rice.set("0")
                E_Chicken_Manchurian.set("0")
                E_Chicken_Biryani.set("0")
                E_Soup.set("0")
                E_Club_sandwitch.set("0")
                E_Platter.set("0")
                E_shawarma.set("0")
                E_Fruit_chat.set("0")

                E_Coke.set("0")
                E_Sprite.set("0")
                E_Mango_Shake.set("0")
                E_Banana_shake.set("0")
                E_Orange_Juice.set("0")
                E_Green_tea.set("0")
                E_Tea.set("0")
                E_Coffee.set("0")

                var1.set(0)
                var2.set(0)
                var3.set(0)
                var4.set(0)
                var5.set(0)
                var6.set(0)
                var7.set(0)
                var8.set(0)
                var9.set(0)
                var10.set(0)
                var11.set(0)
                var12.set(0)
                var13.set(0)
                var14.set(0)
                var15.set(0)
                var16.set(0)

                txt_Egg_Fried_Rice.configure(state=DISABLED)
                txt_Chicken_Manchurian.configure(state=DISABLED)
                txt_Chicken_Biryani.configure(state=DISABLED)
                txt_Soup.configure(state=DISABLED)
                txt_Club_sandwitch.configure(state=DISABLED)
                txt_Platter.configure(state=DISABLED)
                txt_Shawarma.configure(state=DISABLED)
                txt_Fruit_chat.configure(state=DISABLED)
                txt_Coke.configure(state=DISABLED)
                txt_Sprite.configure(state=DISABLED)
                txt_Mango_Shake.configure(state=DISABLED)
                txt_Banana_Shake.configure(state=DISABLED)
                txt_Orange_Juice.configure(state=DISABLED)
                txt_Green_tea.configure(state=DISABLED)
                txt_Tea.configure(state=DISABLED)
                txt_Coffee.configure(state=DISABLED)

            def costitem():
                item1 = float(E_Egg_Fried_Rice.get())
                item2 = float(E_Chicken_Manchurian.get())
                item3 = float(E_Chicken_Biryani.get())
                item4 = float(E_Soup.get())
                item5 = float(E_Club_sandwitch.get())
                item6 = float(E_Platter.get())
                item7 = float(E_shawarma.get())
                item8 = float(E_Fruit_chat.get())

                item9 = float(E_Coke.get())
                item10 = float(E_Sprite.get())
                item11 = float(E_Mango_Shake.get())
                item12 = float(E_Banana_shake.get())
                item13 = float(E_Orange_Juice.get())
                item14 = float(E_Green_tea.get())
                item15 = float(E_Tea.get())
                item16 = float(E_Coffee.get())

                priceofFooditems = (item1 * 150) + (item2 * 200) + (item3 * 120) + (item4 * 100) + (item5 * 150) + (
                            item6 * 200) + (item7 * 80) + (item8 * 100)
                priceofDrinks = (item9 * 50) + (item10 * 50) + (item11 * 100) + (item12 * 100) + (item13 * 100) + (
                            item14 * 40) + (item15 * 30) + (item16 * 90)



                FooditemsPrice = "RS" + " " + str('%.2f' % (priceofFooditems))
                DrinkPrice = "RS" + " " + str('%.2f' % (priceofDrinks))
                CostofFooditems.set(FooditemsPrice)
                CostofDrinks.set(DrinkPrice)
                SC = "RS" + " " + str('%.2f' % (10))
                ServiceCharges.set(SC)
                SubTotalItems = "RS" + " " + str('%.2f' % (priceofFooditems + priceofDrinks + 10))
                SubTotal.set(SubTotalItems)
                Tax = "RS" + " " + str("%.2f" % (((priceofFooditems + priceofDrinks) * 16) / 100))
                paidTax.set(Tax)
                TT = (((priceofFooditems + priceofDrinks) * 16) / 100)
                # TC = "RS" + " " + str('%.2f' % (priceofFooditems + priceofDrinks + 10 + TT))
                TC = '%.2f' % (priceofFooditems + priceofDrinks + 10 + TT)
                TotalCost.set(TC)

            def chkEggFriedRice():
                if var1.get() == 1:
                    txt_Egg_Fried_Rice.configure(state=NORMAL)
                    txt_Egg_Fried_Rice.delete(0, END)
                    txt_Egg_Fried_Rice.focus()


                elif var1.get() == 0:
                    txt_Egg_Fried_Rice.configure(state=DISABLED)
                    E_Egg_Fried_Rice.set("0")

            def chkChickenManchurian():
                if var2.get() == 1:
                    txt_Chicken_Manchurian.configure(state=NORMAL)
                    txt_Chicken_Manchurian.delete(0, END)
                    txt_Chicken_Manchurian.focus()
                elif var2.get() == 0:
                    txt_Chicken_Manchurian.configure(state=DISABLED)
                    E_Chicken_Manchurian.set("0")

            def chkChickenBiryani():
                if var3.get() == 1:
                    txt_Chicken_Biryani.configure(state=NORMAL)
                    txt_Chicken_Biryani.delete(0, END)
                    txt_Chicken_Biryani.focus()
                elif var3.get() == 0:
                    txt_Chicken_Biryani.configure(state=DISABLED)
                    E_Chicken_Biryani.set("0")

            def chkSoup():
                if var4.get() == 1:
                    txt_Soup.configure(state=NORMAL)
                    txt_Soup.delete(0, END)
                    txt_Soup.focus()
                elif var4.get() == 0:
                    txt_Soup.configure(state=DISABLED)
                    E_Soup.set("0")

            def chkClunSandwitch():
                if var5.get() == 1:
                    txt_Club_sandwitch.configure(state=NORMAL)
                    txt_Club_sandwitch.delete(0, END)
                    txt_Club_sandwitch.focus()
                elif var5.get() == 0:
                    txt_Club_sandwitch.configure(state=DISABLED)
                    E_Club_sandwitch.set("0")

            def chkPlatter():
                if var6.get() == 1:
                    txt_Platter.configure(state=NORMAL)
                    txt_Platter.delete(0, END)
                    txt_Platter.focus()
                elif var6.get() == 0:
                    txt_Platter.configure(state=DISABLED)
                    E_Platter.set("0")

            def chkShawarma():
                if var7.get() == 1:
                    txt_Shawarma.configure(state=NORMAL)
                    txt_Shawarma.delete(0, END)
                    txt_Shawarma.focus()
                elif var7.get() == 0:
                    txt_Shawarma.configure(state=DISABLED)
                    E_shawarma.set("0")

            def chkFruitchat():
                if var8.get() == 1:
                    txt_Fruit_chat.configure(state=NORMAL)
                    txt_Fruit_chat.delete(0, END)
                    txt_Fruit_chat.focus()
                elif var8.get() == 0:
                    txt_Fruit_chat.configure(state=DISABLED)
                    E_Fruit_chat.set("0")

            def chkCoke():
                if var9.get() == 1:
                    txt_Coke.configure(state=NORMAL)
                    txt_Coke.delete(0, END)
                    txt_Coke.focus()
                elif var9.get() == 0:
                    txt_Coke.configure(state=DISABLED)
                    E_Coke.set("0")

            def chkSprite():
                if var10.get() == 1:
                    txt_Sprite.configure(state=NORMAL)
                    txt_Sprite.delete(0, END)
                    txt_Sprite.focus()
                elif var10.get() == 0:
                    txt_Sprite.configure(state=DISABLED)
                    E_Sprite.set("0")

            def chkMangoShake():
                if var11.get() == 1:
                    txt_Mango_Shake.configure(state=NORMAL)
                    txt_Mango_Shake.delete(0, END)
                    txt_Mango_Shake.focus()

                elif var11.get() == 0:
                    txt_Mango_Shake.configure(state=DISABLED)
                    E_Mango_Shake.set("0")

            def chkBanaShake():
                if var12.get() == 1:
                    txt_Banana_Shake.configure(state=NORMAL)
                    txt_Banana_Shake.delete(0, END)
                    txt_Banana_Shake.focus()
                elif var13.get() == 0:
                    txt_Banana_Shake.configure(state=DISABLED)
                    E_Banana_shake.set("0")

            def chkOrangeJuice():
                if var13.get() == 1:
                    txt_Orange_Juice.configure(state=NORMAL)
                    txt_Orange_Juice.delete(0, END)
                    txt_Orange_Juice.focus()
                elif var13.get() == 0:
                    txt_Orange_Juice.configure(state=DISABLED)
                    E_Orange_Juice.set("0")

            def chkGreentea():
                if var14.get() == 1:
                    txt_Green_tea.configure(state=NORMAL)
                    txt_Green_tea.delete(0, END)
                    txt_Green_tea.focus()
                elif var14.get() == 0:
                    txt_Green_tea.configure(state=DISABLED)
                    E_Green_tea.set("0")

            def chkTea():
                if var15.get() == 1:
                    txt_Tea.configure(state=NORMAL)
                    txt_Tea.delete(0, END)
                    txt_Tea.focus()
                elif var15.get() == 0:
                    txt_Tea.configure(state=DISABLED)
                    E_Tea.set("0")

            def chkCoffee():
                if var16.get() == 1:
                    txt_Coffee.configure(state=NORMAL)
                    txt_Coffee.delete(0, END)
                    txt_Coffee.focus()
                elif var16.get() == 0:
                    txt_Coffee.configure(state=DISABLED)
                    E_Coffee.set("0")

            def Receipt():
                txt_Receipt.delete("1.0", END)
                x = random.randint(12100, 90013)
                bill_no = str(x)
                Receipt_Ref.set(bill_no)

                txt_Receipt.insert(END, "Bill No:\t" + Receipt_Ref.get() + "\t" + "Date: " + dateoforder.get() + "\n")
                txt_Receipt.insert(END, "Items\t\t" + "Quantity " + "\t\tCost of per item\n")
                if var1.get() == 1:
                    txt_Receipt.insert(END, "Egg Fried Rice:\t\t" + E_Egg_Fried_Rice.get() + "\t\t150" + "\n")

                if var2.get() == 1:
                    txt_Receipt.insert(END, "Chicken Manchurian:\t\t" + E_Chicken_Manchurian.get() + "\t\t200" + "\n")
                if var3.get() == 1:
                    txt_Receipt.insert(END, "Chicken Biryani:\t\t" + E_Chicken_Biryani.get() + "\t\t120" + "\n")
                if var4.get() == 1:
                    txt_Receipt.insert(END, "Soup:\t\t" + E_Soup.get() + "\t\t100" + "\n")
                if var5.get() == 1:
                    txt_Receipt.insert(END, "Club Sandwitch:\t\t" + E_Club_sandwitch.get() + "\t\t150" + "\n")
                if var6.get() == 1:
                    txt_Receipt.insert(END, "platter:\t\t" + E_Platter.get() + "\t\t200" + "\n")
                if var7.get() == 1:
                    txt_Receipt.insert(END, "Shawarma:\t\t" + E_shawarma.get() + "\t\t80" + "\n")
                if var8.get() == 1:
                    txt_Receipt.insert(END, "Fruit chat:\t\t" + E_Fruit_chat.get() + "\t\t100" + "\n")
                if var9.get() == 1:
                    txt_Receipt.insert(END, "Coke:\t\t" + E_Coke.get() + "\t\t50" + "\n")
                if var10.get() == 1:
                    txt_Receipt.insert(END, "Sprite:\t\t" + E_Sprite.get() + "\t\t50" + "\n")
                if var11.get() == 1:
                    txt_Receipt.insert(END, "Mango Shake:\t\t" + E_Mango_Shake.get() + "\t\t100" + "\n")
                if var12.get() == 1:
                    txt_Receipt.insert(END, "Banana Shake:\t\t" + E_Banana_shake.get() + "\t\t100" + "\n")
                if var13.get() == 1:
                    txt_Receipt.insert(END, "Orange Juice:\t\t" + E_Orange_Juice.get() + "\t\t100" + "\n")
                if var14.get() == 1:
                    txt_Receipt.insert(END, "Green Tea:\t\t" + E_Green_tea.get() + "\t\t40" + "\n")
                if var15.get() == 1:
                    txt_Receipt.insert(END, "Tea:\t\t" + E_Tea.get() + "\t\t30" + "\n")
                if var16.get() == 1:
                    txt_Receipt.insert(END, "Coffee:\t\t" + E_Coffee.get() + "\t\t90" + "\n")
                txt_Receipt.insert(END, "Cost of drinks =\t\t" + CostofDrinks.get() + "\n")
                txt_Receipt.insert(END, "Cost of food =\t\t" + CostofFooditems.get() + "\n")
                txt_Receipt.insert(END, "Service Charges =\t\t" + ServiceCharges.get() + "\n")
                txt_Receipt.insert(END, "Paid tax =\t\t" + paidTax.get() + "\n")
                txt_Receipt.insert(END, "Sub Total =\t\t" + SubTotal.get() + "\n")
                txt_Receipt.insert(END, "Total Cost =\t\t" + TotalCost.get() + "\n")

                insertitem(Receipt_Ref.get(),E_Egg_Fried_Rice.get(),E_Chicken_Manchurian.get(),E_Chicken_Biryani.get(),E_Club_sandwitch.get(),
                           E_Soup.get(),E_Platter.get(),E_shawarma.get(),E_Fruit_chat.get(),E_Coke.get(),E_Sprite.get(),E_Mango_Shake.get(),
                           E_Banana_shake.get(),E_Orange_Juice.get(),E_Green_tea.get(),E_Tea.get(),E_Coffee.get())

            # ----------------------------------------Food items Frame 1----------------------------------------------------------------
            self.Egg_Fried_Rice = Checkbutton(Food_Frame_1, text="Egg Fried Rice\t", variable=var1, onvalue=1, offvalue=0,
                                         font=('arial', 18, 'bold')
                                         , bg='light grey', command=chkEggFriedRice).grid(row=0, sticky=W)
            self.Chicken_Manchurian = Checkbutton(Food_Frame_1, text="Chicken Manchurian\t", variable=var2, onvalue=1,
                                             offvalue=0, font=('arial', 18, 'bold')
                                             , bg='light grey', command=chkChickenManchurian).grid(row=1, sticky=W)
            self.Chicken_Biryani = Checkbutton(Food_Frame_1, text="Chicken Biryani", variable=var3, onvalue=1, offvalue=0,
                                          font=('arial', 18, 'bold')
                                          , bg='light grey', command=chkChickenBiryani).grid(row=2, sticky=W)
            self.Soup = Checkbutton(Food_Frame_1, text="Soup", variable=var4, onvalue=1, offvalue=0,
                               font=('arial', 18, 'bold')
                               , bg='light grey', command=chkSoup).grid(row=3, sticky=W)
            self.Club_sandwitch = Checkbutton(Food_Frame_1, text="Club sandwitch", variable=var5, onvalue=1, offvalue=0,
                                         font=('arial', 18, 'bold')
                                         , bg='light grey', command=chkClunSandwitch).grid(row=4, sticky=W)
            self.Platter = Checkbutton(Food_Frame_1, text="Platter", variable=var6, onvalue=1, offvalue=0,
                                  font=('arial', 18, 'bold')
                                  , bg='light grey', command=chkPlatter).grid(row=5, sticky=W)
            self.Shawarma = Checkbutton(Food_Frame_1, text="Shawarma", variable=var7, onvalue=1, offvalue=0,
                                   font=('arial', 18, 'bold')
                                   , bg='light grey', command=chkShawarma).grid(row=6, sticky=W)
            self.Fruit_chat = Checkbutton(Food_Frame_1, text="Fruit chat", variable=var8, onvalue=1, offvalue=0,
                                     font=('arial', 18, 'bold')
                                     , bg='light grey', command=chkFruitchat).grid(row=7, sticky=W)

            # -----------------------------------------------Food item Frame 2-----------------------------------------------------
            self.Coke = Checkbutton(Food_Frame_2, text="Coke\t\t      ", variable=var9, onvalue=1, offvalue=0,
                               font=('arial', 18, 'bold')
                               , bg='light grey', command=chkCoke).grid(row=0, sticky=W)
            self.Sprite = Checkbutton(Food_Frame_2, text="Sprite", variable=var10, onvalue=1, offvalue=0,
                                 font=('arial', 18, 'bold')
                                 , bg='light grey', command=chkSprite).grid(row=1, sticky=W)
            self.Mango_Shake = Checkbutton(Food_Frame_2, text="Mango Shake", variable=var11, onvalue=1, offvalue=0,
                                      font=('arial', 18, 'bold')
                                      , bg='light grey', command=chkMangoShake).grid(row=2, sticky=W)
            self.Banana_Shake = Checkbutton(Food_Frame_2, text="Banana Shake", variable=var12, onvalue=1, offvalue=0,
                                       font=('arial', 18, 'bold')
                                       , bg='light grey', command=chkBanaShake).grid(row=3, sticky=W)
            self.Orange_Juice = Checkbutton(Food_Frame_2, text="Orange Juice", variable=var13, onvalue=1, offvalue=0,
                                       font=('arial', 18, 'bold')
                                       , bg='light grey', command=chkOrangeJuice).grid(row=4, sticky=W)
            self.Green_Tea = Checkbutton(Food_Frame_2, text="Green Tea", variable=var14, onvalue=1, offvalue=0,
                                    font=('arial', 18, 'bold')
                                    , bg='light grey', command=chkGreentea).grid(row=5, sticky=W)
            self.Tea = Checkbutton(Food_Frame_2, text="Tea", variable=var15, onvalue=1, offvalue=0,
                              font=('arial', 18, 'bold')
                              , bg='light grey', command=chkTea).grid(row=6, sticky=W)
            self.Coffee = Checkbutton(Food_Frame_2, text="Coffee", variable=var16, onvalue=1, offvalue=0,
                                 font=('arial', 18, 'bold')
                                 , bg='light grey', command=chkCoffee).grid(row=7, sticky=W)
            # ---------------------------------entry box for Frame 1----------------------------------------------------------------------------

            txt_Egg_Fried_Rice = Entry(Food_Frame_1, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT,
                                       state=DISABLED, textvariable=E_Egg_Fried_Rice)
            txt_Egg_Fried_Rice.grid(row=0, column=1)
            txt_Chicken_Manchurian = Entry(Food_Frame_1, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT,
                                           state=DISABLED, textvariable=E_Chicken_Manchurian)
            txt_Chicken_Manchurian.grid(row=1, column=1)
            txt_Chicken_Biryani = Entry(Food_Frame_1, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT,
                                        state=DISABLED, textvariable=E_Chicken_Biryani)
            txt_Chicken_Biryani.grid(row=2, column=1)
            txt_Soup = Entry(Food_Frame_1, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT, state=DISABLED,
                             textvariable=E_Soup)
            txt_Soup.grid(row=3, column=1)
            txt_Club_sandwitch = Entry(Food_Frame_1, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT,
                                       state=DISABLED, textvariable=E_Club_sandwitch)
            txt_Club_sandwitch.grid(row=4, column=1)
            txt_Platter = Entry(Food_Frame_1, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT, state=DISABLED,
                                textvariable=E_Platter)
            txt_Platter.grid(row=5, column=1)
            txt_Shawarma = Entry(Food_Frame_1, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT, state=DISABLED,
                                 textvariable=E_shawarma)
            txt_Shawarma.grid(row=6, column=1)
            txt_Fruit_chat = Entry(Food_Frame_1, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT,
                                   state=DISABLED, textvariable=E_Fruit_chat)
            txt_Fruit_chat.grid(row=7, column=1)
            # ---------------------------------entry box for Food items Frame 2----------------------------------------------------------------

            txt_Coke = Entry(Food_Frame_2, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT, state=DISABLED,
                             textvariable=E_Coke)
            txt_Coke.grid(row=0, column=1)
            txt_Sprite = Entry(Food_Frame_2, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT, state=DISABLED,
                               textvariable=E_Sprite)
            txt_Sprite.grid(row=1, column=1)
            txt_Mango_Shake = Entry(Food_Frame_2, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT,
                                    state=DISABLED, textvariable=E_Mango_Shake)
            txt_Mango_Shake.grid(row=2, column=1)
            txt_Banana_Shake = Entry(Food_Frame_2, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT,
                                     state=DISABLED, textvariable=E_Banana_shake)
            txt_Banana_Shake.grid(row=3, column=1)
            txt_Orange_Juice = Entry(Food_Frame_2, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT,
                                     state=DISABLED, textvariable=E_Orange_Juice)
            txt_Orange_Juice.grid(row=4, column=1)
            txt_Green_tea = Entry(Food_Frame_2, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT, state=DISABLED,
                                  textvariable=E_Green_tea)
            txt_Green_tea.grid(row=5, column=1)
            txt_Tea = Entry(Food_Frame_2, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT, state=DISABLED,
                            textvariable=E_Tea)
            txt_Tea.grid(row=6, column=1)
            txt_Coffee = Entry(Food_Frame_2, font=('arial', 16, 'bold'), bd=8, width=6, justify=LEFT, state=DISABLED,
                               textvariable=E_Coffee)
            txt_Coffee.grid(row=7, column=1)

            # ----------------------------------Total cost------------------------------------------------------------
            lblcostofFooditems = Label(Cost_F, font=('arial', 14, 'bold'), text="Cost of Food", bd=7, bg='SlateGray4',
                                       fg='Black')
            lblcostofFooditems.grid(row=0, column=0, sticky=W)
            txtcostofFooditems = Entry(Cost_F, bg="white", bd=7, font=('arial', 14, 'bold'),
                                       textvariable=CostofFooditems, insertwidth=2, justify=RIGHT)
            txtcostofFooditems.grid(row=0, column=1)

            lblcostofDrinks = Label(Cost_F, font=('arial', 14, 'bold'), text="Cost of Drinks", bd=7, bg='SlateGray4',
                                    fg='Black')
            lblcostofDrinks.grid(row=1, column=0, sticky=W)
            txtcostofDrinks = Entry(Cost_F, bg="white", bd=7, font=('arial', 14, 'bold'), textvariable=CostofDrinks,
                                    insertwidth=2, justify=RIGHT)
            txtcostofDrinks.grid(row=1, column=1)

            lblserviceCharges = Label(Cost_F, font=('arial', 14, 'bold'), text="Service Charges", bd=7, bg='SlateGray4',
                                      fg='Black')
            lblserviceCharges.grid(row=2, column=0, sticky=W)
            txtserviceCharges = Entry(Cost_F, bg="white", bd=7, font=('arial', 14, 'bold'), textvariable=ServiceCharges,
                                      insertwidth=2, justify=RIGHT)
            txtserviceCharges.grid(row=2, column=1)

            # ----------------------------------Payment information------------------------------------------------------------
            lblpaidtax = Label(Cost_F, font=('arial', 14, 'bold'), text="\tpaid Tax", bd=7, bg='SlateGray4', fg='Black')
            lblpaidtax.grid(row=0, column=2, sticky=W)
            txtpaidtax = Entry(Cost_F, bg="white", bd=7, font=('arial', 14, 'bold'), textvariable=paidTax,
                               insertwidth=2, justify=RIGHT)
            txtpaidtax.grid(row=0, column=3)

            lblsubtotal = Label(Cost_F, font=('arial', 14, 'bold'), text="\tSub Total", bd=7, bg='SlateGray4',
                                fg='Black')
            lblsubtotal.grid(row=1, column=2, sticky=W)
            txtsubtotal = Entry(Cost_F, bg="white", bd=7, font=('arial', 14, 'bold'), textvariable=SubTotal,
                                insertwidth=2, justify=RIGHT)
            txtsubtotal.grid(row=1, column=3)

            lbltotalcost = Label(Cost_F, font=('arial', 14, 'bold'), text="\tTotal Cost", bd=7, bg='SlateGray4',
                                 fg='Black')
            lbltotalcost.grid(row=2, column=2, sticky=W)
            txttotalcost = Entry(Cost_F, bg="white", bd=7, font=('arial', 14, 'bold'), textvariable=TotalCost,
                                 insertwidth=2, justify=RIGHT)
            txttotalcost.grid(row=2, column=3)

            # -----------------------------------Receipt----------------------------------------------------------
            txt_Receipt = Text(Receipt_F, width=46, height=20, bg="white", bd=4, font=('arial', 12, 'bold'))
            txt_Receipt.grid(row=0, column=0)

            # ----------------------------------Buttons------------------------------------------------------------
            self.button_total = Button(Buttons_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                  , text="Total", bg="light grey", command=costitem).grid(row=0, column=0)
            self.button_Receipt = Button(Buttons_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                    , text="Receipt", bg="light grey", command=lambda: [Receipt(),addbill(Receipt_Ref.get(),
                                                                dateoforder.get(),TotalCost.get(),txt_Receipt.get("0.1",END))]).grid(

                row=0, column=1)
            self.button_Reset = Button(Buttons_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                  , text="Reset", bg="light grey", command=reset).grid(row=0, column=2)
            self.button_Exit = Button(Buttons_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                 , text="Exit", bg="light grey", command=iExist).grid(row=0, column=3)


            # ---------------------------------Calculator Display--------------------------------------------------------------

            def btn_Click(numbers):
                global operator
                operator = operator + str(numbers)
                text_input.set(operator)

            def btn_Clear():
                global operator
                operator = ""
                text_input.set("")

            def btn_Equals():
                global operator
                sumup = str(eval(operator))
                text_input.set(sumup)
                operator = ""

            txtdisplay = Entry(Cal_F, width=45, bg="white", bd=4, font=('arial', 12, 'bold'), justify=RIGHT,
                               textvariable=text_input)
            txtdisplay.grid(row=0, column=0, columnspan=4, pady=1)
            txtdisplay.insert(0, "0")
            # ---------------------------------Buttons Calculator-------------------------------------------------------
            self.button_7 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="7", bg="light grey", command=lambda: btn_Click(7)).grid(row=2, column=0)
            self.button_8 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="8", bg="light grey", command=lambda: btn_Click(8)).grid(row=2, column=1)
            self.button_9 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="9", bg="light grey", command=lambda: btn_Click(9)).grid(row=2, column=2)
            self.button_add = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                , text="+", bg="light grey", command=lambda: btn_Click("+")).grid(row=2, column=3)

            # ---------------------------------Buttons Calculator-------------------------------------------------------
            self.button_4 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="4", command=lambda: btn_Click(4)).grid(row=3, column=0)
            self.button_5 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="5", command=lambda: btn_Click(5)).grid(row=3, column=1)
            self.button_6 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="6", command=lambda: btn_Click(6)).grid(row=3, column=2)
            self.button_sub = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                , text="-", bg="light grey", command=lambda: btn_Click("-")).grid(row=3, column=3)
            # ---------------------------------Buttons Calculator-------------------------------------------------------
            self.button_1 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="1", command=lambda: btn_Click(1)).grid(row=4, column=0)
            self.button_2 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="2", command=lambda: btn_Click(2)).grid(row=4, column=1)
            self.button_3 = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                              , text="3", command=lambda: btn_Click(3)).grid(row=4, column=2)
            self.button_multiply = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                     , text="x", bg="light grey", command=lambda: btn_Click("*")).grid(row=4, column=3)
            # ---------------------------------Buttons Calculator-------------------------------------------------------
            self.button_Clear = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                  , text="C", bg="light grey", command=lambda: btn_Clear()).grid(row=5, column=0)
            self.button_zero = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                 , text="0", bg="light grey", command=lambda: btn_Click(0)).grid(row=5, column=1)
            self.button_Equal = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                  , text="=", bg="light grey", command=lambda: btn_Equals()).grid(row=5, column=2)
            self.button_Divide = Button(Cal_F, padx=16, pady=1, bd=7, fg="Black", font=('arial', 16, 'bold'), width=4
                                   , text="/", bg="light grey", command=lambda: btn_Click("/")).grid(row=5, column=3)

        if (u == str("Admin")) and (p == str(54321)):
            tkinter.messagebox.showinfo("Login", "Login Successfully")
            self.master.destroy()

        # -------------------------------------window3-code----------------------------------
            root3 = Tk()
            root3.title("Restuarant Management System")
            root3.state('zoomed')

            frame_tile = Frame(root3, bg="SLate Gray4")
            frame_tile.pack(side=TOP, fill=X)

            frame_upper = Frame(root3, bg="ghost white", bd=10, relief=RIDGE)
            frame_upper.pack(side=TOP, fill=BOTH, expand=1)

            frame_left_inUpper = Frame(frame_upper, bg="SLate Gray4", bd=10, relief=RIDGE)
            frame_left_inUpper.pack(side=LEFT, fill=Y, padx=20, pady=20)

            frame_right_inUpper = Frame(frame_upper, bg="SLate Gray4", bd=10, relief=RIDGE)
            frame_right_inUpper.pack(side=LEFT, fill=BOTH, expand=1, padx=20, pady=20)

            frame_bottom_inRight = Frame(frame_right_inUpper, bg="SLate Gray4")
            frame_bottom_inRight.pack(side=BOTTOM)

            def iExist():
                iExit = tkinter.messagebox.askyesno("Exit", "Confirm if you want to Exit")
                if iExit > 0:
                    root3.destroy()
                    return

            def reset():
                text_ViewRecords.delete("1.0", END)

            lbl_title = Label(frame_tile, font=('arial', 30, 'bold'),
                              text="Restaurant Management System\n Admin Access", bd=10, relief=RIDGE,
                              bg='ghost white', fg='Slate Gray4', justify=CENTER, width=40)
            lbl_title.pack(side=TOP, padx=10, pady=10)

            lbl_searchBill = Label(frame_bottom_inRight, text="Enter bill no. to Search: ", font=('arial', 14, 'bold'),
                                   bg="SLate Gray4", fg="ghost white")
            lbl_searchBill.pack(side=LEFT, padx=20, pady=20)

            entry_searchBILL = Entry(frame_bottom_inRight, font=100, width=15)
            entry_searchBILL.pack(side=LEFT, padx=20)

            lbl_delBill = Label(frame_bottom_inRight, text="Enter bill no. to DELETE: ", font=('arial', 14, 'bold'),
                                   bg="SLate Gray4", fg="ghost white")
            lbl_delBill.pack(side=LEFT, padx=20, pady=20)

            entry_delBILL = Entry(frame_bottom_inRight, font=100, width=15)
            entry_delBILL.pack(side=LEFT, padx=20)

            button_view_Data = Button(frame_left_inUpper, text="View Data", bd=7, fg="Black",
                                      font=('arial', 16, 'bold'), width=20,
                                      command=lambda: [
                                          text_ViewRecords.delete('1.0', 'end'),
                                          text_ViewRecords.insert("1.0", createStringforbill())
                                      ])
            button_view_Data.pack(padx=20, pady=10)


            button_addstock = Button(frame_left_inUpper, text="Add stock", bd=7, fg="Black", font=('arial', 16, 'bold'),
                                  width=20, command=lambda : obj1.stockWindow())
            button_addstock.pack(padx=20, pady=10)

            button_DataAnalysisWindow = Button(frame_left_inUpper, text="Data Analysis Window", bd=7, fg="Black", font=('arial', 16, 'bold'),
                                     width=20, command = lambda :[object.DSA_window()])
            button_DataAnalysisWindow.pack(padx=20, pady=10)

            button_Search = Button(frame_left_inUpper, text="Search", bd=7, fg="Black", font=('arial', 16, 'bold'),
                                   width=20, command=lambda: [
                    text_ViewRecords.delete('1.0', 'end'),
                    text_ViewRecords.insert('end', createsearchstring(entry_searchBILL.get())),
                    tkinter.messagebox.showinfo("Search", "Record Searched")

                ])
            button_Search.pack(padx=20, pady=10)

            # button_Deletealldata = Button(frame_left_inUpper, text="Delete All Data", bd=7, fg="Black",
            #                               font=('arial', 16, 'bold'), width=20, command=lambda: [
            #         tkinter.messagebox.askyesno("Delete All data", "Confirm if you want to Delete"),
            #         deletealldata(), text_ViewRecords.delete('0.1', 'end'),
            #         tkinter.messagebox.showinfo("DELETE", "Record Deleted Successfully")
            #     ])
            # button_Deletealldata.pack(padx=20, pady=10)

            button_Deletespecificdata = Button(frame_left_inUpper, text="Delete Specific Bill", bd=7, fg="Black",
                                          font=('arial', 16, 'bold'), width=20, command=lambda: [
                    tkinter.messagebox.askyesno("Delete All data", "Confirm if you want to Delete"),
                    deletespecificdata(entry_delBILL.get()),
                    tkinter.messagebox.showinfo("DELETE", "Record Deleted Successfully")
                ])
            button_Deletespecificdata.pack(padx=20, pady=10)

            button_Reset = Button(frame_left_inUpper, text="Reset", bd=7, fg="Black", font=('arial', 16, 'bold'),
                                  width=20, command=reset)
            button_Reset.pack(padx=20, pady=10)

            button_Exit = Button(frame_left_inUpper, text="Exit", bd=7, fg="Black", font=('arial', 16, 'bold'),
                                 width=20, command=iExist)
            button_Exit.pack(padx=20, pady=10)

            scrollbar = Scrollbar(frame_right_inUpper, orient=VERTICAL)
            scrollbar.pack(side=RIGHT, fill=Y)
            text_ViewRecords = Text(frame_right_inUpper, yscrollcommand=scrollbar.set)
            text_ViewRecords.pack(side=TOP, fill=BOTH, expand=1, padx=10, pady=10)
            scrollbar.configure(command=text_ViewRecords.yview)



            def createStringforbill():
                allreceived = getdata()
                value = ""
                for eachrecord in allreceived:
                    for eachvalue in eachrecord:
                        value = value + str(eachvalue) + "==============================\n"
                return value

            def createsearchstring(var1):
                allreceived = searchdata(str(var1))
                value = ""
                for eachrecord in allreceived:
                    for eachvalue in eachrecord:
                        value = value + str(eachvalue) + "==============================\n"
                return value


        elif (u != str("worker")) and (p != str(12345)):
            tkinter.messagebox.askyesno("Login Systems", "Too Bad, invalid login detail")
            self.Username.set("")
            self.Password.set("")
            self.txtUsername.focus()


    def Reset(self):
        self.Username.set("")
        self.Password.set("")
        self.txtUsername.focus()

    def iExit(self):
        self.iExit = tkinter.messagebox.askyesno("Login Systems", "Confirm you want to exit")
        if self.iExit > 0:
            self.master.destroy()



root = Tk()
obj = Window1(root)
obj1 = stock()
root.mainloop()
