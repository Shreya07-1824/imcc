arr=[10,20,40,50,65,75,80,95]
target=80

def BinarySearch(arr,target):

    low=0
    high=len(arr)-1
    found=False

    while(low<=high):
        mid=(low+high)//2
        if arr[mid]==target:
            found=True
            return mid
            
        if arr[mid]<target:
            low=mid+1
        else:
            high=mid-1

    if found:
        print("not found in array")

result=BinarySearch(arr,target)
print(result)



    
