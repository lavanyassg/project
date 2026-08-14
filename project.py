ranks = {"agastuma":70,"kamado":90,"hashibira":23,"tomioka":98.5,"geyomei":99.5,"sanemi":99}

print(ranks)

average = 99 *10 
print('the topper is:',max(ranks))
print('the one who is the last:',min(ranks))

print(ranks)
a = int(input('chose your favourite, like 1 for agastuma 2 for kamado and so on'))

if a == 1:
   print('you chose agastuma and the grade is B') 

elif a == 2:
   print('you chose kamado and the grade is A')

elif a == 3:
   print('you chose hashibira and the grade is F')

elif a == 4:
   print('you chose tomioka and the grade is A+')

elif a == 5:
   print('you chose geyomei and the grade is A+')

elif a == 6:
   print('you chose sanemi and the grade is A+')



