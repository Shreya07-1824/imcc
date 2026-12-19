def sequentialsearch(arr,target):
    found=False
    for i in range(len(arr)-1):
        if arr[i]==target:
            found=True
            return i
    if found:
        print("element not present in array")        


arr=[2,7,4,8,3,45]
result=sequentialsearch(arr,8)
print(result)