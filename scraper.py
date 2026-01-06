import requests

with open('data.csv', 'w', encoding="UTF-8") as o:
    with open("zoznam.txt",encoding="UTF-8") as f:
        i = 0
        lines = f.readlines()
        results = dict()
        for line in lines:
            i+=1
            a = line.find("\"https://sluzby.fmph.uniba.sk/infolist/SK/")
            if a == -1:
                continue
            b = line.find(".html\"")
            link = line[a+1:b+5]
            
            response = requests.get(link)
            if not response.ok:
                continue

            response.encoding = response.apparent_encoding
            processed = response.text

            a = processed.find("<strong>Kód</strong>: ")
            if a == -1:
                continue
            a += 22
            d = processed[a:].find("</td>")

            code = processed[a:a+d]

            a = processed.find("<strong>Názov predmetu</strong>: ")
            if a == -1:
                continue
            a += 33
            d = processed[a:].find("</td>")

            name = processed[a:a+d]

            z = processed.find("Prehľad hodnotení:")
            if z == -1:
                continue
            a = processed[z:].find("FX: ")
            if a == -1:
                continue
            a += 4
            d = processed[z+a:].find("%")

            rate = processed[z+a:z+a+d]

            a = processed.find("Celkový počet hodnotení: ")
            if a == -1:
                continue
            a += 25
            total = 0
            for c in processed[a:]:
                if not c in "0123456789":
                    break
                total*=10
                total+=int(c)

            if code in results.keys():
                assert results[code] == rate
            else:
                results[code] = rate
                print(code+",\""+name+"\""+","+rate+","+str(total),file=o)

            print(str(i)+"/"+str(len(lines)))
            