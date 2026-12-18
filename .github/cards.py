import json, subprocess
from collections import Counter
from html import escape
from pathlib import Path

query = """query($cursor:String) {
 user(login:"bestekucuk") {
  repositories(first:50,after:$cursor,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER) {
   pageInfo {hasNextPage endCursor}
   nodes {createdAt stargazerCount forkCount languages(first:100,orderBy:{field:SIZE,direction:DESC}) {edges {size node {name}}}}
  }
 }
}"""
args = ["gh","api","graphql","-f","query="+query]
repos = []
while True:
    page = json.loads(subprocess.check_output(args))["data"]["user"]["repositories"]
    repos.extend(page["nodes"])
    if not page["pageInfo"]["hasNextPage"]:
        break
    args = args[:5] + ["-f","cursor="+page["pageInfo"]["endCursor"]]

sizes = Counter()
for repo in repos:
    for edge in repo["languages"]["edges"]:
        sizes[edge["node"]["name"]] += edge["size"]
assert sizes
colors = ["#b59ad9","#e999b7","#79c5b7","#8fb7e0","#efae82"]

def start(title):
    return ['<svg xmlns="http://www.w3.org/2000/svg" width="380" height="236" viewBox="0 0 380 236">',
            '<rect width="380" height="236" rx="18" fill="#faf6fc"/>',
            '<g font-family="Segoe UI,Arial,sans-serif" fill="#504260">',
            f'<text x="20" y="32" font-size="19" font-weight="bold">{title}</text>']

def label(x,y,value,size=14,anchor="start",weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')

def bar(x,y,w,h,color):
    if w>0 and h>0:
        svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(w/2,h/2,4):.2f}" fill="{color}"/>')

def save(name):
    Path("profile/"+name+".svg").write_text("\n".join(svg+["</g></svg>"])+"\n",encoding="utf8")

svg=start("Most Used Languages")
for i,(name,n) in enumerate(sizes.most_common(5)):
    y=60+36*i
    share=n/sum(sizes.values())
    label(20,y,name,15)
    label(360,y,f"{share:.1%}",14,"end",600)
    bar(20,y+7,340,8,"#eae3f0")
    bar(20,y+7,340*share,8,colors[i])
save("languages")

svg=start("GitHub Stats")
label(360,31,f"{sum(sizes.values())/1e6:.1f} MB",13,"end")
metrics=[("Repos",len(repos)),("Stars",sum(r["stargazerCount"] for r in repos)),
         ("Forks",sum(r["forkCount"] for r in repos)),("Languages",len(sizes))]
for i,(name,value) in enumerate(metrics):
    x=56+87*i
    label(x,65,value,21,"middle",700)
    label(x,83,name,13,"middle")
bar(20,95,340,1,"#ddd3e8")
label(20,116,"Public repos created by year · excl. forks",14)
years=Counter(int(r["createdAt"][:4]) for r in repos)
from datetime import datetime, timezone
end=datetime.now(timezone.utc).year
for i,year in enumerate(range(end-6,end+1)):
    x=46+48*i
    count=years[year]
    height=61*count/max(years.values())
    bar(x-14,196-height,28,height,colors[i%5])
    label(x,190-height,count,13,"middle",600)
    label(x,216,year,12,"middle")
save("stats")

