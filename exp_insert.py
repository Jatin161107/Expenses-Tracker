import os
import csv


def get_check():
   l=[]
   while True:
    insert_name=get_type()
    date=get_date()
    title=get_title()
    method=get_method()
    AMOUNT=get_amount()
    response=get_response()
    if response == "YES" or response == "Y":
      l.append({"NAME":insert_name,"DATE":date,"TITLE":title,"PAYMENT METHOD":method,"AMOUNT":AMOUNT})
      continue
#ending loop if user doesnt want TO do more (this also appends data in l)
    elif response == "NO" or response == "N":
      l.append({"NAME":insert_name,"DATE":date,"TITLE":title,"PAYMENT METHOD":method,"AMOUNT":AMOUNT})
      break
   return l


def get_type():
 while True:
   try:
       while True:

           name=input("ENTER TYPE: ").strip().upper()
           if name!= "":
               break
           else:
               print("EMPTY FEILD")
       Q=[]
       wrong="!@#$%^&*()_-+`~=0123456789.,<>?/{[}]\\|\'\";:"
       for i in name:
          if i in wrong:
                Q.append(True)
       if not Q:
                return name
       if Q:
                print("Invalid name")

   except ValueError:
            print("invalid name")


def get_date():
    while True:
        try:
            date = input("Enter Date: ").strip()
            d, m, y = date.split("/")
            if d.startswith ("0"):
                d=d.replace("0","")
            if m.startswith ("0"):
                m=m.replace("0","")
            d = int(d)
            m = int(m)
            y = int(y)
            if 0 < d and d<= 31 and 0 < m and m <= 12 and y > 1600 and y<3000:
                return date
            else:
                print("INVALID DATE")
        except ValueError:
            print("INVALID DATE")


# takes title and makes sure it doesnt have any special character
def get_title():
    while True:
        try:
            while True:
                wrong = "!@#$%^&*()_-+`~=0123456789.,<>?/{[}]\\|\'\";:"
                title = input("ENTER TITLE: ").strip().upper()
                if title != "":
                    break
                else:
                    print("EMPTY VALUE")
            Q = []

            for i in title:
                if i in wrong:
                    Q.append(True)
            if not Q:
                return title
            else:
                print("INVALID TITLE")
        except ValueError:
            print("invalid title")


def get_method():
    while True:
        try:
            while True:

                wrong = "!@#$%^&*()_-+`~=0123456789.,<>?/{[}]\\|\'\";:"
                method = input("ENTER METHOD: ").strip().upper()
                if method != "":
                    break
                else:
                    print("EMPTY FIELD")
            Q = []
            for i in method:
                if i in wrong:
                    Q.append(True)
            if not Q:
                return method
            else:
                print("invalid method")
        except ValueError:
            print("invalid place")


def get_amount():
    while True:
        try:
            while True:
                AMOUNT = float(input("ENTER AMOUNT: "))
                if "e" in AMOUNT or "inf" in AMOUNT:
                    continue
                if AMOUNT =="":
                  print("Feild cannot be empty")
                  continue
                else:
                    break


            if AMOUNT > 0:

                return AMOUNT
            else:
                print("Invalid AMOUNT( cannot be negative or zero)")
        except ValueError:
            print("Invalid Input")
        except TypeError:
            print("Invalid Input")


def data_insert(data):
    for i in data:
        NAME = i["NAME"]

        if not os.path.exists(NAME+".csv"):
            with open(NAME+".csv", "w") as file:
                f = ["DATE", "TYPE", "TITLE", "PAYMENT METHOD", "AMOUNT"]
                writer = csv.DictWriter(file, fieldnames=f)
                writer.writeheader()
                writer.writerow({"DATE": i["DATE"], "TYPE": i["NAME"], "TITLE": i["TITLE"],
                                "PAYMENT METHOD": i["PAYMENT METHOD"], "AMOUNT": i["AMOUNT"]})

        else:
            with open(NAME+".csv", "a") as file:
                f = ["DATE", "TYPE", "TITLE", "PAYMENT METHOD", "AMOUNT"]
                writer = csv.DictWriter(file, fieldnames=f)
                writer.writerow({"DATE": i["DATE"], "TYPE": i["NAME"], "TITLE": i["TITLE"],
                                "PAYMENT METHOD": i["PAYMENT METHOD"], "AMOUNT": i["AMOUNT"]})
        # outside for loop
    return ""


def get_response():
  while True:
    try:

        response= input("Add More (YES/NO): ").upper().strip()
        if response in ("Y","N","NO","YES"):
            return response
        else:
            print("INVALID")

    except Exception:
            print("INVALID")
