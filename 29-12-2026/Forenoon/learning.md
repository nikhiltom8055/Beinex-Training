# LLM Structured Outputs -- Learning Notes

## Overview



1.  Structured outputs from LLMs: Text vs JSON
2.  Prompting LLMs to generate structured JSON responses
3.  Pydantic fundamentals: BaseModel, field types and validation
4.  Handling invalid or incomplete LLM responses
5.  Information extraction from unstructured text


------------------------------------------------------------------------

## 1. Structured Outputs: Text vs JSON

Structured output means asking an LLM to return information in a
predefined format instead of unrestricted natural language.

**Plain text example:**

> Python is a high-level programming language. It is used in AI, web
> development, and data science.

**JSON example:**

``` json
{
    "language": "Python",
    "type": "Programming Language",
    "uses": ["AI", "Web Development", "Data Science"]
}
```

JSON stands for **JavaScript Object Notation**. It is a lightweight
data-interchange format used to store and exchange information between
applications.

  Feature           Plain Text         JSON
  ----------------- ------------------ ---------------------
  Format            Natural language   Key-value structure
  Readability       Human-friendly     Machine-friendly
  Data extraction   More difficult     Easier
  Validation        Difficult          Can be validated
  Automation        Less predictable   More suitable

JSON supports strings, numbers, booleans, arrays, objects, and null
values.

### Working with JSON in Python

Python provides the built-in `json` module.

``` python
import json

student = {
    "name": "Nikhil",
    "age": 22,
    "course": "Computer Science"
}

# Python dictionary to JSON string
json_data = json.dumps(student, indent=4)
print(json_data)

# JSON string to Python dictionary
student_data = json.loads(json_data)
print(student_data["name"])
print(student_data["age"])
```

  Function         Purpose
  ---------------- ---------------------------------------------
  `json.dumps()`   Converts a Python object into a JSON string
  `json.loads()`   Converts a JSON string into a Python object
  `json.dump()`    Writes a Python object to a JSON file
  `json.load()`    Reads JSON data from a file

------------------------------------------------------------------------

## 2. Prompting LLMs to Generate JSON

Prompting an LLM for JSON means writing clear instructions that guide it
to return information in a specified structure.

### Example prompt

``` text
Extract employee information and return the result in JSON format.

Required fields:
- name
- employee_id
- department
- salary

Return only valid JSON.
Do not include explanations outside the JSON.
```

### Important elements of a JSON prompt

1.  Clearly specify the task.
2.  Define the expected output format.
3.  Mention all required fields.
4.  Specify expected data types.
5.  Define how missing information should be handled.
6.  Instruct the model not to add unnecessary text.

### Practical example

**Input text:**

``` text
John works in the IT department.
His employee ID is EMP101.
His monthly salary is 35000.
```

**Expected JSON response:**

``` json
{
    "name": "John",
    "employee_id": "EMP101",
    "department": "IT",
    "salary": 35000
}
```

### Processing a simulated LLM response

``` python
import json

llm_response = '{ "name": "John", "employee_id": "EMP101", "department": "IT", "salary": 35000 }'

employee = json.loads(llm_response)

print("Employee Name:", employee["name"])
print("Employee ID:", employee["employee_id"])
print("Department:", employee["department"])
print("Salary:", employee["salary"])
```

This example simulates an LLM response. It does not make an actual LLM
API call.

------------------------------------------------------------------------

## 3. Pydantic Fundamentals

### What is Pydantic?

Pydantic is a Python library used for data validation and parsing. It
checks whether incoming data follows the expected structure, field
types, and validation rules.

Install it using:

``` bash
pip install pydantic
```

### BaseModel

`BaseModel` is the main class provided by Pydantic. Custom data models
inherit from it.

``` python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    course: str

student = Student(
    name="Nikhil",
    age=22,
    course="Computer Science"
)

print(student)
print(student.name)
print(student.age)
```

### Common field types

  Data type         Python annotation   Example
  ----------------- ------------------- ---------------------
  String            `str`               `"Nikhil"`
  Integer           `int`               `22`
  Float             `float`             `85.5`
  Boolean           `bool`              `True`
  List              `list[str]`         `["Python", "SQL"]`
  Dictionary        `dict`              `{"city": "Kochi"}`
  Nullable string   `str \| None`       `None`

