import numpy as np

# Sales data: 7 days × 4 products
sales = np.array([
    [120, 150, 100, 180],
    [140, 130, 110, 160],
    [100, 170, 120, 190],
    [160, 180, 140, 200],
    [130, 160, 150, 170],
    [180, 190, 160, 210],
    [150, 140, 130, 180]
])

products = np.array([
    "Laptop",
    "Mobile",
    "Tablet",
    "Headphones"
])

days = np.array([
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
])


print("Weekly Sales Data:")
print(sales)


print("Each day sales")  
sumperday=np.sum(sales,axis=1) #sum of rows axis=1
for i in range(0,sales.shape[0],1):#rows shape[0] is 7
    print("sales on {}: {}".format(days[i],sumperday[i]))



#print("\nEach product sales")
#sumperpro=np.sum(sales,axis=0)#sum of columns axis=0
#for i in range(0,sales.shape[1],1):#columns shape[1] is 4
 #   print("sales of {}: {}".format(products[i],sumperpro[i]))
sumperpro=np.sum(sales,axis=0)
for i in range(sales.shape[1]):
    print(f"Sales of {products[i]}: {sumperpro[i]}")

print("\nAverage sales per Product:")
avgperpro=np.mean(sales,axis=0)
for i in range(0,sales.shape[1],1):
    print(f"Average sales of {products[i]}:{avgperpro[i]}")

print("\nHighest Selling Day:")
hsday=np.argmax(sumperday)
print(f"Higest selling Day is {days[hsday]}: {sumperday[hsday]}")

print("\nHighest Selling Product of Week:")
hspro=np.argmax(sumperpro)
print(f"Higest selling Product is {products[hspro]}:{sumperpro[hspro]}")

print("\nAll days when the total sales were greater than the average daily sales:")
avgdaysal=np.mean(sumperday)
print(f"Average Daily Sales:{avgdaysal}")

for i in range(0,sales.shape[0],1):
    if sumperday[i]>avgdaysal:
        print(f"Sales on {days[i]}:{sumperday[i]}")
