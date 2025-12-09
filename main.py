from bs4 import BeautifulSoup
import requests
import json
url="https://mgkct.minskedu.gov.by/%D0%BE-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%B4%D0%B6%D0%B5/%D0%BF%D0%B5%D0%B4%D0%B0%D0%B3%D0%BE%D0%B3%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%82%D0%B8%D0%B2"
page=requests.get(url)
print(page.status_code)
soup = BeautifulSoup(page.text, "html.parser")
all=soup.find_all('div',class_='item item_card')
prepods=[]
categories=[]
for prepod in all:
    if prepod.find('h3') is not None:
        p=prepod.find('h3').text
        prepods.append(p)
for categori in all:
    if categori.find('li',class_='tss') is not None:
        d=categori.find('li',class_='tss').text
        if "Должность: " in d:
           d=d.replace("Должность: ","")
        categories.append(d)
count=0    
file=open("data.json","r",encoding="utf-8")
loader=json.load(file)
file.close()
while count<len(prepods):
    print(f"Перподаватель: {prepods[count]},Должность: {categories[count]}")
    teacher={
        "teacher":prepods[count],
        "category":categories[count]
    }
    loader.append(teacher)
    count+=1
file=open("data.json","w",encoding="utf-8")
json.dump(loader,file,ensure_ascii=False,indent=4)
file.close()
with open("data.json","r",encoding="utf-8") as file:
    teachers_info=json.load(file)
header = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Преподаватели</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            margin: 0;
            padding: 20px;
            min-height: 100vh;
        }
        
        h1 {
            text-align: center;
            color: #2c3e50;
            margin: 30px 0;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
            padding-bottom: 15px;
            border-bottom: 3px solid #3498db;
            display: inline-block;
            width: 100%;
        }
        
        table {
            width: 90%;
            margin: 0 auto;
            border-collapse: collapse;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
            border-radius: 10px;
            overflow: hidden;
            background: white;
        }
        
        th {
            background: linear-gradient(to right, #3498db, #2c3e50);
            color: white;
            padding: 18px;
            text-align: left;
            font-size: 1.1em;
            font-weight: 600;
        }
        
        td {
            padding: 15px 18px;
            border-bottom: 1px solid #e1e1e1;
            color: #333;
        }
        
        tr {
            transition: all 0.3s ease;
        }
        
        tr:hover {
            background-color: #f1f8ff;
            transform: scale(1.005);
            box-shadow: 0 4px 8px rgba(52, 152, 219, 0.2);
        }
        
        tr:nth-child(even) {
            background-color: #f8f9fa;
        }
        
        tr:nth-child(even):hover {
            background-color: #e8f4ff;
        }
        
        a {
            display: block;
            text-align: center;
            margin: 40px auto;
            padding: 15px 30px;
            background: linear-gradient(to right, #2ecc71, #27ae60);
            color: white;
            text-decoration: none;
            border-radius: 50px;
            font-weight: bold;
            width: 250px;
            box-shadow: 0 5px 15px rgba(46, 204, 113, 0.3);
            transition: all 0.3s ease;
        }
        
        a:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(46, 204, 113, 0.4);
            background: linear-gradient(to right, #27ae60, #219653);
        }
        
        @media (max-width: 768px) {
            table {
                width: 100%;
            }
            
            th, td {
                padding: 12px;
            }
        }
    </style>
</head>
<body>
    <h1>Список преподавателей</h1>
"""
body="<table>\n"
for teacher_info in teachers_info:
    body+=f"  <tr><td>{teacher_info['teacher']}</td><td>{teacher_info['category']}</td></tr>\n"
body+="</table>"
s6lka="""
    <a href="https://mgkct.minskedu.gov.by/%D0%BE-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%B4%D0%B6%D0%B5/%D0%BF%D0%B5%D0%B4%D0%B0%D0%B3%D0%BE%D0%B3%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%82%D0%B8%D0%B2">Источник</a>
</body>
</html>
"""
html=header+body+s6lka
with open("index.html","w",encoding="utf-8") as new_html:
    new_html.write(html)



