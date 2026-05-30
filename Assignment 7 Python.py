{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "c3c69bd2-899c-4807-b183-071a2899e9d0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Top 5 Headlines:\n",
      "Voxel Space (s-macke.github.io)\n",
      "Anthropic surpasses OpenAI to become most valuable AI startup (qazinform.com)\n",
      "Openrsync: An implementation of rsync, by the OpenBSD team (github.com/kristapsdz)\n",
      "Pandoc Templates (pandoc-templates.org)\n",
      "Navier-Stokes fluid simulation explained with Godot game engine (myzopotamia.dev)\n"
     ]
    }
   ],
   "source": [
    "#Unit – Web Scraping (BeautifulSoup & Requests)\n",
    "#1. Send Request and Extract Top 5 Headlines\n",
    "import requests\n",
    "from bs4 import BeautifulSoup\n",
    "\n",
    "url = \"https://news.ycombinator.com/\"\n",
    "\n",
    "response = requests.get(url)\n",
    "soup = BeautifulSoup(response.text, \"html.parser\")\n",
    "\n",
    "headlines = soup.find_all(\"span\", class_=\"titleline\")\n",
    "\n",
    "print(\"Top 5 Headlines:\")\n",
    "for headline in headlines[:5]:\n",
    "    print(headline.get_text())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "b4cb5a70-df63-436c-8f0b-cdbe79cf3ffe",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Text: Learn more\n",
      "URL: https://iana.org/domains/example\n",
      "\n"
     ]
    }
   ],
   "source": [
    "#2. Extract All Hyperlinks (Text and URL)\n",
    "import requests\n",
    "from bs4 import BeautifulSoup\n",
    "\n",
    "url = \"https://example.com\"\n",
    "\n",
    "response = requests.get(url)\n",
    "soup = BeautifulSoup(response.text, \"html.parser\")\n",
    "\n",
    "links = soup.find_all(\"a\")\n",
    "\n",
    "for link in links:\n",
    "    text = link.get_text().strip()\n",
    "    href = link.get(\"href\")\n",
    "    print(\"Text:\", text)\n",
    "    print(\"URL:\", href)\n",
    "    print()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "f94278a4-5571-4375-8e76-45f2ab3cc1cf",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1 . Voxel Space (s-macke.github.io)\n",
      "2 . Anthropic surpasses OpenAI to become most valuable AI startup (qazinform.com)\n",
      "3 . Openrsync: An implementation of rsync, by the OpenBSD team (github.com/kristapsdz)\n",
      "4 . Pandoc Templates (pandoc-templates.org)\n",
      "5 . Navier-Stokes fluid simulation explained with Godot game engine (myzopotamia.dev)\n",
      "6 . Werner Herzog in conversation with Paul Cronin (2014) (fsgworkinprogress.com)\n",
      "7 . It Takes Two Neurons to Ride a Bicycle (fermatslibrary.com)\n",
      "8 . Zig: Build System Reworked (ziglang.org)\n",
      "9 . IXI's autofocusing lenses are almost ready to replace multifocal glasses (engadget.com)\n",
      "10 . Show HN: Helios – what plug-in solar could generate for any address in Britain (southlondonscientific.com)\n"
     ]
    }
   ],
   "source": [
    "#3. Scrape Titles of First 10 Items\n",
    "import requests\n",
    "from bs4 import BeautifulSoup\n",
    "\n",
    "url = \"https://news.ycombinator.com/\"\n",
    "\n",
    "response = requests.get(url)\n",
    "soup = BeautifulSoup(response.text, \"html.parser\")\n",
    "\n",
    "titles = soup.find_all(\"span\", class_=\"titleline\")\n",
    "\n",
    "for i, title in enumerate(titles[:10], start=1):\n",
    "    print(i, \".\", title.get_text())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "2bc65793-f7b3-470f-8cbd-770204e0c13a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Quote: “The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.”\n",
      "Author: Albert Einstein\n",
      "----------------------------------------\n",
      "Quote: “It is our choices, Harry, that show what we truly are, far more than our abilities.”\n",
      "Author: J.K. Rowling\n",
      "----------------------------------------\n",
      "Quote: “There are only two ways to live your life. One is as though nothing is a miracle. The other is as though everything is a miracle.”\n",
      "Author: Albert Einstein\n",
      "----------------------------------------\n",
      "Quote: “The person, be it gentleman or lady, who has not pleasure in a good novel, must be intolerably stupid.”\n",
      "Author: Jane Austen\n",
      "----------------------------------------\n",
      "Quote: “Imperfection is beauty, madness is genius and it's better to be absolutely ridiculous than absolutely boring.”\n",
      "Author: Marilyn Monroe\n",
      "----------------------------------------\n",
      "Quote: “Try not to become a man of success. Rather become a man of value.”\n",
      "Author: Albert Einstein\n",
      "----------------------------------------\n",
      "Quote: “It is better to be hated for what you are than to be loved for what you are not.”\n",
      "Author: André Gide\n",
      "----------------------------------------\n",
      "Quote: “I have not failed. I've just found 10,000 ways that won't work.”\n",
      "Author: Thomas A. Edison\n",
      "----------------------------------------\n",
      "Quote: “A woman is like a tea bag; you never know how strong it is until it's in hot water.”\n",
      "Author: Eleanor Roosevelt\n",
      "----------------------------------------\n",
      "Quote: “A day without sunshine is like, you know, night.”\n",
      "Author: Steve Martin\n",
      "----------------------------------------\n"
     ]
    }
   ],
   "source": [
    "#4. Extract Text Data with Related Information\n",
    "import requests\n",
    "from bs4 import BeautifulSoup\n",
    "\n",
    "url = \"https://quotes.toscrape.com/\"\n",
    "\n",
    "response = requests.get(url)\n",
    "soup = BeautifulSoup(response.text, \"html.parser\")\n",
    "\n",
    "quotes = soup.find_all(\"div\", class_=\"quote\")\n",
    "\n",
    "for quote in quotes:\n",
    "    text = quote.find(\"span\", class_=\"text\").get_text()\n",
    "    author = quote.find(\"small\", class_=\"author\").get_text()\n",
    "\n",
    "    print(\"Quote:\", text)\n",
    "    print(\"Author:\", author)\n",
    "    print(\"-\" * 40)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "fcd69c11-7854-4bcd-b23b-13679218ed45",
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
