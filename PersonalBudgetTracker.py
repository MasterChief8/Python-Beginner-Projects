print("\nWelcome to Personal Budget Tracker\n")


expNameList=[]
expList=[]



while(True):
    
    expName=input("\nEnter Expanse Name: ")

    if(expName=="done"):
        break

    exp=float(input("Expanse: "))

    expNameList.append(expName)
    expList.append(exp)
    


tExp=0

for j in expList:
    tExp=tExp+j

# print(tExp)   



avgExp=tExp/(len(expList))

# print(expNameList)
# print(expList)


big=0
bigIn=0
smol=0
smolIn=0

for k in range(len(expList)-1):
    if(expList[k]>expList[k+1]):
        big=expList[k]
        bigIn=k
        
        smol=expList[k+1]
        smolIn=k+1
 
    elif(expList[k]<expList[k+1]):
        big=expList[k+1]
        bigIn=k+1
        smol=expList[k]
        smolIn=k
 
    else:
        big=expList[k]
        smol=expList[k]
        smolIn=k
        bigIn=k

print(f"\n\nTotal expanse: {tExp}")        
print(f"Average Expanse: {avgExp}")        
print(f"Highest expanse: {expNameList[bigIn]} = {big}")        
print(f"lowest expanse: {expNameList[smolIn]} = {smol}")        


f = open("Expanse.txt","a")

for t in range(len(expList)-1):
        f.write(expNameList[t]+":   "+str(expList[t])+"\n")

f.close()
    
 






