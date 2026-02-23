import sys
import requests
from bs4 import BeautifulSoup
import re

def hashcode(word):
    h = 0
    p = 53
    m = 2**64
    base = 1

    for i in range(len(word)):
        h += (ord(word[i]) * base)
        base *= p

    return h % m

def docfreq(doc):
    freq = {}
    wrds = re.findall(r"[a-zA-Z0-9]+", doc.lower())
    for wrd in wrds:
        if wrd in freq:
            freq[wrd] += 1
        else:
            freq[wrd] = 1
    return freq

def fingerprint(docfreq):
    v = [0]*64
    for wrd, cnt in docfreq.items():
        h = hashcode(wrd)
        for i in range(64):
            if (h >> i) & 1:
                v[i] += cnt
            else:
                v[i] -= cnt
    res = 0
    for i in range(len(v)):
        if v[i] > 0:
            res |= (1 << i)

    return res

def main():
    if len(sys.argv) <= 2:
        print("either both or one url is not provided")
        return
    
    url1 = sys.argv[1]
    url2 = sys.argv[2]
    result1 = requests.get(url1, 
                        timeout=10,
                        headers= {
                            "User-Agent":
                            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                        })
    result2 = requests.get(url2, 
                        timeout=10,
                        headers= {
                            "User-Agent":
                            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                        })
    if result1.status_code != 200 or result2.status_code != 200:
        print("Not successfull parsing")
        return
    
    html1 = result1.text
    parser1 = BeautifulSoup(html1, 'html.parser')
    
    html2 = result2.text
    parser2 = BeautifulSoup(html2, 'html.parser')

    body1 = body2 = ""

    if parser1.body:
        body1 = "\n".join(parser1.body.stripped_strings)
    
    if parser2.body:
        body2 = "\n".join(parser2.body.stripped_strings)

    doc1freq = docfreq(body1)
    doc2freq = docfreq(body2)


    fingerprint1 = fingerprint(doc1freq)
    fingerprint2 = fingerprint(doc2freq)

    compare = fingerprint1 ^ fingerprint2
    diff = 0

    while compare:
        bit = compare & 1
        if bit == 1:
            diff += 1
    
    return 64 - diff

commonbits = main()
print(f"Common Bits: {commonbits}")