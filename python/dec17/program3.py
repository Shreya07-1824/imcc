#metacharacter

import re


#4Character classes
# text="Python123 Java456 C++"

# print(re.findall(r'[A-Z]',text))
# print(re.findall(r'[0-9]',text))
# print(re.findall(r'[A-Za-z]+',text))


# #5 grouping and alternation

# text="I like python and java"

# pattern=r"python|java|I"
# print(re.findall(pattern,text))


#grouping example

text="2025-12-16"
pattern=r"(\d{4})-(\d{2})-(\d{2})"
result=re.search(pattern,text)

if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))


#technique 1:word boundaries
text="cat category scatter cat"
print(re.findall(r'\bcat\b',text))#this matches complete word not category or scatter

#techniwue 2:greedy and non greedy matching

text="<p>hello</p><p>world</p>"
print(re.findall(r'<.*>',text))
print(re.findall(r'<.*?>',text))

#case sensitive matching
#technique3:

text="Python PYTHON python"
print(re.findall(r'Python',text,re.IGNORECASE))

#
text="Python is easy.Python is powerfull"
#search
print(re.search(r'Python',text))

#findall
print(re.findall(r'Python',text))

#replace
print(re.sub(r'Python','Java',text))

#split
print(re.split(r'\s+',text))

#5.3lookahead 
text="100USD,200INR,300USD"
pattern=r"\d+(?=USD)"
print(re.findall(pattern,text))

