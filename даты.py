Date1day=int (input ("write day here    "))
Date1month=int (input("write month here   "))
Date1year=int (input("write year here   "))
Date2day=int (input("And day too   "))
Date2month=int (input("write month here   "))
Date2year=int (input("And here year   "))
if Date1year>Date2year:
    print("Date 2 is earlier")
elif Date1year<Date2year:
    print("Date 1 is earlier")
elif Date1year==Date2year:
    if Date1month>Date2month:
        print("Date 2 is earlier")
    elif Date1month<Date2month:
        print("Date 1 is earlier")
    elif Date1month==Date2month:
        if Date1day>Date2day:
            print("Date 2 is earlier")
        elif Date1day<Date2day:
            print("Date 1 is earlier")
        elif Date1day==Date2day:
            print("BOTH DATES ARE EQUAL")