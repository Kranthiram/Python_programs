def find_common_elements(list1,list2):
    common = []
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    return common

print("Enter Elements for First List:")
list1 = list(map(int,input().split()))

print("Enter Elements for Second List:")
list2 = list(map(int,input().split()))

print("list 1: ",list1)
print("list 2: ",list2)

result = find_common_elements(list1,list2)
print("Common Elements :",result)