import cx_Oracle

# con = cx_Oracle.connect("hr","hr","127.0.0.1:1521/orcl")
# cur = con.cursor()
# sql = "SELECT * FROM rmsbill"
# cur.execute(sql)
# x = cur.fetchall()
# print(x)
# con.commit()
# con.close()

# # -------------------------------------------------------
def addbill(bill_no, date,totalcost,billtext):
    con = cx_Oracle.connect("hr", "hr", "127.0.0.1:1521/orcl")
    cur = con.cursor()
    sql = "INSERT INTO rmsbill(bill_no,date_field,totalcost,bill_text)" \
          "VALUES(" + str(bill_no) + " , TO_DATE('"+str(date)+"','DD-MM-YYYY'),'" + str(totalcost) + "', '" + str(billtext) + "')"
    cur.execute(sql)
    con.commit()
    con.close()

def getdata():
    con = cx_Oracle.connect("hr", "hr", "127.0.0.1:1521/orcl")
    cur = con.cursor()
    sql = """SELECT bill_text FROM rmsbill"""
    cur.execute(sql)
    x = cur.fetchall()
    con.commit()
    con.close()
    return x

def searchdata(billno):
    con = cx_Oracle.connect("hr", "hr", "127.0.0.1:1521/orcl")
    cur = con.cursor()
    sql = "SELECT bill_text FROM rmsbill WHERE bill_no="+billno
    cur.execute(sql)
    data = cur.fetchall()
    con.commit()
    con.close()
    return data


def deletealldata():
    con = cx_Oracle.connect("hr", "hr", "127.0.0.1:1521/orcl")
    cur = con.cursor()
    sql = """DELETE FROM rmsbill"""
    cur.execute(sql)
    con.commit()
    con.close()

def deletespecificdata(billno):
    con = cx_Oracle.connect("hr", "hr", "127.0.0.1:1521/orcl")
    cur = con.cursor()
    sql = "DELETE FROM rmsbill WHERE bill_no="+billno
    cur.execute(sql)
    con.commit()
    con.close()

def showsumoftotalcost():
    con = cx_Oracle.connect("hr", "hr", "127.0.0.1:1521/orcl")
    cur = con.cursor()
    value = ""
    sql = "SELECT SUM(totalcost) FROM rmsbill"
    cur.execute(sql)
    x = cur.fetchall()
    for eachvalue in x:
        for y in eachvalue:
            value = value + str(y)
    con.commit()
    con.close()
    return value

def insertitem(bill_no,egg_fried_rice,CHICKEN_MANCHURIAN,CHICKEN_BIRYANI,CLUB_SANDWITCH,SOUP,PLATTER,SHAWARMA,
               FRUIT_CHAT,COKE,SPRITE,MANGO_SHAKE,BANANA_SHAKE,ORANGE_JUICE,GREEN_TEA,TEA,COFFEE):
    con = cx_Oracle.connect("hr", "hr", "127.0.0.1:1521/orcl")
    cur = con.cursor()
    sql = "INSERT INTO rms_item_name(bill_no,egg_fried_rice,CHICKEN_MANCHURIAN,CHICKEN_BIRYANI,CLUB_SANDWITCH,SOUP," \
          "PLATTER,SHAWARMA,FRUIT_CHAT,COKE,SPRITE,MANGO_SHAKE,BANANA_SHAKE,ORANGE_JUICE,GREEN_TEA,TEA,COFFEE)VALUES("+str(bill_no)+","+str(egg_fried_rice)+"" \
    ","+str(CHICKEN_MANCHURIAN)+","+str(CHICKEN_BIRYANI)+","+str(CLUB_SANDWITCH)+","+str(SOUP)+","+str(PLATTER)+","+str(SHAWARMA)+"," \
    ""+str(FRUIT_CHAT)+","+str(COKE)+","+str(SPRITE)+","+str(MANGO_SHAKE)+","+str(BANANA_SHAKE)+","+str(ORANGE_JUICE)+","+str(GREEN_TEA)+"" \
    ","+str(TEA)+","+str(COFFEE)+")"
    cur.execute(sql)
    con.commit()
    con.close()

def join():
    con = cx_Oracle.connect("hr", "hr", "127.0.0.1:1521/orcl")
    cur = con.cursor()
    sql = """SELECT rmsbill.bill_no,rms_item_name.egg_fried_rice,rms_item_name.CHICKEN_MANCHURIAN,rms_item_name.CHICKEN_BIRYANI,
            rms_item_name.CLUB_SANDWITCH,rms_item_name.SOUP,rms_item_name.PLATTER,rms_item_name.SHAWARMA,rms_item_name.FRUIT_CHAT,rms_item_name.COKE,
            rms_item_name.SPRITE,rms_item_name.MANGO_SHAKE,rms_item_name.BANANA_SHAKE,rms_item_name.ORANGE_JUICE,rms_item_name.GREEN_TEA,rms_item_name.TEA,
            rms_item_name.COFFEE FROM rmsbill INNER JOIN rms_item_name ON rmsbill.bill_no = rms_item_name.bill_no"""
    cur.execute(sql)
    x = cur.fetchall()
    con.commit()
    con.close()
    return x

def createjoinString():
    allreceived= join()
    allRecordsString = "Bill no"+"\t"+"Egg Fried Rice"+"\t\t"+"Chicken Manchurian"+"\t\t"+"Chicken Biryani"+"\t\t"+"Club Sandwitch"+"\t\t\t"+"Soup"+"\t\t"+"Platter"+"\t\t"+"Shawarma"+"\t\t"+"Fruit Chat"+"\t\t"+"Coke"+"\t\t"+"Sprite"+"\t\t"+"Mango Shake"+"\t\t"+"Banana Shake"+"\t\t"+"Orange Juice"+"\t\t"+"Grean Tea"+"\t\t"+"Tea"+"\t\t"+"Coffee\n"
    allRecordsString = allRecordsString + "=================================================================================================================================================================================================================================================="
    for eachrecord in allreceived:
        allRecordsString = allRecordsString + "\n"
        for eachvalue in eachrecord:
            allRecordsString = allRecordsString + str(eachvalue)+"\t\t"
    return allRecordsString

# print(createjoinString())