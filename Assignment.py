#1. String Concatenation:
#Write a Python program that takes two strings i.e string 1 “Hello ”, string 2 get name as
#input from the user and concatenates them together. Display the concatenated string as
#the output.

string_1 = "Hello " ""
string_2 = input("Enter your name:")
Output = string_1 + string_2
print(Output)

#Now concatenate string 3 “, welcome to Python programming” to the existing string and
#display the output string.

string_3 = ", ""welcome to Python programming"
Output = string_1 + string_2 + string_3
print(Output)

#2. String Slicing and Indexing:
#Write a Python program using the above concatenated string as input and performs the
#following tasks:
#a. Print the first character of the string.

first_char = Output[0]
print(first_char)

#b. Print the last character of the string.

last_char = Output[-1]
print(last_char)

#c. Print the first 5 characters of the string.
five_char = Output[0:6]
print(five_char)

#d. Print the last 11 characters of the string.
last_11_char = Output[-11:]
print(last_11_char)

#e. Print the string in reverse.
reve_string = Output[::-1]
print(reve_string)

#f.Use slicing and print the word “Python” from the existing string.
word = Output[24:30]
print(word)

#3. String Methods:
strM = "Python beginner tutorial"
print(strM)

#a. Convert the sentence to uppercase.
print(strM.upper())

#b. Convert the sentence to lowercase.
print(strM.lower())

#c. Use Capitalize and return the sentence to the original input form.
print(strM.capitalize())

#d. Count the total number of occurrences of character ‘t’ in the string.
print(strM.count("t"))

#e. Replace all occurrences of “Python” with “Machine Learning” in the input string
#strM = “Python beginner tutorial”
print(strM.replace("Python","Machine Learning"))

#Tuples

fisrt_tuple = (10, 20, 30)
print(type(fisrt_tuple))
second_tuple = (40, 50, 60)
#a. Concatenate the two tuples and store it in “t_combine”
t_combine = fisrt_tuple + second_tuple
print(t_combine)

#b. Repeat the elements of “t_combine” 3 times
repeat = t_combine * 3
print(repeat)

#c. Access the 3rd element from “t_combine”
third_element = t_combine[2]
print(third_element)

#d. Access the first three elements from “t_combine”
first_three = t_combine[0:3]
print(first_three)

#e. Access the last three elements from “t_combine”
last_three = t_combine[3:]
print(last_three)