import pandas as pd
models = pd.read_csv("data/models.csv")

strbrnd = strcoll = output = ""

for cont1 in range(len(models)):
    if models["brand"][cont1]!=strbrnd:
        if strbrnd!="":
            output += "\n\t</tr>"
            output += "\n</table>\n\n"
        strbrnd = models["brand"][cont1]
        output += "### "
        if models["origin"][cont1]=="ch":
            output += ":switzerland: "
        else:
            output += ":" + models["origin"][cont1] + ": "
        output += models["brand"][cont1] + "\n"
    elif models["collection"][cont1]!=strcoll:
        output += "\n\t</tr>"
        output += "\n</table>\n\n"
    if models["collection"][cont1]!=strcoll:
        strcoll = models["collection"][cont1]
        output += "#### " + models["collection"][cont1] + "\n"
        output += "<table>"
        output += "\n\t<tr>"
    
    output += "\n\t\t<td align='center'>"
    output += "\n\t\t\t<img src='photo_100/" + models["brand"][cont1].replace(" ","-").replace(".","-") + "_"
    output += models["model"][cont1].replace(" ","-").replace(".","-").replace("/","-") + ".jpg' style='width:100px;height:100px;'><br>"
    if not pd.isnull(models["link"][cont1]):
        output += "\n\t\t\t<a href='" + models["link"][cont1] + "'>" + models["model"][cont1] + "</a>"
    else:
        output += "\n\t\t\t" + models["model"][cont1]
    output += "\n\t\t</td>"
    
    if cont1==len(models)-1:
        output += "\n\t</tr>"
        output += "\n</table>"

print(output)
