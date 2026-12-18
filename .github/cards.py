import json, subprocess
from collections import Counter
from html import escape
from pathlib import Path

query = """query($cursor:String) {
 user(login:"bestekucuk") {
  repositories(first:50,after:$cursor,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER) {
   pageInfo {hasNextPage endCursor}
   nodes {stargazerCount forkCount languages(first:100,orderBy:{field:SIZE,direction:DESC}) {edges {size node {name}}}}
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
def card(file, title, rows):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="360" height="196" viewBox="0 0 360 196">',
           '<rect width="360" height="196" rx="18" fill="#faf6fc"/>',
           '<g font-family="Segoe UI,Arial,sans-serif" fill="#504260">',
           f'<text x="22" y="34" font-size="18" font-weight="bold">{title}</text>']
    for i,(label,val) in enumerate(rows):
        y = 63+i*27
        svg.append(f'<circle cx="27" cy="{y-5}" r="5" fill="{colors[i]}"/><text x="43" y="{y}" font-size="15">{escape(label)}</text><text x="336" y="{y}" text-anchor="end" font-size="15" font-weight="bold">{val}</text>')
    Path("profile/"+file+".svg").write_text("\n".join(svg+["</g></svg>"]),encoding="utf8")

card("stats","GitHub Stats",[("Public repos (excl. forks)",len(repos)),("Stars received",sum(r["stargazerCount"] for r in repos)),("Forks received",sum(r["forkCount"] for r in repos)),("Languages",len(sizes)),("Code size",f"{sum(sizes.values())/1e6:.1f} MB")])
card("languages","Most Used Languages",[(k,f"{v/sum(sizes.values()):.1%}") for k,v in sizes.most_common(5)])