### Example with multiple field types

``` python
from pydantic import BaseModel

class Employee(BaseModel):
    name: str
    age: int
    salary: float
    is_active: bool
    skills: list[str]

employee = Employee(
    name="John",
    age=25,
    salary=35000.50,
    is_active=True,
    skills=["Python", "SQL", "Django"]
)

print(employee.name)
print(employee.salary)
print(employee.skills)
```

### Field constraints using Field()

`Field()` allows additional validation rules.

``` python
from pydantic import BaseModel, Field

class Employee(BaseModel):
    name: str = Field(min_length=3)
    age: int = Field(gt=18, lt=60)
    salary: float = Field(gt=0)

employee = Employee(
    name="John",
    age=25,
    salary=35000
)

print(employee)
```

  Constraint       Meaning
  ---------------- -------------------------------
  `min_length=3`   Minimum 3 characters
  `gt=18`          Greater than 18
  `lt=60`          Less than 60
  `ge=0`           Greater than or equal to zero
  `gt=0`           Greater than zero

### Optional fields

A field with a default value can be omitted when creating the model.

``` python
from pydantic import BaseModel

class Employee(BaseModel):
    name: str
    department: str
    email: str | None = None

employee = Employee(
    name="John",
    department="IT"
)

print(employee)
```

`email: str | None` allows `None`, but the field is still required
unless a default value is provided. `email: str | None = None` allows it
to be omitted.

### Custom validation using field_validator

``` python
from pydantic import BaseModel, field_validator

class Employee(BaseModel):
    name: str
    age: int

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name cannot be empty")

        return value.strip()

employee = Employee(
    name=" John ",
    age=25
)

print(employee.name)
```

------------------------------------------------------------------------

## 4. Handling Invalid or Incomplete LLM Responses

LLM responses may contain invalid JSON syntax, missing required fields,
incorrect data types, empty values, extra text outside JSON, or values
that do not satisfy validation rules.

### Handling invalid JSON

``` python
import json

response = '{ "name": "John", "age": 25, "department": "IT", }'

try:
    data = json.loads(response)
    print(data)

except json.JSONDecodeError as error:
    print("Invalid JSON:", error)
```

The extra comma after `"IT"` makes the JSON invalid.

### Handling Pydantic validation errors

``` python
from pydantic import BaseModel, ValidationError

class Employee(BaseModel):
    name: str
    age: int
    department: str

response = {
    "name": "John",
    "age": "twenty",
    "department": "IT"
}

try:
    employee = Employee(**response)
    print(employee)

except ValidationError as error:
    print("Validation failed:")
    print(error)
```

Pydantic raises a `ValidationError` because `"twenty"` cannot be
converted into an integer.

### Handling missing fields with a default value

``` python
from pydantic import BaseModel

class Employee(BaseModel):
    name: str
    age: int
    department: str = "Not Provided"

response = {
    "name": "John",
    "age": 25
}

employee = Employee(**response)
print(employee)
```

### Handling missing fields with None

``` python
from pydantic import BaseModel

class Employee(BaseModel):
    name: str
    age: int
    department: str | None = None
```

### Combined JSON parsing and Pydantic validation

``` python
import json
from pydantic import BaseModel, ValidationError, Field

class Employee(BaseModel):
    name: str
    age: int = Field(gt=18)
    department: str
    salary: float = Field(gt=0)

llm_response = '{ "name": "John", "age": 25, "department": "IT", "salary": 35000 }'

try:
    data = json.loads(llm_response)
    employee = Employee(**data)

    print("Valid Employee Data")
    print(employee)

except json.JSONDecodeError:
    print("Invalid JSON response")

except ValidationError as error:
    print("Data validation failed")
    print(error)
```

### Processing workflow

1.  Receive the LLM response.
2.  Parse the JSON using `json.loads()`.
3.  Validate the data using a Pydantic model.
4.  Process the data if validation succeeds.
5.  Handle parsing or validation errors if it fails.

