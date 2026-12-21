# Python OOP Project – Employee Management System

## Project Introduction
Ye project Python OOP (Object-Oriented Programming) ka use karke banaya gaya hai.

Is project mein hum Person, Employee, Manager aur Developer ki details create aur display kar sakte hain.

## Classes Used in Project

### 1. Person Class
- Person ek parent class hai.
- Isme name aur age store karte hain.
- `display()` method se details print karte hain.

### 2. Employee Class
- Employee class Person class ko inherit karti hai.
- Isme name, age, employee ID aur salary store hoti hai.
- `super()` ka use karke Person class ka constructor call kiya hai.

### 3. Manager Class
- Manager class Employee class ko inherit karti hai.
- Isme name, age, employee ID, salary aur department store hota hai.
- `display()` method se manager ki details show hoti hain.

### 4. Developer Class
- Developer class bhi Employee class ko inherit karti hai.
- Isme name, age, employee ID, salary aur programming language store hoti hai.

## OOP Concepts Used

### 1. Class
Class ek blueprint ya design hoti hai jiske through objects create karte hain.

### 2. Object
Object class ka instance hota hai. Iske through class ke data aur methods access karte hain.

### 3. Constructor
`__init__()` ek special initializer method hai jo object create hone par automatically call hota hai aur initial values set karta hai.

### 4. Inheritance
Inheritance mein child class parent class ki properties aur methods use kar sakti hai. Isse code reuse hota hai.

### 5. Multilevel Inheritance
Jab ek class doosri class se aur teesri class doosri class se inherit karti hai, use Multilevel Inheritance kehte hain.

Example: Person → Employee → Manager

### 6. Hierarchical Inheritance
Jab multiple child classes ek hi parent class se inherit karti hain, use Hierarchical Inheritance kehte hain.

Example: Employee → Manager and Developer

### 7. Method Overriding
Jab child class parent class ke same method ko dobara define karti hai, use Method Overriding kehte hain.

### 8. super()
`super()` ka use parent class ke constructor ya methods ko call karne ke liye hota hai.

### 9. Encapsulation
Data aur methods ko ek class ke andar combine karna Encapsulation kehlata hai.

## Project Features

1. Create a Person.
2. Create an Employee.
3. Create a Manager.
4. Show Person Details.
5. Show Employee Details.
6. Show Manager Details.
7. Exit the Program.

## Python Functions Used

- `input()` – User se input lene ke liye.
- `print()` – Output display karne ke liye.
- `int()` – Age ko integer mein convert karne ke liye.
- `float()` – Salary ko float mein convert karne ke liye.
- `while True` – Menu ko continuously run karne ke liye.
- `if-elif-else` – Conditions check karne ke liye.
- `break` – Loop stop karne ke liye.

## Conclusion

Is project se maine Python OOP ke important concepts jaise Class, Object, Constructor, Inheritance, Method Overriding, super() aur Encapsulation ko practically samjha aur implement kiya hai.
