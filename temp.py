link = r"https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"
link2 = r"https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"

import requests
from bs4 import BeautifulSoup

def read_published_doc(url: str) -> str:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.find("div", id="contents") or soup.body

    # Remove embedded CSS/JS so only document text remains
    for tag in content(["style", "script"]):
        tag.decompose()

    return content.get_text(separator="\n", strip=True)

text = (read_published_doc(link2))
text = text.split("\n")
# print(text)
temp = []
y = x = c = None
for i in range(4,len(text)):
    if i%3==1:
        x = int(text[i])
    elif i%3==2:
        c = text[i]
    elif i%3==0:
        y = int(text[i])
        temp.append([y,x,c])

temp.sort()
maxY = temp[-1][0]
grid = []
for i in (range(len(temp))):
    while(len(grid)<=temp[i][0]):
        grid.append([])
    x = temp[i][1]
    grid[-1]+=[' ']*(x-len(grid[-1]))
    grid[-1].append(temp[i][2])


for row in grid:
    print("".join((reversed(row))))

print()
for row in grid:
    print("".join(((row))))