------------------------------------------------------------------------

## 5. Information Extraction from Unstructured Text

### What is unstructured text?

Unstructured text is information written in normal language without a
predefined format or structure.

Examples include emails, customer reviews, job descriptions, news
articles, chat messages, support tickets, and documents.

### What is information extraction?

Information extraction identifies important details from unstructured
text and converts them into structured data.

**Input text:**

``` text
Rahul is a 24-year-old Python Developer working at
ABC Technologies in Kochi.
```

**Structured result:**

``` json
{
    "name": "Rahul",
    "age": 24,
    "role": "Python Developer",
    "company": "ABC Technologies",
    "location": "Kochi"
}
```

### Common extraction tasks

  Task                Information extracted
  ------------------- ------------------------------
  Name extraction     Person names
  Date extraction     Dates and deadlines
  Email extraction    Email addresses
  Phone extraction    Contact numbers
  Entity extraction   People, companies, locations
  Salary extraction   Salary information
  Skill extraction    Technical skills

### Extracting information manually

``` python
text = "Rahul is a Python Developer. He works at ABC Technologies in Kochi. His monthly salary is 40000."

employee = {
    "name": "Rahul",
    "role": "Python Developer",
    "company": "ABC Technologies",
    "location": "Kochi",
    "salary": 40000
}

print(employee)
```

This example shows the target structure with values entered manually.

### Information extraction using Regular Expressions

Python's `re` module can find patterns in text.

**Extract an email address:**

``` python
import re

text = "Contact John at john@gmail.com for further information."

email = re.search(r'[\w.-]+@[\w.-]+\.\w+', text)

if email:
    print("Email:", email.group())
```

**Extract a phone number:**

``` python
import re

text = "Contact me at 9876543210"

phone = re.search(r'\b\d{10}\b', text)

if phone:
    print("Phone:", phone.group())
```

### Information extraction using an LLM

**Input text:**

``` text
My name is Arun. I am a Data Analyst working at
XYZ Solutions in Bangalore. I have 2 years of
experience and my salary is 45000 per month.
```

**Prompt:**

``` text
Extract the following information:
1. Name
2. Job role
3. Company
4. Location
5. Experience in years
6. Monthly salary

Return the result as valid JSON.
Use null for unavailable information.
Do not invent information.
```

**Expected JSON response:**

``` json
{
    "name": "Arun",
    "job_role": "Data Analyst",
    "company": "XYZ Solutions",
    "location": "Bangalore",
    "experience": 2,
    "monthly_salary": 45000
}
```

### Complete example -- Information extraction with Pydantic

``` python
import json
from pydantic import BaseModel, Field, ValidationError

class Employee(BaseModel):
    name: str
    job_role: str
    company: str
    location: str
    experience: int = Field(ge=0)
    monthly_salary: float = Field(gt=0)

llm_response = '{ "name": "Arun", "job_role": "Data Analyst", "company": "XYZ Solutions", "location": "Bangalore", "experience": 2, "monthly_salary": 45000 }'

try:
    data = json.loads(llm_response)
    employee = Employee(**data)

    print("Extracted Employee Information")
    print("Name:", employee.name)
    print("Role:", employee.job_role)
    print("Company:", employee.company)
    print("Location:", employee.location)
    print("Experience:", employee.experience)
    print("Salary:", employee.monthly_salary)

except json.JSONDecodeError:
    print("Invalid JSON")

except ValidationError as error:
    print("Invalid extracted information:")
    print(error)
```

This example simulates an LLM response. An actual LLM API call can be
connected separately.

------------------------------------------------------------------------

## 6. Combined Workflow

The concepts can be combined into one workflow:

``` text
Unstructured Input Text
        |
        v
       LLM
        |
        v
  Structured JSON
        |
        v
   JSON Parsing
   json.loads()
        |
        v
Pydantic Validation
    BaseModel
        |
        v
  Validated Data
        |
        v
Application Processing
```

If JSON parsing fails, handle `JSONDecodeError`. If the data does not
satisfy the model, handle `ValidationError`.
