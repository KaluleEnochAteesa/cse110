grade = float(input('What is your grade percentage? '))
if grade >= 90:
    letter_grade = 'A'
elif grade >= 80:
    letter_grade = 'B'
elif grade >= 70:
    letter_grade = 'C'
elif grade >= 60:
    letter_grade = 'D'
else:
    letter_grade = 'F'
extra = ''
if grade >= 60:

    
    if grade < 90 or grade >= 60:
        last_digit = grade % 10
    if last_digit >= 7 and grade < 90:
        extra = '+'
    elif last_digit < 3:
        extra = '-'
print(letter_grade + extra)

if grade >= 70:
    print('Congrats, you pass the class!')
else:
    print('You need to improve your studies, sorry you did not pass :c')
    