#Link Verification

import os, re, bs4, requests
import pyinputplus as pyip

#Get string out after applying regex
def regex_apply(pattern,string_value):
    regex_pattern = re.compile(pattern)
    find_pattern = regex_pattern.search(string_value)
    if(find_pattern is not None):
        return find_pattern

#Let user enter a url
website = pyip.inputStr(prompt = 'Enter website to scan for links\n')

#Get the website data
res = requests.get(website, headers = {'User-agent': 'your bot 0.1'})
try:
    res.raise_for_status()
except Exception as exc:
    print('There was a problem: %s' % (exc))

#Scrape
scrape_site = bs4.BeautifulSoup(res.text, 'html.parser')

#Search for link elements
link_elems = scrape_site.select('a')

#Create a folder where to put downloaded pages

#Name folder the name of the website
folder_name = regex_apply(r'://([a-zA-Z-]+).', website).group(1)

print('Folder name:')
print(folder_name)

#Create folder
os.makedirs(folder_name, exist_ok=True)

for link in link_elems:
    addr_string = link.get('href')
    if addr_string.startswith('http'):
        #Get websote data
        res = requests.get(addr_string, \
                           headers = {'User-agent': 'your bot 0.1'})
        try:
            res.raise_for_status()
        except Exception as exc:
            if res.status_code == 404:
                print('Broken link: %s' % (exc))
            else:
                print('There was a problem: %s' % (exc))
        print(addr_string)

        #Name http file the name of the website
        filename = regex_apply(r'://([a-zA-Z-.]+)',\
                                 addr_string).group(1) + '.html'

        #File location
        pathf = os.path.join(folder_name, filename)
        print(pathf)

        #Start writing file to drive
        new_page = open(pathf, 'wb')

        for chunk in res.iter_content(100000):
            new_page.write(chunk)
            
        new_page.close()
