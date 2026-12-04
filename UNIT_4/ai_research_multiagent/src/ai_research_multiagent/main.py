from researcher import researcher
from reviewer import reviewer
from summarizer import summarizer

print("enter the research topic")
input=input()
r1=researcher(input)
print("//////////////////////")
print("Ai_researcher")
print(r1)
print("//////////////////////")
print("Summarizer")
r2=summarizer(r1)
print(r2)   
print("//////////////////////")
print("Reviewer")
r3=reviewer(r1,r2)  
print(r3)   
