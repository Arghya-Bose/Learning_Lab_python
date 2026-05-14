print("Enter Serial Number & Receipt Number : ")
srlno = int(input())
rcptno = input()
print("Enter Bill Month & Date : ")
billmonth = input()
date = input()
print("Present and Previous readings : ")
present = int(input())
previous = int(input())
consumed = present - previous
print("Consumed: ", consumed)
if (consumed >= 200):
 total = consumed * 2.50
else:
 total = consumed * 1.50
print("\n\t\t ELECTRICITY BILL")
print("\t\t ")
print("SC No:", srlno, "Receipt.No:", rcptno)
print("Bill Month:", billmonth, "Date:", date)
print("Total cost for consumed", consumed, "Unit is Rs:", total)
