# palindrome
str="madam"
n=len(str)
i=0
j=n-1
while(i<j):
    if(str[i]!=str[j]):
        print("palindrome")
i+=1
j-=1