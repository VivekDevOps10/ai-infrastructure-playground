Excellent work. I can already see one difference compared to Day 1—you are starting to **think in data structures** instead of just writing syntax. That is exactly what we want.

## Code Review (Senior Engineer Style)

### ✅ Good

You correctly used:

* Variables
* Lists
* List indexing
* `append()`
* Dictionaries
* Dictionary access using keys
* Adding a new key to a dictionary
* Printing complete objects

Everything works correctly.

---

### Production Improvements

#### 1. Variable Naming (PEP 8)

Instead of

```python
Person = {
```

use

```python
person = {
```

Reason:

Variable names should be lowercase.

Uppercase is generally reserved for constants or class names.

---

#### 2. Better List Name

Instead of

```python
model = [...]
```

prefer

```python
models = [...]
```

Because it stores multiple models.

---

#### 3. Consistent Dictionary Keys

Instead of

```python
"Company"
```

use

```python
"company"
```

Keep keys lowercase.

```python
person["company"] = "WNS"
```

---

#### 4. Don't Hardcode Last Index

Instead of

```python
print(model[4])
```

You could write

```python
print(model[-1])
```

Why?

Because tomorrow the list might contain 20 models.

`-1` always means "last element."

We'll learn negative indexing properly later.

---

# Overall Review

For a beginner in Python,

**9.5/10**

Excellent.

---

# GitHub Notes

(Create a file like:)

```
journal/day-01-notes.md
```

---

# Day 1 – Part 1 & Part 2 Learning Notes

## AI Platform Engineer – 100 Day Journey

### Date

```
Day 1
```

---

# Part 1 – Python Fundamentals

## Topics Covered

* What is Python?
* Variables
* Data Types
* Strings
* Numbers
* Boolean values
* print()
* f-Strings
* Variable Naming
* PEP 8 Basics

---

## What I Learned

### Variables

Variables store data in memory.

Example

```python
name = "Vivek"
```

Variables are references to values rather than containers themselves.

---

### Strings

Strings are text enclosed in quotes.

```python
city = "Bhopal"
```

Python distinguishes between strings and variable names.

```
city
```

means variable

while

```
"city"
```

means the literal word city.

---

### Data Types

Learnt the difference between

* str
* int
* float
* bool

Examples

```python
name = "Vivek"

age = 37

salary = 12.5

is_active = True
```

---

### Boolean

Boolean values represent True or False.

Important learning:

```
True
```

is a Boolean

while

```
"True"
```

is just text.

---

### print()

Learnt the difference between

```python
print(city)
```

and

```python
print("city")
```

---

### f-Strings

Learnt variable substitution.

Example

```python
print(f"My city is {city}")
```

Python replaces

```
{city}
```

with the value stored in the variable.

---

### Professional Coding Style

Learnt

* Proper spacing
* Meaningful variable names
* Following PEP 8
* Readable formatting

---

# Part 2 – Lists & Dictionaries

## Topics Covered

* Lists
* Dictionary
* Indexing
* append()
* Accessing Dictionary Keys
* Adding New Dictionary Keys

---

## What I Learned

### Lists

A list stores multiple values in order.

Example

```python
models = [
    "llama",
    "chatgpt",
    "gemini"
]
```

---

### Indexing

Python starts counting from

```
0
```

Example

```python
models[0]
```

returns the first item.

---

### append()

Used to add a new item to the end of a list.

Example

```python
models.append("claude")
```

---

### Dictionaries

Dictionary stores data as

```
Key → Value
```

Example

```python
person = {
    "name": "Vivek",
    "city": "Bhopal"
}
```

---

### Accessing Values

```python
person["name"]
```

returns

```
Vivek
```

---

### Adding New Keys

```python
person["company"] = "WNS"
```

creates a new key-value pair.

---

### List of Dictionaries

Learnt that APIs, Kubernetes, AWS SDKs, and JSON commonly use

```python
[
    {
        ...
    },
    {
        ...
    }
]
```

This pattern is used throughout backend development.

---

# Connection to AI Platform

Today's learning directly relates to

* FastAPI Request Body
* JSON Payloads
* API Responses
* Kubernetes Configurations
* AWS SDK Responses
* LLM Responses
* Chat History Storage
* Configuration Management

These concepts will be used throughout the remaining 98 days.

---

# Key Takeaways

✅ Variables hold references to values.

✅ Strings are enclosed in quotes.

✅ Data has different types.

✅ f-strings provide readable string formatting.

✅ Lists store ordered collections.

✅ Dictionaries store key-value pairs.

✅ JSON closely maps to Python lists and dictionaries.

---

# Interview Questions (Part 1)

### Basic

1. What is Python and why is it popular?
2. What is a variable?
3. Explain the difference between `=` and `==` (we'll cover `==` in detail soon).
4. What are the built-in data types in Python?
5. What is the difference between `True` and `"True"`?
6. What is the difference between `print(city)` and `print("city")`?
7. Why are f-strings preferred over string concatenation?

### Intermediate

8. What are the advantages of Python for DevOps and AI Platform Engineering?
9. What are PEP 8 guidelines?
10. What happens internally when a variable is assigned?

---

# Interview Questions (Part 2)

### Basic

1. What is a list?
2. What is a dictionary?
3. Why does Python start indexing from 0?
4. What does `append()` do?
5. What is the difference between a key and a value?
6. How do you access a dictionary value?
7. How do you add a new key to a dictionary?

### Intermediate

8. When should you use a list instead of a dictionary?
9. Explain the relationship between JSON and Python dictionaries.
10. Why are dictionaries heavily used in REST APIs?
11. Give examples of where lists and dictionaries are used in Kubernetes, AWS, or Terraform.
12. Explain a "list of dictionaries" with a real-world DevOps example.

---

# Senior Engineer Notes

These are the habits I want you to carry forward:

* Write readable code before writing clever code.
* Choose meaningful variable names (`models`, `person`) over vague ones (`x`, `data`).
* Keep dictionary keys lowercase and descriptive.
* Avoid hardcoded indexes when a relative index (like `-1`) is more robust.
* Always ask yourself: *"What real-world object does this variable represent?"* That mindset makes backend code much easier to design.

---

