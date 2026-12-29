# What is Python

When python code gets compiled, it does not go down to something like **machine code** like C code does. Instead, it gets converted into something called **bytecode**. When the **bytecode** file is created, it gets an extension of `.pyc`.

Once the `.pyc` file is *created*, it then is ran by the **python virtual machine**. This is another piece of software that actually runs the python code of the `.pyc` file since this will than turn that into **machine code** the CPU can understand.

## Creating a file

To actually create a python file, make a file that ends with the extension `.py`. For example, `main.py`.

## Commits

These are used when wanting to write come detail about how something works   or what something should do without it actually affecting the output since the compiler will ignore this code. This make the code more understandable and more readable to others who need to review/work on it.

This is made by putting a # as the first thing followed by any other text. For example, `# this is a sample`.  This does not have to be the first thing in the line though to work. For example, `print("Hi") #hi again` will also still be a valid commit.

## Display content to screen

To display anything to the screen, python has a special function called `print()`. This is something called a built in function meaning that when python is installed it automatically comes with it and does not have to be hand made each time by each user. 

To display text to the screen, the words must be wrapped inside a pair of single or double quotes and all placed inside the parentheses (this is called a **string**). For example, `print("Hello, world!")` or `print('Hello, world!')` will display the message "Hello, world" to the terminal.

### What is a function

Going more into functions like the `print()`, these are things were some input is given and some output is given back. For example, a coffee machine just need coffee beans poured into it and the start button needs to be clicked. How the coffee machine actually makes the coffee is not the users concern, they just care about the output which is actual coffee to drink.

There are three different ways to categorize functions:

#### Built in functions

These are ones that when installing the python language automatically come with it. This means that a user can call these at any time and in any place and they will always work. Some examples of that is the `print()`, `len()`, and `input()` functions.

#### Third party libraries

These do not come with the python language when installing it, but these are also not made by the current user either. Instead, these are functions made by someone else that have to be installed onto the current system. This is basically downloading someone else's python code files onto the current system to use in personal python files being made.

These are usually called **libraries** since when downloading it will most likely not be just one file. Instead it will be many files being downloaded with many functions made by someone else that the user can now use. Some examples are **libraries** like pandas and numpy.

#### User defined functions

These are functions made by the current user as they need specific functions made to be done a certain way.

## Special characters 

There are some characters in python that have special meanings. For example, if wanting to actually print out "Hello" with the quotes included, that will not work with the `print()` function. Reason being this will confuse the program and make it think the user is trying to print two different sets of text inside the same function call.

To actually get that double or single quote inside there is when **escape sequences** need to be used. This is done with the help of the special backslash character. First put the backslash character followed by the requested special character. For example, `print("\"Hello, world\"")` will print out "Hello, world" with the quotes included. The same rule applied when wanting display a single quote or backslash.

There are also other special characters with other meanings as well. For example, `\n` will tell the program to add a newline at the end of the text so the next thing displayed appears on a different line. Another one is `\t` which will automatically add a tab spacing to the text. For example, `print("\tHello, world\n")` will add a tab of spacing to the beginning of the line and then once done add a newline at the end of that text.

## Multi line string 

