python_team={"AI","Python","SQL"}
cloud_team={"AWS","docker","Python"}

#All the skills 
print(python_team | cloud_team)

#Common Skils
print(python_team & cloud_team)

#skills of the python after removing the common skill
print(python_team - cloud_team)
