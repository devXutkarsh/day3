import numpy as np

arr= np.array([10,20,30,12,40,5])
print(arr[0],arr[1])
max1=0
max2=0

# First two elements compare
if(arr[0]>arr[1]):
  max1=arr[0]
  max2=arr[1]
else :
  max2=arr[0]
  max1=arr[1]

  # Loop from index 2
for i in range(2,len(arr)):
  if(arr[i]>max1):
    max2=max1
    max1=arr[i]

   
  elif (arr[i]>max2):
      max2=arr[i]
print("largest no", max1)
print("second largest no", max2)    

