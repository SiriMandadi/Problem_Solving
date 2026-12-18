# # LCM
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# def lcm(a, b):
#     if a > b:
#         max = a
#     else:
#         max = b

#     while True:
#         if max % a == 0 and max % b == 0:
#             return max
#         max += 1

# print("LCM =", lcm(a, b))
# # HCF
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# def hcf(a, b):
#     h = 1
#     for i in range(1, min(a, b) + 1):
#         if a % i == 0 and b % i == 0:
#             h = i
#             return h
# print("HCF =", hcf(a, b))

# # binary to decimal
# n = int(input("Enter binary number: "))
# def binary_decimal(n):
#     decimal = 0
#     power = 0
#     while n > 0:
#         rem = n % 10
#         decimal = decimal + rem * (2 ** power)
#         power += 1
#         n = n // 10
#         return decimal
# print("Decimal =", binary_decimal(n))

# # decimal to binary
# n = int(input("Enter decimal number: "))
# def decimal_binary(n):
#     binary = 0
#     place = 1
#     while n > 0:
#         rem = n % 2
#         binary = binary + rem * place
#         place = place * 10
#         n = n // 2
#         return binary
# print("Binary =", decimal_binary(n))

# # pascals
# n = int(input("Enter number of rows: "))
# l = []
# for i in range(n):
#     row = [1]
#     for j in range(1, i):
#         row.append(l[i-1][j-1] + l[i-1][j])
#         if i > 0:
#             row.append(1)
#     l.append(row)
# for i in l:
#     print(*i)

# # remove duplicates
# l = [1, 2, 3, 2, 4, 1, 5]
# def remove_duplicates(l):
#     res = []
#     for i in l:
#         if i not in res:
#             res.append(i)
#             return res
# print(remove_duplicates(l))

# # k rotation
# def left_rotation(l, k):
#     k = k % len(l)
#     res = l[k:] + l[:k]
#     return res

# l = [1, 2, 3, 4, 5]
# k = int(input("Enter k: "))

# print("Left Rotation:", left_rotation(l, k))

# # second max
# def second_max(l):
#     l = list(set(l))
#     l.sort()
#     return l[-2]

# l = [10, 20, 5, 30, 25]

# print("Second Maximum:", second_max(l))
# # palindrome
# def palindrome(s):
#     i=0
#     j=len(s)-1
#     while(i<j):
#         if(s[i]!=s[j]):
#             return False
#         i += 1
#         j -= 1
#     else:
#         return True
# s=input("Enter a string")
# if palindrome(s):
#     print("palindrome")
# else:
#     print("not a palindrome")
# # substring
# s="cat"
# n=len(s)
# i=0
# while(i<n):
#     ss=""
#     j=i
#     while(j<n):
#         ss+=s[j]
#         print(ss)
#         j+=1
#     i+=1
# # longest palindrome substring

# def l_palindrome(s):
#     i = 0
#     n = len(s)
#     longest = ""

#     while(i < n):
#         ss = ""
#         j = i

#         while(j < n):
#             ss += s[j]

#             if(ss == ss[::-1]):
#                 if(len(ss) > len(longest)):
#                     longest = ss

#             j += 1

#         i += 1

#     print("Longest palindrome:", longest)

# l_palindrome("abacadsad")
# largest substring without duplicates
# def l_substring(s):
#     n=len(s)
#     i=0
#     max_len=0
#     longest=""
#     while(i<n):
#         ss=""
#         j=i
#         while(j<n):
#             if(s[j] in ss):
#                 break
#             ss=ss+s[j]
#             if(len(ss)>max_len):
#                     max_len=len(ss)
#                     longest=ss
#             j+=1
#         i+=1
#     print("longest substring",longest)

# l_substring("abcabcbb")
# move zeros to end
# time complexity=o(n) and space=o(n)
def n_space(arr):
    n=len(arr)
    i=0
    a=[]
    while(i<n):
        if(arr[i]!=0):
            a.append(arr[i])
        i+=1
    j=0
    while(j<=(n-len(a))):
        a.append(0)
        j+=1
    return a
print(n_space([3,0,4,5,0,3,2]))
# second approach
# def n_time(arr):
#     n=len(arr)
#     i=0
#     while(i<n):
#         if(arr[i]==0):
#             j=i+1
#             while(j<n and arr[j]==0):
#                 j+=1
#             if(j<n):
#                 temp=arr[i]
#                 arr[i]=arr[j]
#                 arr[j]=temp
#         i+=1
#     return arr
# print(n_time([2,0,0,3,4,5,0]))

# # third approach
# def two_pointers(arr):
#     i=0
#     n=len(arr)
#     while(i<n and arr[i]!=0):
#         i+=1
#     j=i+1
#     while(j<n and arr[j]==0):
#         j+=1
#     while(j<n):
#         temp=arr[i]
#         arr[i]=arr[j]
#         arr[j]=temp
#         while(i<n and arr[i]!=0):
#             i+=1
#         while(j<n and arr[j]==0):
#             j+=1
#     return arr
# print(two_pointers([3,5,0,0,4,0,6]))
# Trapping rain water
# first approach
def trapping_rain(arr):
    i=0
    ans=0
    n=len(arr)
    while(i<n):
        lm=arr[i]
        j=i-1
        while(j>=0):
            lm=max(lm,arr[j])
            j-=1
        rm=arr[i]
        j=i+1
        while(j<n):
            rm=max(rm,arr[j])
            j+=1
        ans+=min(lm,rm)-arr[i]
        i+=1
    return ans
print(trapping_rain([3,4,7,6,5,4,2,6]))
# two pointers
def trapping_rain_water(arr):
    i=0
    j=len(arr)-1
    lm=0
    rm=0
    ans=0
    while(i<j):
        if(arr[i]<arr[j]):
            if(arr[i]>=lm):
                lm=arr[i]
            else:
                ans+=lm-arr[i]
            i+=1
        else:
            if(arr[j]>=rm):
                rm=arr[j]
            else:
                ans+=rm-arr[j]
            j-=1
    return ans
print(trapping_rain_water([0,1,0,2,1,0,1,3,2,1,2,1]))

# binary search
def binary_search(arr):
    n=len(arr)
    low=0
    high=n-1
    t=10
    while(low<high):
        mid=(low+high)//2
        if(arr[mid]<t):
            low=mid+1
        elif(arr[mid]>t):
            high=mid-1
        else:
            return mid
    return -1
print(binary_search([2,5,8,10,20,50,60]))
