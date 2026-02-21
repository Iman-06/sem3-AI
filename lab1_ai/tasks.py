#TASK 1
import numpy as np
import random
name  = input('Enter your name: ')
age = int(input('Enter your age: '))
yearofbirth = 2025 - age
print(f'Hello {name}, you were born in {yearofbirth}. and you will turn 100 in {yearofbirth + 100}.')
#TASK 2
length = int(input('Enter the length of the rectangle: '))
width = int(input('Enter the width of the rectangle: '))
area = length * width
perimeter = 2 * (length + width)
print(f'The area of the rectangle is {area} and the perimeter is {perimeter}.')
a = int(input('Enter the value of a : '))
b = int(input('Enter the value of b : '))
c = int(input('Enter the value of c : '))
d = int(input('Enter the value of d : '))
try:
    result = (a + b) / (c + d)
    print(f'The result of the expression (a + b) / (c + d) is {result}.')

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

#TASK 3
marks = []
for i in range (0,5):
    x= int(input(f'Enter the marks for subject {i+1}: '))
    marks.append(x)
average = sum(marks) / len(marks)
percentage = (sum(marks) / 500) * 100
if average >= 90:
    grade = 'A+'
elif average >= 80:
    grade = 'A'
elif average >= 70:
    grade = 'B'
elif average >= 60:
    grade = 'C'
elif average <60:
    grade = 'F'
print(f'The average marks are {average} and the percentage is {percentage}%.')
print(f'Your grade is {grade}.')
#TASK 4
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
       result = 1
       while(n!=0):
              result *= n
              n = n- 1
    return result
number = int(input('Enter a number to calculate factorial: '))
ans = factorial(number)
print(f'The answer is {ans}.')
def is_prime(n):
    if n <= 1:
        return False
    elif n == 2:
        return True
    elif n % 2 == 0:
        return False
    else:
        for i in range(3,int(n/2)):
            if n % i == 0:
                return False
        return True
x = int(input('Enter a number: '))
if is_prime(x):
        print(f'{x} is a prime number.')
else:
        print(f'{x} is not a prime number.')
list = []
length = int(input('Enter the number of elements in the list: '))
for i in range(length):
    element = int(input(f'Enter element {i+1}: '))
    list.append(element)
def find_largest(list):
    largest = list[0]
    for i in range(1, len(list)):
        if list[i]> largest:
             largest = list[i]
    return largest
largest_element = find_largest(list)
print(f'The largest element in the list is {largest_element}.')
def fibonacci(n):
    prev_term = 0
    current_term = 1
    count = 2
    fibonacci_sequence = []
    if n <= 0:
        return "Please enter a positive number."
    elif n == 1:
        fibonacci_sequence.append(prev_term)
        return fibonacci_sequence
    elif n == 2:
        fibonacci_sequence.append(prev_term)
        fibonacci_sequence.append(current_term)  
        return fibonacci_sequence
    else:
        fibonacci_sequence.append(prev_term)
        fibonacci_sequence.append(current_term)
        while count<n:
            next_term = prev_term + current_term 
            fibonacci_sequence.append(next_term)
            prev_term = current_term
            current_term = next_term    
            count += 1
        return fibonacci_sequence
n = int(input('Enter the number of terms you want in the Fibonacci sequence: '))
fibonacci_sequence = fibonacci(n)
print(f'The Fibonacci sequence with {n} terms is: {fibonacci_sequence}')
def is_palindrome(word):
   reverse_text=word[::-1]
   if(word==reverse_text):
      return True
   else:
      return False
word=input("Enter the word to find if it is palindrome or not : ")
if(is_palindrome(word)):
   print(f"{word} is a palindrome")
else:
   print(f"{word} is not a palindrome")
#TASK 5
sentence=input("Enter a sentence : ")
length=len(sentence.split())
print(f"The number of words in the sentence is {length}.")
upper_case_sentence=sentence.upper()
print(f"The sentence in upper case is {upper_case_sentence}.")
check = "PYTHON" in upper_case_sentence.split()
print(f"Is 'Python' present in the sentence?")
if(check):
    print("Yes")
else:
    print("No")
#counting frequency of each letter in the sentence
letter_frequency = {}
for letter in upper_case_sentence:
    if letter.isalpha():  
        if letter in letter_frequency:
            letter_frequency[letter] +=1
        else:
            letter_frequency[letter] = 1
print("The frequency of each letter in the sentence is:")
print(letter_frequency)   
#TASK 6
choices=["rock" , 'paper' , 'scissors']
user_choice=input("Enter your choice (rock , paper , scissors):").lower()
computer_choice=random.choice(choices)
print(f"Computer's Choice: {computer_choice}")
if(computer_choice==user_choice):
    print("Tie")
elif(computer_choice=="rock" and user_choice=="paper"):
    print("You win")
elif(computer_choice=="paper" and user_choice=="rock"):
    print("Computer wins")
elif(computer_choice=="paper" and user_choice=="scissors"):
    print("You win")
elif(computer_choice=="scissors" and user_choice=="paper"):
    print("Computer wins")
elif(computer_choice=="scissors" and user_choice=="rock"):
    print("You win")
elif(computer_choice=="rock" and user_choice=="scissors"):
    print("Computer wins")
else:
    print("Invalid")
