{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "82f72164-fa25-46de-b751-5e90324d7d2f",
   "metadata": {},
   "outputs": [],
   "source": [
    "#1. Iterator from a List Using While Loop and next()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "3d42afeb-91f1-471e-9414-d4f2a8cde20a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "10\n",
      "20\n",
      "30\n",
      "40\n",
      "50\n"
     ]
    }
   ],
   "source": [
    "numbers = [10, 20, 30, 40, 50]\n",
    "\n",
    "it = iter(numbers)\n",
    "\n",
    "while True:\n",
    "    try:\n",
    "        print(next(it))\n",
    "    except StopIteration:\n",
    "        break"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "d4dc7d98-8546-4d1b-a391-55d11e020392",
   "metadata": {},
   "outputs": [],
   "source": [
    "#. Calling next() More Times Than Available Elements"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "d810d25b-1381-4b3f-9e56-8b372e50999b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1\n",
      "2\n",
      "3\n",
      "No more elements in iterator\n"
     ]
    }
   ],
   "source": [
    "numbers = [1, 2, 3]\n",
    "\n",
    "it = iter(numbers)\n",
    "\n",
    "print(next(it))\n",
    "print(next(it))\n",
    "print(next(it))\n",
    "\n",
    "try:\n",
    "    print(next(it))\n",
    "except StopIteration:\n",
    "    print(\"No more elements in iterator\")\n",
    "    "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "277b0c7f-a14d-4f85-b9f5-e12dadcf7314",
   "metadata": {},
   "outputs": [],
   "source": [
    "#3. Iterate Over an Iterator Using a For Loop"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "24cef560-74f3-46c6-ad0e-5897fb04c944",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Ansh\n",
      "Rahul\n",
      "Amit\n",
      "Sakshi\n"
     ]
    }
   ],
   "source": [
    "names = [\"Ansh\", \"Rahul\", \"Amit\", \"Sakshi\"]\n",
    "\n",
    "it = iter(names)\n",
    "\n",
    "for item in it:\n",
    "    print(item)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "cc5b58fd-a2a4-46ab-b4f1-960964908403",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1\n",
      "2\n",
      "3\n",
      "4\n",
      "5\n"
     ]
    }
   ],
   "source": [
    "#4. Iterator Using range() and next()\n",
    "it = iter(range(1, 6))\n",
    "\n",
    "print(next(it))\n",
    "print(next(it))\n",
    "print(next(it))\n",
    "print(next(it))\n",
    "print(next(it))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "2c107841-56f6-4aeb-aa83-5662aaaf2e91",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Apple\n",
      "Mango\n",
      "Banana\n",
      "Iteration Completed\n"
     ]
    }
   ],
   "source": [
    "#5. Manually Traverse List Using iter() and next()\n",
    "fruits = [\"Apple\", \"Mango\", \"Banana\"]\n",
    "\n",
    "it = iter(fruits)\n",
    "\n",
    "try:\n",
    "    while True:\n",
    "        print(next(it))\n",
    "except StopIteration:\n",
    "    print(\"Iteration Completed\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9b641c9d-88e1-4299-bcb7-d116262c87cb",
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
