#!/usr/bin/env python3
import argparse,json,re,sys,urllib.request
def analyze_html(html):
    issues=[];imgs=re.findall(r"<img[^>]*>",html,re.I);no_alt=[i for i in imgs if not re.search(r"alt=[\"'][^\"']+",i,re.I)]
    if no_alt:issues.append(f"{len(no_alt)} image(s) missing alt text")
    if not re.search(r'<html[^>]+lang=',html,re.I):issues.append("Missing html lang attribute")
    if len(re.findall(r"<h1[ >]",html,re.I))!=1:issues.append("Page should have exactly one h1")
    inputs=re.findall(r"<input[^>]*>",html,re.I);unlabeled=[i for i in inputs if "aria-label" not in i.lower() and "id=" not in i.lower()]
    if unlabeled:issues.append(f"{len(unlabeled)} input(s) may lack labels")
    vague=len(re.findall(r">\s*(click here|here|read more)\s*<",html,re.I))
    if vague:issues.append(f"{vague} vague link text(s) like 'click here'")
    score=max(0,100-len(issues)*18);return {"score":score,"issues":issues,"images":len(imgs),"images_without_alt":len(no_alt)}
def main():
    a=argparse.ArgumentParser();a.add_argument("url");x=a.parse_args();url=x.url if "://" in x.url else "https://"+x.url
    html=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"AccessibilityAuditor/1.0"}),timeout=15).read().decode("utf-8","ignore")
    print(json.dumps({"url":url,**analyze_html(html)},indent=2));return 0
if __name__=="__main__":sys.exit(main())
