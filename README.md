# Python-Assignment-2
Data Structures - List, Dictionary, Set  &amp; Conditional Statements 
# List (Creation, Modification and Access):  

**1. List Creation:*

a. Create a list named age_list with five integer elements. For eg., [24, 25, 26, 27, 28] 

**age_list=[24,25,26,27,28]**

b. Create a list named name_list with five string elements.  

**name_list=["Aswathy","Divya","Madhav","Revathy","Vajra"]**

**2. List Operations / Modifications:*

a. Append the string "Yazhini" to name_list. 

**name_list.append("Yazhini")**

b. Insert the element 30 at index 2 in age_list.  

**age_list.insert(2,30)**

c. Remove the string "Yazhini" from name_list. 

**name_list.remove("Yazhini")**

d. Pop the last element from age_list.  

**age_list.pop(5)**

e. Extend the age_list with additional ages [29, 30, 26]. 

**age_list.extend([29,30,26])**

f. Sort age_list in descending order. 

**age_list.sort(reverse=True)**

**print(age_list)**

g. Find Max age, Min age and sum of all ages from age_list.

**print("maximum age:",max(age_list))**

**print("minimum age:",min(age_list))**

**print("sum of age:",sum(age_list))**

**3. Accessing List Elements:*

a. Print the first element of name_list. 

**print("first element:",name_list[0])**

b. Print the last element of name_list. 

**print("Last element:",name_list[-1])**

c. Print the elements from index 2 to index 4 in name_list. 

**print(name_list[2:5])**

d. Print the elements of name_list in reverse order. 

**print(name_list[::-1])**

# Dictionary (Creation, Modification and Access):  

a. Create a dictionary named student_marks that maps the names of five students to their marks (use scale of from 0 to 100). 

**student_marks={
"Aarav":90, "Aditi":85,"Maanav":70,"Vinu":65,"Veena":95}**

b. Access and print the mark of a specific student, of your choice. 

**print("Veena Marks:",student_marks["Veena"])**

c. Add a new student "Janani" with a mark of 80 to the student_marks dictionary. 

**student_marks["Janani"] = 80**

d. Update the mark of any one older student to 82. 

**student_marks.update({"Aditi":82})**

e. Use the keys(), values(), and items() methods to print all keys, values, and key-value pairs in the student_marks dictionary.

**print(student_marks.keys())**

**print(student_marks.values())**

**print(student_marks.items())**

# Sets (Operations):  

a. Create a set called my_set with following values:    
['a','e','i','o','u','a','a','i'] 
Analyse the output and provide explanation for the same.  

**my_set={'a','e','i','o','u','a','a','i'}**

**A set is a collection of unique elements in Python that does not allow duplicate values. In the given values, 'a' appears three times and 'i' appears twice. When we create a set, Python automatically removes the duplicate values. Therefore, the output contains only five unique vowels: 'a', 'e', 'i', 'o', and 'u'.*

b. Attempt to change the value of my_set[4] = 's'. If code throws an error, provide 
an explanation. 

**This operation throws a TypeError. To add a new element or remove an existing element, we can use the add() and remove() methods.*

c. Create two sets:  

set1 with values: {1, 3, 5, 7, 9}  

set2 with values: {2, 3, 5, 8, 10} 

**set1={1, 3, 5, 7, 9}**

**Set2={2, 3, 5, 8, 10}**

d. Compute and print the union and intersection of set1 and set2. 

**print(set1.union(Set2))**

**print(set1.intersection(Set2))**

# Operators & Conditional Statements : 
(IF, ELIF, ELSE) 

* Performance Category Program:
  
1. Prompt user for Input. Score range should be from 0 to 10 (both inclusive).

   **score = int(input("enter your score (0 to 10):"))**
   
2. Find the performance category based on the input score using following criteria: 

a. Above Average:  Score greater than 7 

b. Average: Score between 4 and 7(both inclusive) 

c. Below Average: Score lesser than 4 

3. Output: Print the Performance category
  
5. Additional Step: You can give a prompt of your choice to each category.  
For eg: If score below average “Need to Improve your performance, consistent 
practice will lead to better results”. 

**if score >7: print("Above Average - Excellent performance! Keep it up.")**

**elif score >=4:
    print("Average - Good effort! Keep practicing, there's room for improvement")**
    
**else:print("Below Average - Need to Improve your performance, consistent practice will lead to better results")**
