# Q1. Open a file sample.txt in r mode, read its content, and print it. (create the file first)

from pathlib import Path

file_path = Path(__file__).parent / "sample.txt"
file = open(file_path, "r")
print(file.read())
file.close()

####################### Q1 END #############################



# Q2. Open sample.txt in w mode and write "Hello Python" into it. Close the file.
from pathlib import Path
file_path = Path(__file__).parent / "sample.txt"
file = open(file_path, "w")
file.write("Hello Python")
file.close()

####################### Q2 END #############################


# Q3. Open the same file in a mode and append a new line "This is appended text". Close it.

from pathlib import Path
file_path = Path(__file__).parent / "sample.txt"
file = open(file_path, "a")
file.write("\nThis is appended text")
file.close()
####################### Q3 END #############################


# Q4. Open sample.txt in r+ mode, read its content, then write " (updated)" at the end. Use seek(0) and read again.
from pathlib import Path
file_path = Path(__file__).parent / "sample.txt"

with open(file_path, "r+") as f:
    print(f.read())
    f.write(" (updated)")
    f.seek(0)
    print(f.read())

####################### Q4 END #############################


# Q5. Open a new file test.txt in w+ mode, write "First line", then seek(0) and print what you read.
from pathlib import Path
file_path = Path(__file__).parent / "test.txt"
with open(file_path, "w+") as f:
    f.write("First line")
    f.seek(0)
    print(f.read())
    
####################### Q5 END #############################



# Q6. Open test.txt in a+ mode, append "Second line", then seek(0) and print the full content.
from pathlib import Path
file_path = Path(__file__).parent / "test.txt"
with open(file_path, "a+") as f:
    f.write("Second line")
    f.seek(0)
    print(f.read())

####################### Q6 END #############################


# Q7. Use os.remove() to delete test.txt. Print "File deleted" after.
import os
from pathlib import Path
file_path = Path(__file__).parent / "test.txt"
os.remove(file_path)
print("File deleted")
####################### Q7 END #############################


# Q8. Import datetime. Print today's date in %d-%m-%Y format using strftime(), and also print current time using now().
import datetime
dt = datetime.datetime.now().strftime("%d-%m-%Y")
dt_now = datetime.datetime.now()

print(f"Date strf: {dt}")
print(f"Date Now: {dt_now}")
####################### Q8 END #############################


# Q9. Import time. Use time.sleep(2) and then print time.asctime().
import time

time.sleep(2)
print(time.asctime())

####################### Q9 END #############################


# Q10. Write a lambda function that squares a number, and call it with 5. Print the result.

sqr = lambda x: x**2
print(sqr(5))
####################### Q10 END #############################


# Q11. Use map() to square all numbers in [1, 2, 3, 4]. Then use filter() to get only the even numbers from [1, 2, 3, 4, 5, 6]. Print both results as lists.
nums = [1, 2, 3, 4]
sqrs_list = list(map(lambda x: x**2, nums))
print(sqrs_list)

num_lis = [1, 2, 3, 4, 5, 6]
even_list = list(filter(lambda x: x%2 == 0, num_lis))
print(even_list)

####################### Q11 END #############################



# Q12. Use reduce() to find the sum of [1, 2, 3, 4, 5]. Then use zip() to combine ["Ali", "Ahmed", "Sara"] with [85, 92, 78] and print the result as a list.
from functools import reduce
nums_lis = [1, 2, 3, 4, 5]
result = reduce(lambda acc, x: acc + x, nums_lis)
print(f"Sum of list: {result}")

names = ["Ali", "Ahmed", "Sara"]
marks = [85, 92, 78]
zip_result = list(zip(names, marks))
print(zip_result)
####################### Q12 END #############################