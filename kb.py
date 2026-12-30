import argparse, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def records():
    return json.loads((ROOT/"index.json").read_text(encoding="utf-8"))
def search(query):
    words=set(re.findall(r"\w+",query.casefold()))
    scored=[]
    for record in records():
        terms=set(re.findall(r"\w+",(" ".join([record["title"],record["domain"],*record["tags"]])).casefold()))
        score=len(words & terms)
        if score: scored.append((score,record))
    return sorted(scored,key=lambda pair:(-pair[0],pair[1]["id"]))
def main():
    p=argparse.ArgumentParser();p.add_argument("action",choices=["search","read"]);p.add_argument("query");p.add_argument("--json",action="store_true");args=p.parse_args()
    if args.action=="search":
        results=[dict(score=s,**r) for s,r in search(args.query)]
        print(json.dumps(results,indent=2) if args.json else "\n".join(f"{r['score']} {r['id']} [{r['status']}] {r['path']}" for r in results))
        return 0 if results else 1
    for r in records():
        if r["id"]==args.query:
            print((ROOT/r["path"]).read_text(encoding="utf-8"));return 0
    return 1
if __name__=="__main__": raise SystemExit(main())
