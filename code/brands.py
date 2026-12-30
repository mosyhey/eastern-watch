import pandas as pd
brands = pd.read_csv("data/brands.csv")

cols, rows = 4, 15
cont0 = 0

output = "<table>"
output += "\n\t<tr>"
for cont1 in range(cols):
    output += "\n\t\t<td>"
    for cont2 in range(rows):
        if cont0>=len(brands):
            output += "\n\t\t\t<br>"
        else:
            output += "\n\t\t\t" + str(cont0+1) + ". <a href='" + brands["link"][cont0] + "'>" + brands["title"][cont0] + "</a><br>"
        cont0 += 1
    output += "\n\t\t</td>"
output += "\n\t</tr>"
output += "\n</table>"

print(output)
