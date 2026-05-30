{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "390a7ed3-f3d9-471c-984d-75798edcea4e",
   "metadata": {},
   "outputs": [],
   "source": [
    "#1. Decorator with Print Statements Before and After Function Execution"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "9671936f-54f7-43e3-bc53-dcc56e703a78",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Before function execution\n",
      "Hello World\n",
      "After function execution\n"
     ]
    }
   ],
   "source": [
    "def decorator(func):\n",
    "    def wrapper():\n",
    "        print(\"Before function execution\")\n",
    "        func()\n",
    "        print(\"After function execution\")\n",
    "    return wrapper\n",
    "\n",
    "@decorator\n",
    "def greet():\n",
    "    print(\"Hello World\")\n",
    "\n",
    "greet()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "14a4aa1d-228e-49e7-8e71-62ab7a4ede28",
   "metadata": {},
   "outputs": [],
   "source": [
    "#2. Decorator with Custom Message Before Calling Function\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "0abc14e6-c3f6-4d7c-9b4e-c1b7b19b3f1b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Calling the original function...\n",
      "Function executed\n"
     ]
    }
   ],
   "source": [
    "def custom_message(func):\n",
    "    def wrapper():\n",
    "        print(\"Calling the original function...\")\n",
    "        func()\n",
    "    return wrapper\n",
    "\n",
    "@custom_message\n",
    "def display():\n",
    "    print(\"Function executed\")\n",
    "\n",
    "display()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "668e7a7d-4cf9-42da-b362-94aeb8dd2033",
   "metadata": {},
   "outputs": [],
   "source": [
    "#3. Decorator to Log Function Name and Parameters"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "5711db8a-07d3-4b4a-bcb2-3f53f2b417dd",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Function Name: add\n",
      "Parameters: 10 20\n",
      "Result = 30\n"
     ]
    }
   ],
   "source": [
    "def log_details(func):\n",
    "    def wrapper(a, b):\n",
    "        print(\"Function Name:\", func.__name__)\n",
    "        print(\"Parameters:\", a, b)\n",
    "        return func(a, b)\n",
    "    return wrapper\n",
    "\n",
    "@log_details\n",
    "def add(x, y):\n",
    "    return x + y\n",
    "\n",
    "result = add(10, 20)\n",
    "print(\"Result =\", result)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "8a319779-b245-4288-9c12-d39a6ae2ce4c",
   "metadata": {},
   "outputs": [],
   "source": [
    "#4. Decorator to Measure Execution Time"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "4a0fedf7-5d3f-4c5b-b72f-735a990b4ff9",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Execution Time: 2.000509023666382 seconds\n"
     ]
    }
   ],
   "source": [
    "import time\n",
    "\n",
    "def timer(func):\n",
    "    def wrapper():\n",
    "        start = time.time()\n",
    "        func()\n",
    "        end = time.time()\n",
    "        print(\"Execution Time:\", end - start, \"seconds\")\n",
    "    return wrapper\n",
    "\n",
    "@timer\n",
    "def task():\n",
    "    time.sleep(2)\n",
    "\n",
    "task()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "e146db46-0c1c-4c24-9158-65058e10fe9f",
   "metadata": {},
   "outputs": [],
   "source": [
    "#5. Decorator to Check Admin User"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "10e75c08-57cf-415f-ac1e-518542979b2f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Welcome Admin\n",
      "Access Denied\n"
     ]
    }
   ],
   "source": [
    "def admin_required(func):\n",
    "    def wrapper(user):\n",
    "        if user == \"admin\":\n",
    "            return func(user)\n",
    "        else:\n",
    "            print(\"Access Denied\")\n",
    "    return wrapper\n",
    "\n",
    "@admin_required\n",
    "def dashboard(user):\n",
    "    print(\"Welcome Admin\")\n",
    "\n",
    "dashboard(\"admin\")\n",
    "dashboard(\"guest\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "51b3efe5-4318-4519-9110-98da60dcf692",
   "metadata": {},
   "outputs": [],
   "source": [
    "#7. Decorator Using *args and **kwargs"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 13,
   "id": "3c68d509-218e-477d-9d72-301ea04b4dc1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Before Execution\n",
      "Name: Ansh\n",
      "Age: 17\n",
      "After Execution\n"
     ]
    }
   ],
   "source": [
    "def message(func):\n",
    "    def wrapper(*args, **kwargs):\n",
    "        print(\"Before Execution\")\n",
    "        result = func(*args, **kwargs)\n",
    "        print(\"After Execution\")\n",
    "        return result\n",
    "    return wrapper\n",
    "\n",
    "@message\n",
    "def show(name, age):\n",
    "    print(\"Name:\", name)\n",
    "    print(\"Age:\", age)\n",
    "\n",
    "show(\"Ansh\", 17)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "5c31f3e3-e3c0-4c29-83a3-a39c1548acde",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
