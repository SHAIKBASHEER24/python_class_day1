marks = [80,90,70]
total = 0
for m in marks:
    total+=m
    average = total / len(marks)
print("Average marks:",average)

num = [3,8,12,5,6]
count = 0
for n in num:
    if n % 2 == 0:
        count += 1
        print("even number:",count)
        
# marks=[80,70,90]
# total=0
# for m in marks:
#     total +=m
#     average=total / len(marks)
# print("average marks:",average )

# profits=[200,450,300]
# max_profits=profits[0]
# for p in profits:
#     if p>max_profits:
#         max_profits=p
#     else:
        
#       print("highest profits:",max_profits)    

# profits=[200,450,300]
# min_profits=profits[0]
# for p in profits:
#     if p<min_profits:
#         min_profits=p
#     else:
        
#       print("minimum profits:",min_profits)

# text="rama is going"
# word=text.split()
# for x in word:
#     print(x,len(x))
