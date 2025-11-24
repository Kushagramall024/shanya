#Program for recognising fake/duplicate utr
A="y"
utr_record=[1000, 2000, 3000, 1001, 1007, 1002]
utr_claimed=[1001,2000]
while A=="y":
    
    b=int(input("Enter your utr "))
    utr_claimed.append(b)
    for y in range(len(utr_claimed)-1):
        if utr_claimed[y]==utr_claimed[-1]:
            print("This utr is already registered ")
            utr_claimed.pop()
            break
    
        elif utr_record[y]==utr_claimed[-1]:
            print("Welcome authentication successfull!! ")
            break
    c=0
    for z in range(len(utr_record)):
        if utr_claimed[-1]==utr_record[z]:
            c=c+1
    if c>=1:
        continue
    else:
        print("invalid utr id ")
    break
