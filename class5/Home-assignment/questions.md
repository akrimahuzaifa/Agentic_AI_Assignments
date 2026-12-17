Python - File Handling, Modules, Lambda & Functional Tools
Muhammad Usama Nawaz
•
Yesterday
12 points
|
Due Dec 18, 11:59 PM
Complete all programs below in one file named file_lambda_practice.py. Use input() where asked. Test each program by running it. Put a comment with the question number (e.g. # Q1) above each program. Upload the .py file before the deadline.

--------------------------------------------
QUESTIONS
--------------------------------------------

Q1. Open a file sample.txt in r mode, read its content, and print it. (create the file first)

Q2. Open sample.txt in w mode and write "Hello Python" into it. Close the file.

Q3. Open the same file in a mode and append a new line "This is appended text". Close it.

Q4. Open sample.txt in r+ mode, read its content, then write " (updated)" at the end. Use seek(0) and read again.

Q5. Open a new file test.txt in w+ mode, write "First line", then seek(0) and print what you read.

Q6. Open test.txt in a+ mode, append "Second line", then seek(0) and print the full content.

Q7. Use os.remove() to delete test.txt. Print "File deleted" after.

Q8. Import datetime. Print today's date in %d-%m-%Y format using strftime(), and also print current time using now().

Q9. Import time. Use time.sleep(2) and then print time.asctime().

Q10. Write a lambda function that squares a number, and call it with 5. Print the result.

Q11. Use map() to square all numbers in [1, 2, 3, 4]. Then use filter() to get only the even numbers from [1, 2, 3, 4, 5, 6]. Print both results as lists.

Q12. Use reduce() to find the sum of [1, 2, 3, 4, 5]. Then use zip() to combine ["Ali", "Ahmed", "Sara"] with [85, 92, 78] and print the result as a list.