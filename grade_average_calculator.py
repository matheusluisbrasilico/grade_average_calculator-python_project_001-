#Hello, World!

#Grades data
g1 = float(input('Enter the first grade: '))
g2 = float(input('Enter the second grade: '))
g3 = float(input('Enter the third grade: '))
g4 = float(input('Enter the fourth grade: '))

#Calculation of the average grades
avg = (g1 + g2 + g3 + g4) / 4

#Print the result
print('The average of {:.1f}, {:.1f}, {:.1f}, and {:.1f} is equal to {:.1f}.'
      .format(g1, g2, g3, g4, avg))