mark1=int(input("mark1:"))
mark2=int(input("mark2:"))
mark3=int(input("mark3"))
mark4=int(input("mark4:"))
mark5=int(input("mark5:"))
totalmark= mark1+ mark2+ mark3+ mark4+ mark5
averagemark= totalmark/5
highestmark=mark1
lowestmark=mark1
mark= [mark1 ,mark2, mark3, mark4, mark5]
print (mark)
print ("mark average is", averagemark)
if mark5 > highestmark:
    highestmark= mark5
if mark4 > highestmark:
    highestmark = mark4
if mark3> highestmark:
    highestmark = mark3
if mark2> highestmark:
    highestmark = mark2
if mark1>highestmark:
    highestmark = mark1
print("highest mark is" ,highestmark)
if mark5 < lowestmark:
    lowestmark=mark5
if mark4 < lowestmark:
    lowestmark=mark4
if mark3 < lowestmark:
    lowestmark=mark3
if mark2< lowestmark:
    lowestmark=mark2
if mark1< lowestmark:
    lowestmark=mark1
print ("lowest mark is",lowestmark)
passed = 0
if mark1 >= 40:
    passed += 1
if mark2>= 40:
    passed+= 1
if mark3>= 40:
    passed+=1
if mark4>= 40:
    passed+=1
if mark5>= 40:
    passed +=1
print (passed , "students passed")
failed= 5 - passed
print (failed, "students failed")
passedpercent= (passed / 5) * 100
print (str(passedpercent)+"%", "of students passed")
difference = highestmark - lowestmark
print ("the difference between highest and lowest is", difference)
