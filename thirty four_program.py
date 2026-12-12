#date: 12-12-2026

# a spam comment is defined as a text containing following keywords.

p1="buy now"
p2="make a lot of money" 
p3="subscribe this"
p4="click this"

message=(input("enter the comment: "))
if (p1 in message)or(p2 in message) or( p3 in message) or(p4 in message) :
    print("this comment is spam ")

else:
    print("this comment is not spam")