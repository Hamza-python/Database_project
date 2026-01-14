import cx_Oracle
# from stockWindow import *


def showstock():
    con = cx_Oracle.connect("hr","hr","127.0.0.1:1521/orcl")
    cur = con.cursor()
    query = "SELECT * FROM rmsstock"
    cur.execute(query)
    x = cur.fetchall()

    con.commit()
    con.close()
    return x

def adddataintostock(item_availability, item_no):
    con = cx_Oracle.connect("hr","hr","127.0.0.1:1521/orcl")
    cur = con.cursor()
    # query = "INSERT INTO rmsstock(item_availability)VALUES(" + str(item_availability)+ ") where item_no = "+str(item_no)+" "
    query = "UPDATE rmsstock SET item_availability ="+str(item_availability) +"WHERE item_no = "+str(item_no)
    cur.execute(query)
    con.commit()
    con.close()



def createString():
    allreceived= showstock()
    allRecordsString = "Item No"+"\t\t\t"+"Item Name"+"\t\t\t"+"Item Cost"+"\t\t"+"Item Quantity\n"
    allRecordsString = allRecordsString + "===================================================================="
    for eachrecord in allreceived:
        allRecordsString = allRecordsString + "\n"
        for eachvalue in eachrecord:
            allRecordsString = allRecordsString + str(eachvalue)+"\t\t\t"
    return allRecordsString


# adddataintostock(3,1)
# print(showstock())