There is a way to write a string of text across multiple lines without having to make multiple `print()` calls. This is done by using triple """. Write text between that like normal, but it will now save it exactly as it is formatted. For example, instead of having to write out the newline **escape sequence** each time, it can just be done manually.

```python
print("""This is some text
That goes to the
Next line""")
```

# Variables

A variable is a name that holds the assigned data to it so it can be referenced later on by that name.

### Creating a variable

To create a variable, create a name and use the equal sign to give it a value. For example, `name = "Jack"` or `age = 20`.

## How variables work in memory

When a variable is assigned a value in Python, unlike a primitive variable in a language such as C, it does not directly hold the value in memory. Instead, a variable name is used to reference an *object* in memory.

In CPython, an object contains a common structure known as the **PyObject header**, along with additional data specific to the object's data type. The **PyObject header** contains the reference count and type pointer.

For example, an integer object is known internally as a **PyLongObject**, which contains the PyObject header and integer-specific data.

```python
x = 1000
y = 2000
```

Under the hood this looks like

```mermaid
flowchart LR
    X["Variable x"] --> A
    Y["Variable y"] --> B

    subgraph A["Integer Object (PyLongObject)"]
        direction TB
        subgraph AH["PyObject Header"]
            A1["Reference Count"]
            A2["Type Pointer"]
            A1 ~~~ A2
        end
        subgraph AD["Integer Data"]
            A3["Metadata: Positive, 1 Digit"]
            A4["Numerical Data: 1000"]
            A3 ~~~ A4
        end
        AH ~~~ AD
    end

    subgraph B["Integer Object (PyLongObject)"]
        direction TB
        subgraph BH["PyObject Header"]
            B1["Reference Count"]
            B2["Type Pointer"]
            B1 ~~~ B2
        end
        subgraph BD["Integer Data"]
            B3["Metadata: Positive, 1 Digit"]
            B4["Numerical Data: 2000"]
            B3 ~~~ B4
        end
        BH ~~~ BD
    end

    subgraph C["Integer Type Object"]
        direction TB
        C1["Data Type: int"]
        C2["Supported Operations"]
        C3["Methods"]
        C4["Memory Management"]
        C1 ~~~ C2 ~~~ C3 ~~~ C4
    end

    A2 --> C
    B2 --> C

    style A2 fill:#2563eb,color:#fff
    style B2 fill:#2563eb,color:#fff
    style C fill:#059669,color:#fff

```

### PyObject Header

The **PyObject header** contains two pieces of information common to CPython objects:

- <u>Reference Count</u>: Keeps track of how many references exist to the object in memory. As references are added or removed, the reference count generally increases or decreases. When the reference count of an ordinary object reaches zero, it is deallocated from memory by the **garbage collector**.
- <u>Type Pointer</u>: Stores a memory address that points to another object in memory known as a *type object*. This object defines the data type, what operations can be performed, what methods are available, and how objects of that type are managed in memory.

> In the example above, although variables x and y reference two separate integer objects, their type pointers point to the same integer type object. This eliminates the need to store the same type information and functionality within every individual integer object.

### Object-Specific Data

In addition to the PyObject header, an object contains data specific to its data type. For an integer object in CPython 3.12, this consists of two components:

- <u>Metadata</u>: Contains information about how the numerical data should be interpreted, including whether the integer is positive, negative, or zero and how many internal digits are used to represent it.
- <u>Numerical Data</u>: Contains the numerical magnitude of the integer itself.

> Side note: Internal digits are not the same as decimal digits. CPython typically uses 30 bits per internal digit, which means that both `1000` and `2000` require only one internal digit.

The PyObject header, metadata, and numerical data are not separate Python objects. They are all components of the same integer object in memory. However, the type object that the type pointer references is a separate object in memory.

> Side note: While all CPython objects share the common PyObject header, the structure of their object-specific data differs depending on the data type. The diagram above is a simplified representation of an integer object in CPython 3.12.

###  Using print function

One way to see the value of a variable is to print it out using the built in `print()`. This is done by just putting the variable name inside the function as an input.

There is also a way to be more descriptive with this by typing out a string and still putting in the value to print. This is done by using the double quote and just at the start of the quotes put the letter f (this is called an **f-string**). Inside the double quotes type out text like normal and to add the variable to it put a pair of curly braces and the variable name inside it.

Another, but more basic way, to do it is adding a string then comma separating the variable name and then adding another comma to add another string if needed and repeat the cycle.

> When comma separating the values using the basic way it will auto add spaces between each thing broken by the commas.

```python
name = "Jack"
age = 20
print(name, age) # Just print out both values
print(f"My name is {name} and age is {age}.") # f-string
print("My name is", name, "my age is", age) # Basic print
```

# Getting user input

To get input from a user, use the built in `input()` function.

This function call will make the program wait until user input it received from the user and once it has then it will continue running as normal. The most basic way to use this is to just call the function without any input like `input()`. However, this is very confusing since it will make it hard for a user to know when or what they should input.

To make the input function more descriptive, put as a parameter a string inside like `input("Enter name: ")` and that will be displayed to the user so they know when and what to give input.

Once the input it entered, but not assigned to a value it will be discarded by the program so it cannot be referenced in the future. To keep the value given by the user this needs to be assigned to a variable. This is done the exact same way as creating a variable, but instead of assigning it a value by hand assign it equal to the function call. For example, `name = input("Enter name: ")` then do `print(name)`.



## Dynamic vs Static values

When assigning or getting input for variables, there are two ways to categorize these as **static** or **dynamic**.

### Static

A variable is considered **static** if the value assigned to it is *hard coded* meaning the programmer gave the specific value themselves like `name = "Jack"` and the only way this would change in value is if the programmer changes the value themselves. No matter how many times this program is ran, that variable name will always have the exact same value.

### Dynamic

A variable is considered **dynamic** if the value given it it is not hard coded since it can be different per time the program is ran. For example, when getting the input of a user name, someone can enter a different name each time and this will be reflected in the program.

# Data Types

A **data type** is a way to describe what a variable is, what operations can be done on it, etc. There are many different data types in python like: *bool*, *str*, *none*, *float*, and *int* for True/False values (literally), strings, keyword **none**, decimal numbers, and integers respectfully.

The way the data type for a variable is determined is by the value it is currently assigned. For example, `x = True` will have the representation of:

- The label reference in memory will be "x"
- The value that is held is true
- The data type will be bool

### Breaking down types

There are three ways to group data types

#### No value

This is only one data type with it being the *none* type when a value is assigned the keyword **none**.

#### Single value

This can only hold one data value. These are data types like *int*, *float*, *bool*, and *str*.

### Multi value types

This single data type can hold more than one value and these are things like *list*, *dict*, *set*, and *tuple*. These are considered data structures or collections.

### Dynamic Language

Unlike other languages like C where once a variable has its data type specified it cannot be changed no matter what, python is different. A variable can be given one value like true so it then has the type of bool, but in the next like be assigned a number like 50 and now have the data type of int. This is one of the biggest things python has different compared to other languages.

### Value in memory

In memory, since variables only exist as long as they have one reference, if the variable gets assigned a different data type then it had before then one reference to that object is removed by the **garbage collector**.

```mermaid
flowchart LR
    subgraph N["Namespace"]
        x["x"]
    end
    subgraph H["Heap memory"]
        jack["str object: 'Jack'"]
        fifty["int object: 50"]
    end
    x --> jack
    style jack fill:#dcfce7,stroke:#16a34a,color:#14532d
    style fifty fill:#f1f5f9,stroke:#94a3b8,color:#475569
```

The new object version of this can still be referenced by the same variable name, but it will have a different memory address. This can be seen using the built in function `id()`. Put a single variable in and this will return an integer of the memory location of the variable.

Another built in function that can be used is the `type()`. This also takes one parameter and will return a string representation of what the data type of that object is.

This change will happen even if two variables reference the same integer object in memory because anything of the object type is considered **immutable**. This means once that variable is assigned that value, in memory it cannot be changed unless that variable no longer references that object and instead references the new object. This can be seen in the following example:

```python
x = 50
y = x

print(f"x ID = {id(x)}")
print(f"y ID = {id(y)}")
print(f"x = {x}")
print(f"y = {y}")

x = 650

print(f"x ID = {id(x)}")
print(f"y ID = {id(y)}")
print(f"x = {x}")
print(f"y = {y}")
```

However, it is important to know that not all python object are considered **immutable**. Types that do not follow that behavior are called **mutable** objects meaning if it gets a new value from its old one this does not dereference the old object and instead just updates the value.

> [!TIP]
>
> The **garbage collector** is how memory is managed automatically for the user. This will remove object from memory that no longer have an references to it unlike C where this is all done manually.

> [!NOTE]
>
> Due to python being a dynamic language, this does contribute to the slowness of the language.

# Functions

These are ways to pass data into something and get a new value out of it.

## Function Types

There are three different ways to categorize these:

### Standalone

These are functions that just work on their own and require no previous setup of anything. Two examples are the `type()` and `print()` function.

### Method of class

These are functions that require setup of another object to be used at all since they belong to that data type only. Once an instance of that data type is created then it can use the data from it. For example, the `upper()` and `replace()` methods of the string data type.

### Operations

These are special operations that happen when using symbols like +, -, >, etc that happen behind the scene.



## Where functions come from

1. <u>Standard library</u>: This means when installing python itself, these functions are predefined and created by someone else so they just have to be called by the programmer like `print()`. There can also be class specific ones like the `upper()` for all variables that are the *str* type. Another example is the `abs()` function from the math module. Even though that needs to be imported, it is still part of the standard library and not a third party one.
2. <u>Third party libraries</u>: These does not come predownloaded when installing python. Instead, these are downloaded on the side and once done then a bunch of predefined functions and custom data types can be used without having to make them still. Some examples are numpy, tensorflow, pandas, etc.
3. <u>Custom functions</u>: these are functions made by the programmer to do specific things needed no other places can provide. For example, creating a function to calculate the number of times salt falls from the sky which is a random function most likely never created before.

###  Methods vs functions

When it comes to methods, they have the syntax of `VariableName.function(parameters)` and this makes it so the function call is applied to that object instance specifically.

When it comes to functions, these just need to have their name called and are considered standalone since they do not depend on an object to be created to be used. They are called like `FunctionName(parameters)`.

<u>Examples</u>

A built in standalone function is the `len()` that takes a single parameter which will return the number of items (number) in the variable. For example, this will not work on a number since there is nothing to actually count, but putting a string inside it will return the number of characters inside the string.

A class method (function) will be the `upper()` method that is part of the string class. When this is called on a string variable. This returns a version of the string that has all upper case letters.

```python
name = "Jack"
x = 50

print(len(name)) # returns 4
print(len(x)) # causes error and stops program

temp = name.upper() # returns JACK as string
print(temp)

tempTwo = x.upper() # Method not part of integer class
```

> [!TIP]
>
> The integer version of `len()` is called `bit_length()` that is a method off the integer class. This does not take any parameters and it returns the number (in int form) of bits needed to store that number.

# String Functions

There are different categories of string functions which are: types, math, transformations, cleaning, searching, and validation.

## Types

The built-in function `type()` mentioned before will take in a single parameter. This will return, as a string, the data type the variable is.

The function built-in function `str()` will convert any other data type into a string representation of it. For example, if trying to add two strings together it will combine them into one string, but can only be done if both variables are the string type.

```python
age = 20
print(age) # All good
sentence = "My age is"
print(sentence + age) # causes error since age is an int
print(sentence + str(age)) # now works since both are strings
```

##  Math

The first built-in function is the `len()`. This is used to count how many characters in the string. For example, this is good for checking if a passwords meets a minimum length. This returns the length of the string back as an int.

 There is a string specific method called `count()`. This takes in a single parameter of a string. This will return how many times, in an int, that specific word appears in the string. For example, if wanting to see if any unwanted characters are in the string.

> [!IMPORTANT]
>
> This method call is case sensitive.

```python
text = """
Internet is good
Internet is nice
internet is fast
"""

print(text.count("Internet")) # Returns 2
```

## Transformations

 There is a string specific method `replace()` that will change all of a specific type of string/character into another specified value. This does NOT change the instance of the current string and just returns a new version of the string. To use this it will take two parameters:

1. The string/character to replace
2. What to replace the string/characters with

> [!IMPORTANT]
>
> This is case sensitive.

```python
date = "10/20/30"
date = date.replace("/", "-")
print(date) # Now is 10-20-30
```

###  Method Chaining

A topic called <u>method chaining</u> is when than one method is called on the same instance variable at a time. For example, `text.replace("x", "y").replace("c", "g")`.

The way this is evaluated is from left to right. With the result from the previous method call being given to the next method call in the chain. In the example above:

1. Get the string from the variable name "text"
2. Replace all instances of x with y and return string to next method call
3. Take that new string and replace all c with g

### Operator

The symbol like +  can be used on functions to do special things with them.

Adding together two string will do concatenation between the two strings. For example, `FullName = first + last`. 

> [!NOTE]
>
> This does not auto add a space between the two strings.

### F-Strings

When printing information, instead of doing it the complicated way with the `print()` of having to add multiple + or comma separated variables, there is a better way to do this with <u>f-strings</u>.

To use <u>f-strings</u>, use the print function like normal but inside it put a pair of parenthesis and just outside that string put the letter f. Now type a string out like normal inside it, but when wanting to put a value inside the string, just put a pair of curly braces inside and inside those the variable name. For example, `print(f"My name is {VariableName} and more")`.

This is useful to do even more complex data manipulation like doing whole operations on the variable just inside the curly braces and the data.

Another big this helps with is auto converting the non-string values into string versions. For example:

```python
age = 20
name = "Jack"
inSchool = True

print(f"My name is {name} and age is {age} and it is {inSchool} I go to school")
```

> [!NOTE]
>
> To put a pair of curly braces inside either use the escape sequence of \ to put where ever in the sentence or just put another pair of curly braces inside 

### String spliting

There is a way to break up a string into separate ones. This is typically done to extract values from a string. For example, if a string was a birthday, it can be broken down by the / to extract the three separate values from it and do something with them.

The `split()` method will do this. This will take one parameter with that being a string of what to separate the string by. This will return a **list** (an array in C).

```python
x = "This is a silly thing - here - with me"
result = x.split("-")
print(result) # returns --> ['This is a silly thing ', ' here ', ' with me']
```

### String repeating

Say there is a particular string that needs to be repeated multiple times like the word "ha". Instead of having to type it out each time, use the * operator. For example, instead of typing out "ha" 20 times, just do `"ha" * 20` and this is the same thing. Not only does it save time, but it is also cleaner to look at.

## Extraction

There are times when extracting specific parts of a string is needed, but it does not need to be broken down either like the `split()` method. For example, wanting to see where the first instance of a particular word occurred.

To python, it does not see a string as a single thing, it sees a string as individual characters. Each character in a string has a position (called *index*).

Indexing has a positive and negative side. The positive size will start from left to right with the first character in the string being in index 0 to the $n-1$ character.

One way python is unique is it allows negative indexing. This starts from $-1 \text{ to } n$ and this will iterate through the list from right to left.

To use indexing, type the variable name followed by a pair of brackets. Inside, put the index requested. The syntax looks like `Varable[index]`.

> [!CAUTION]
>
> Negative indexing does not work exactly as it looks. Secretly, when using a negative number, python will take that value and add the length of the object from that.
>
> For example, the size of a string is 5. Getting index -3 would actually look like $-3 + 5 = 2$.

### Slicing

Instead of getting just one character from a string, there is a technique called *slicing*. This is when a range of values is obtained instead of just a single one. The returned value is a new instance of that string, but with the specified values.

The syntax for this is still the pair of brackets next to the variable. Inside, it will have the starting index to copy from then place a colon inside it followed by the index to stop coping from. This looks like `Variable[Start Number: End number]`.

>  [!IMPORTANT]
>
>  The final number in the slice is NOT inclusive. This means it will copy all values UP to that point but not including that final point.

> [!IMPORTANT]
>
> The slicing must follow the below rule or else it will just return an empty object
> $$
> P_{\text{start position}} \ngeq P_{\text{end position}}
> $$

> [!NOTE]
>
> An end position does not need to be specified. If the start is given and no end then it will auto copy from the specified start all the way to the end of the object. The colon still needs to be there to separate everything. Vice versa can be applied to omit the start and specify an end.
>
> > [!TIp]
> >
> > To have a negative starting position and copy the rest of something, omit the ending position. 

```python
x = "hello"
y = x[0:4] # Has value 'hell'
z = x[-3:-1] # Has value 'll'
a = x[-3:0] # Has value '' since under the hood this becomes x[2:0] which breaks the rule
b = x[-3:] # Has value 'llo' since under the hood this becomes x[2:]
print(y)
print(z)
```

### Skipping

When slicing, there is a way to specify how many characters to jump before copying the next piece of data. This is done by adding another colon at after the ending position and putting a number there. This looks like `Variable[Start:End:Skip]`.

For example, doing `x[0:10:2]` will not get all indexs from 0 - 9, instead it will only get 0, 2, 4, 6, and 8.

```python
text = "Hello, Friend"
print(len(text))
x = 0

for i in text: # Will be talked about later
    print(f"{i} = {x}")
    x+=1

result = text[0:len(text):2]
print(result)
```

If no step value is given then it automatically is one.

## Cleaning

There are times when spacing needs to be removed from a string. This is where three methods called `lstrip()`, `rstrip()`, and `strip()` come in. They will remove specified content from the string. By default, they remove whitespace. If a specified thing is passed into it then it will remove that from it.

This returns a new instance of that text with the new modifications.

These methods do NOT search the entire string. Instead, they will remove characters UNTIL it encounters a character not specified. The left specified one starts from left to right. The right specifying one goes from right to left. The general one goes left and right.

```python
text = " XY -This is a nice XY thing XY"

text = text.strip("XY") # This does not remove the first XY because it enounters a space first, but it does remove the right XY. Middle XY is kept.

print(text)
```

> An example use case of this is checking if text has extra white space. For example, if the input obtained should be "Engineering" which should be 11 characters only. However, if they added spaces to there something like `print(len(text.strip()))` can be done and it will show if there are any extra whitespaces in the text.

### Case Conversion

There are times when text need to follow a specific set of rules like all upper case or all lower case. For that, there are methods to do this called `upper()` and `lower()` that converts all letters in the string to upper or lower case. This will return a new instance of that string back.

When people do thing we are fine, they should realize the weapons are not always physical. They are the dead that should never come back to life. The small people who think they realize the small times people should be able to think.

The movies are a good thing to see

## Word Searching
