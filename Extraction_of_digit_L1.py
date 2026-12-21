
# Topic 1: Digit Extraction

# We use two important operators:
# 1. % 10 – extracts the last digit.
# 2. // 10 – removes the last digit.


# Digit extraction – Interview problem list
# Beginner
#  Problems 1–5
# No.	Problem	Example output
# 1	Extract each digit	5 4 3 2 1
# 2	Sum of digits	15
# 3	Count number of digits	5
# 4	Reverse a number	54321
# 5	Product of digits	120
# Intermediate
#  Problems 6–12
# No.	Problem	Example
# 6	Check palindrome number	121 → True
# 7	Find largest digit	58321 → 8
# 8	Find smallest digit	58321 → 1
# 9	Count even and odd digits	123456 → 3 even, 3 odd
# 10	Count occurrences of a digit	12234, digit 2 → 2
# 11	Check Armstrong number	153 → True
# 12	Check prime number using digit logic	Digit-based variations
# Advanced
#  Problems 13–18
# No.	Problem	Example
# 13	Find second largest digit	58321 → 5
# 14	Find frequency of each digit	11223 → 1:2, 2:2, 3:1
# 15	Remove a particular digit	12345, remove 3 → 1245
# 16	Check strong number	145 → True
# 17	Check perfect number	28 → True
# 18	Find sum of squares of digits	123 → 14







# n=5873
# num =n

# while num >0:
#     digit=num % 10
#     print(digit)
#     num = num //10

# n = 56789
# num =n
# reverse=0
# while num > 0:
#     digit=num % 10
#     reverse=reverse*10+digit
#     num =num//10

# if n == reverse:
#     print("True")
# else:
#     print("False")


# num = 12345
# sum =0
# while num >0:
#     digit=num %10
#     sum +=digit
#     num =num//10
# print(sum)


# num=12345
# count=0
# while num >0:
#     count+=1
#     num=num//10
# print(count)


# num =12345
# product=1
# while num >0:
#     digit=num % 10
#     product*=digit
#     num //= 10
# print(product)

# num=121
# reverse=0
# n=num
# while n >0:
#     digit=n%10
#     reverse=reverse*10+digit
#     n //= 10
# print(num == reverse)

# num=58321
# larg_digit=0
# while num >0:
#     digit=num % 10
#     if digit > larg_digit:
#         larg_digit=digit
#     num //= 10
# print(larg_digit)

# num=58321
# small_digit=float("inf")
# while num >0:
#     digit=num % 10
#     if digit < small_digit:
#         small_digit=digit
#     num //= 10
# print(small_digit)


# num =123456
# count_even=0
# count_odd=0
# while num >0:
#     digit= num % 10
#     if digit % 2==0:
#         count_even +=1
#     else:
#         count_odd +=1
#     num //= 10
# print(f"Count of even:{count_even}")
# print(f"count of odd:{count_odd}")


# num =12234
# digit_given=2
# digit_count=0
# while num >0:
#     digit = num % 10
#     if digit ==digit_given:
#         digit_count+=1
#     num //=10

# print(digit_count)


# num =153
# arm_digit=0
# length =len(str(num))
# n = num
# sum=0
# while n > 0:
#     digit = n % 10
#     val= digit ** length
#     sum += val
#     n //=10
# print(sum == num)


# num =58321
# first_highest=float("-inf")
# second_highest=float("-inf")
# while num >0:
#     digit = num % 10
#     if digit >first_highest:
#         second_highest=first_highest
#         first_highest=digit
#     elif digit > second_highest and digit != first_highest:
#         second_highest=digit
#     num //= 10
# print(second_highest)

# num =11223
# freq={}
# while num > 0:
#     digit =num % 10
#     if digit in freq:
#         freq[digit]+=1
#     else:
#         freq[digit]=1
#     num //= 10
# print(freq)
    
# num =12345
# remove_num =3

# result=0
# place=1
# while num > 0:
#     digit = num % 10
#     if digit != remove_num:
#         result=result+digit * place
#         place *= 10
#     num =num // 10
# print(result)


# num = 123
# square_num =0
# while num > 0:
#     digit=num % 10
#     square= digit * digit
#     square_num += square
#     num //=10
# print(square_num)

# num= 1456
# n = num
# sum_factorial=0
# while n >0:
#     digit = n % 10
#     fact =1
#     for i in range(1, digit+1):
#         fact= fact *i
#     sum_factorial += fact
#     n //= 10
# print(sum_factorial)
# print(sum_factorial==num)


num = 28
sum_divider=0
for i in range(1,num):
    if num % i ==0:
        sum_divider+=i
print(sum_divider)
print(sum_divider==num)
