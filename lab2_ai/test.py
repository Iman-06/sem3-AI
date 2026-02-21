import random
import numpy as np
print("========== Python Essentials Lab Menu ==========")
print("1. Separate List Elements by Type")
print("2. Salary Data Preprocessing")
print("3. Library Book Management")
print("4. University Management System (OOP)")
print("5. Number Guessing Game")
print("6. AI Sentiment Counter")
print("0. Exit")
print("===============================================")
choice = int(input("Enter the number of task you want to perform: "))
match choice:
    case 1:
        #TASK 1
        List1 = [[1, 2], "hello", 3, 45.6, "world", [3, 4, 5], 78, "Python", [7, 8], 12.3, "AI", [9, 10, 11], 0]
        numbers = []
        strings = []
        sublists = []
        for item in List1:
            if isinstance(item,int):
                numbers.append(item)
            elif isinstance(item,float):
                numbers.append(item)
            elif isinstance(item,str):
                strings.append(item)
            else:
                sublists.append(item)
        print(numbers)
        print(strings)
        print(sublists)
    case 2:
        #Task 2
        salaries = []
        for i in range(15):
            a = int(input("Enter the salary of employee: "))
            salaries.append(a)
        filtered = [s for s in salaries if 5000 <= s <= 200000]

        print("Original salaries:", salaries)
        print("Salaries without Outliers:", filtered)
        highest=max(filtered)
        lowest=min(filtered)
        total_sum=sum(filtered)
        average=total_sum/len(filtered)
        print(f"The maximum salary is {highest} ")
        print(f"The minimum salary is {lowest} ")
        print(f"The average salary is {average} ")
        categorized_salaries = {
            "below 50k": [s for s in filtered if s < 50000],
            "50-100k": [s for s in filtered if 50000 <= s <= 100000],
            "above 100k": [s for s in filtered if s > 100000]
        }
        print("Categorized Salaries:", categorized_salaries)
        normalized=[]
        for i in filtered:
            normalized.append((i/highest)*1.1)
        print(f"Normalized salaries : {normalized}")
        filtered.sort()
        top_three_salaries=filtered[-3:]
        print(top_three_salaries)
    case 3:
        #TASK 3
        class Library:
            def __init__(self):
                self.books = []
            def add_books(self):
                print("Enter at least 5 book titles:")
                for i in range(5):
                    title = input(f"Enter book number {i+1}: ")
                    self.books.append(title)
            def borrow_book(self,title):
                if title in self.books:
                    self.books.remove(title)
                    print(f"{title} borrowed successfully")
                else: print("NOT AVAILABLE")
            def return_book(self,title):
                self.books.append(title)
                print(f"{title} returned successfully")   
            def search_book(self,keyword):
                found_books = []
                for i in self.books:
                    if keyword.lower() in i.lower():
                        found_books.append(i)
                if found_books:
                    print(f"Books found: ",found_books)
                else:
                    print("No books found")
            def library_current(self):
                    print(f"Books: ",self.books)  
        lib = Library()  

        lib.add_books()  
        lib.borrow_book(input("Enter book to borrow: "))  
        lib.return_book(input("Enter book to return: "))  
        lib.search_book(input("Enter keyword to search: ")) 
        lib.library_current()  
    case 4:
        #TASK 4 
        class Person:
            def __init__(self, name, age):
                self.name = name
                self.age = age
            
            def display_info(self):
                print(f"Name: {self.name}, Age: {self.age}")

        class Student(Person):
            def __init__(self, name, age, student_id):
                super().__init__(name, age)
                self.id = student_id
                self.courses = []
            
            def display_info(self):
                print(f"Student Id: {self.id}, Courses: {self.courses}")
                super().display_info()
            
            def add_course(self, course):
                self.courses.append(course)

        class Teacher(Person):
            def __init__(self, name, age, department):
                super().__init__(name, age)
                self.department = department
                self.course = None 
            
            def assign_course(self, course):
                self.course = course
            
            def display_info(self):
                print(f"Department: {self.department}, Course: {self.course}")
                super().display_info()

        std1 = Student("Minal", 19, 1)
        std2 = Student("Iman", 19, 2)

        courses = ["English", "Maths"]
        courses2 = ["Quran","Computer Networks"]
        std1.add_course(courses[0])
        std1.add_course(courses[1])
        std2.add_course(courses2[0])
        std2.add_course(courses2[1])
        teacher1 = Teacher("Ali", 30, "Computer Science")
        teacher1.assign_course(courses2[1])

        std1.display_info()
        std2.display_info()
        teacher1.display_info()
    case 5:
        #Task 5
        import random

        random_number = random.randint(1, 50)

        for i in range(5):
            user_choice = int(input("Enter your number: "))
            
            if user_choice > random_number:
                print("Too high! Guess lower.")
            elif user_choice < random_number:
                print("Too low! Guess higher.")
            else:
                print(" You guessed it right, congratulations!")
                break
        print(f"The random number is: {random_number}" )
    case 6:
        #TASK 6
        sentence = input("Enter your sentence: ")
        lowercase_sentence = sentence.lower()
        positive = ["amazing", "ambitious", "authentic", "affectionate", "abundant", "brave", "blissful", "benevolent", "bright", "bold"]
        negative = ["abrasive","apathetic","controlling","dishonest","impatient","anxious","betrayed","disappointed","embarrassed","jealous","bad","damage","despicable"]
        positive_count = 0
        negative_count = 0
        for word in negative:
            if word in lowercase_sentence:
                negative_count=negative_count+1
        for word in positive:
            if word in lowercase_sentence:
                positive_count=positive_count+1
        score=positive_count-negative_count
        if score>0:
            mood="Positive Mood :)"
        elif score==0:
            mood="Neutral Mood :|"
        else: mood="Negative Mood :("
        print(f"Negative Count: {negative_count}")
        print(f"Positive Count: {positive_count}")
        print(mood)
    case _:
        print ("Invalid Case")
    

    