#Simple Grade Calculator 📜📝👨🏼‍💻🧾📖🖊💯
#This program calculates the average grade of a student based on their scores in different subjects.

marks1 = float(input('Enter your marks here: '))

#Grading system
if marks1 < 0 or marks1 > 100:
    print("Invalid score! Please enter a number between 0 and 100.")
else:
  if marks1 >= 90:
    print('Very good!😊 You\'ve scored a Golden A+')
  elif marks1 >= 80:
    print('Great Job!😃 You\'ve scored an A+')
  elif marks1 >= 70:
    print('Congratulations!😁 Your grade is A')
  elif marks1 >= 60:
    print('Good effort!🙂 Your result is B')
  elif marks1 >= 50:
    print('You\'ve passed!😕 Your score is C')
  elif marks1 >= 40:
    print('Not good.😔 Youre score is D. Try hard next time.')
  elif marks1 >= 30:
    print('You\'ve failed!😞 Your score is E. Study harder next time.')
  else:
    print('You\'ve failed!😭 Your score is F. Try harder next time.')