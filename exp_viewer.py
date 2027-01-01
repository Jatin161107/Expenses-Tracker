import csv
import pandas as pd
import glob
from exp_insert import get_date

def view_option():
    while True:
        try:
            option_viewer=int(input("ENTER BASIS: "))
            if option_viewer in[1,2,3,4,5]:
                return option_viewer
            else:
                print("INVALID OPTION!")
        except Exception:
            print("INVALID INPUT")



def view_type():
    try:
        while True:

              while True:
                viewer=input("ENTER EXPENSE TYPE: ").upper().strip()
                wrong="!@#$%^&*()_-+`~=0123456789.,<>?/{[}]\\|\'\";:"
                Q=[]
                if viewer != "":
                    break
                for i in viewer:
                    if i in wrong:
                        Q.append(True)
                if not Q:
                    return viewer
                else:
                    continue
              with open(viewer+".csv","r") as file:
                 reader=csv.DictReader(file)
                 reader=list(reader)
                 #PRINTS ALL LINE OF THE TYPE
                 for i in reader:
                      print(f"{i["DATE"]},{i["TYPE"]},{i["TITLE"]},{i["PAYMENT METHOD"]},{i["AMOUNT"]}")
              break
    except ValueError:
              print("Invalid input")


def view_date():
    #ASKS FOR DATE TO CHECK CERTAIN DATA
    date=get_date()
    #GLOB READS ALL CSV AS FILES
    files=glob.glob("*.csv")
    z=[]
    #AN EMPTY DATAFRAME THAT WILL RECORD ALL ENTRY OF THE DATE
    result=pd.DataFrame(columns=["DATE","TYPE","TITLE","PAYMENT METHOD","AMOUNT"])
    #EACH FILE BECOMES DF IN LOOP
    for file in files:
        df=pd.read_csv(file)
        #FOR LENGTH OF DF ALL INDEX WHICH IS I IS CHECKED
        for i in range(len(df)):
            # x is the date that matches in df
            x=(df["DATE"][i])
            #this if checks that (X: date in df) matches (date: date user gave)
            if x == date:
            #stores in the empty df created before
            #only if x matches date
                result.loc[len(result)] = df.loc[i]
                z.append(True)

                #outside loop when all files are checkes the df restult gives all the records

    if z:
        print(result)
    if not z:
        print("No Data")

    return ""


def view_most():
    files=glob.glob("*.csv")
    ty=[]
    total=[]
    for file in files:
       df=pd.read_csv(file)
       sum=df["AMOUNT"].sum()
       t=(df["TYPE"])
       total.append(sum)
       ty.append(t)
    ans=(max(total))
    index=total.index(ans)
    print("MOST EXPENSE")
    print(f"{ty[index][0]} : {total[index]}")







def view_least():
    files=glob.glob("*.csv")
    ty=[]
    total=[]
    for file in files:
       df=pd.read_csv(file)
       sum=df["AMOUNT"].sum()
       t=(df["TYPE"])
       total.append(sum)
       ty.append(t)
    ans=(min(total))
    index=total.index(ans)
    print("LEAST EXPENSE")
    print(f"{ty[index][0]} : {total[index]}")
    return ""
def view_paymentmethod():
  try:
    while True:
        while True:
            option_method=input("Enter payment method: ").upper().strip()
            wrong="!@#$%^&*()_-+`~=0123456789.,<>?/{[}]\\|\'\";:"
            Q=[]
            if option_method != "":
                break
            for i in option_method:
                if i in wrong:
                    Q.append(True)
            if not Q:
                return option_method
            else:
               continue


        files=glob.glob("*.csv")
        new=pd.DataFrame(columns=["TYPE","DATE","TITLE","PAYMENT METHOD","AMOUNT"])
        for file in files:
            df=pd.read_csv(file)
            for i in df.iterrows():
                type1=(i[1]["TYPE"])
                date1=(i[1]["DATE"])
                title1=(i[1]["TITLE"])
                pay1=(i[1]["PAYMENT METHOD"])
                amount1=(i[1]["AMOUNT"])
                if pay1==option_method:
                    new.loc[len(new)]= [type1,date1,title1,pay1,amount1]
        print(new)
        return ""
  except ValueError:
        print("INVALID INPUT")



