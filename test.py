# 1. **Prime Numbers from 1 to N (10 marks)**
    
#     Take a positive integer N as input and print all prime numbers from 1 to N (inclusive). 
    
#     Note: 1 is not a prime number.
    
#     **Example:** Input: 10 → Output: 2, 3, 5, 7


# n = int(input("Enter a positive integer N: "))
# print(f"Prime numbers from 1 to {n} are:")  
# for i in range(2, n + 1):   
#     is_prime = True
#     for j in range(2, int(i ** 0.5) + 1):
#         if i % j == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(i, end=" ")


# 2. **Strong Number (10 marks)**
    
#     Given a non-negative integer, check whether it is a Strong number. The sum of the factorials of its digits must equal the original number.
    
#     **Example:** Input: 145 → Output: Strong Number (1! + 4! + 5! = 145)

# n = int(input("Enter a non-negative integer: "))
# original_number = n
# while n > 0:
#     digit = n % 10
#     factorial = 1
#     for i in range(1, digit + 1):
#         factorial *= i
#     original_number -= factorial
#     n //= 10
# if original_number == 0:
#     print("Strong Number")
# else:
#     print("Not a Strong Number")


# 3. **Armstrong Number (10 marks)**
    
#     Given a non-negative integer, check whether it is an Armstrong number. Raise each digit to the power equal to the number of digits, then check whether the sum equals the original number.
    
#     **Example:** Input: 153 → Output: Armstrong Number (1³ + 5³ + 3³ = 153)

# n = int(input("Enter a non-negative integer: "))
# num_digits = len(str(n))
# sum_of_powers = sum(int(digit) ** num_digits for digit in str(n))
# if sum_of_powers == n:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")


# 4. **Second Largest Digit (10 marks)**
    
#     Take an integer N as input and find the second largest distinct digits present in the number.
    
#     Example: Input: 58382
    
#     Output: Second Largest: 5
    
#      Check Palindrome Number

# n = int(input("Enter an integer N: "))
# digits = set(int(digit) for digit in str(n))
# if len(digits) >= 2:
#     largest = max(digits)
#     digits.remove(largest)
#     second_largest = max(digits)
#     print(f"Second Largest: {second_largest}")
# else:
#     print("Not enough distinct digits")


# #### Check palindrome number (10 marks)

#         Take an integer N as input and check whether              the number remains the same when its digits               are reversed.

#       Example:
#       Input: 121

#       Output : Palindrome

# n = int(input("Enter an integer N: "))
# original_number = n
# reversed_number = 0
# while n > 0:
#     digit = n % 10
#     reversed_number = reversed_number * 10 + digit
#     n //= 10
# if original_number == reversed_number:
#     print("Palindrome")
# else:
#     print("Not a Palindrome") 

arr = [64,34,25,12,22,11,9]
n = len(arr)
for i in range(n):
    for j in range(n-i-1):
         if arr[j ] > arr[j+1] :
             arr[j] , arr[j+1] = arr[j+1] , arr[j]

print(arr)            