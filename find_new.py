#!/usr/bin/env python3
"""列出尚未通報的新論文。用法：find_new.py（列出）｜find_new.py --mark（寫完報告後標記已通報）"""
import json, pathlib, sys, time, datetime, urllib.error, urllib.parse, urllib.request
H = pathlib.Path(__file__).parent
SEEN, PEND = H / "seen.json", H / "pending.json"
Q = {
 "1 開花物候": '(LiDAR OR "aerial photo" OR UAV OR drone) AND ("multi-temporal" OR "time series" OR multitemporal) AND ("floral phenology" OR "flowering phenology" OR "bloom index" OR flowering) AND (forest OR tree)',
 "2 單木分割": '(LiDAR OR "point cloud") AND "individual tree segmentation"',
 "3 樹種分類": '("spectral imagery" OR LiDAR OR multispectral OR hyperspectral) AND "tree species classification" AND (GEOBIA OR GLCM OR "object-based")',
 "4 蓄積量": '("individual tree segmentation" OR "individual tree") AND ("volume estimation" OR "growing stock" OR "stem volume") AND ("deep learning" OR "machine learning")',
 "5 中文": '"单木分割" OR "树种分类" OR "树种识别" OR "單木分割" OR "樹種分類" OR "激光雷达 蓄积量" OR "光達 材積"',
}
SKIP = {"dataset", "software", "supplementary-materials", "peer-review", "paratext"}

def fetch(kv):
    # ponytail: 只取每式最新 100 筆，超過時再加分頁
    days = 365 if "中文" in kv[0] else 90  # 中文論文進索引約晚三個月
    since = datetime.date.today() - datetime.timedelta(days=days)
    u = "https://api.openalex.org/works?" + urllib.parse.urlencode({
        "filter": f"title_and_abstract.search:{kv[1]},from_publication_date:{since}",
        "sort": "publication_date:desc", "per-page": 100})
    for wait in (3, 8, 15, None):  # OpenAlex 會擋短時間連發，429 稍等再試
        try:
            with urllib.request.urlopen(u, timeout=40) as r:
                return kv[0], json.load(r)["results"]
        except urllib.error.HTTPError as e:
            if e.code != 429 or wait is None: raise
            time.sleep(wait)

def abstract(inv):
    return " ".join(w for _, w in sorted((p, w) for w, ps in (inv or {}).items() for p in ps))

def main():
    seen = set(json.loads(SEEN.read_text())) if SEEN.exists() else set()
    if "--mark" in sys.argv:
        ids = [p["id"] for p in json.loads(PEND.read_text())]
        SEEN.write_text(json.dumps(sorted(seen | set(ids))))
        print(f"已標記 {len(ids)} 筆")
        return
    new = {}
    for kv in Q.items():  # 任一檢索失敗就報錯，不當成「沒有新論文」
        topic, works = fetch(kv)
        for w in works:
            if w["id"] in seen or w["id"] in new or w["type"] in SKIP: continue
            loc = w.get("primary_location") or {}
            new[w["id"]] = {"id": w["id"], "topic": topic, "title": w["title"], "type": w["type"],
                "date": w["publication_date"], "venue": (loc.get("source") or {}).get("display_name"),
                "url": w["doi"] or loc.get("landing_page_url"),
                "authors": [a["raw_author_name"] for a in w["authorships"]][:6],
                "abstract": abstract(w["abstract_inverted_index"])}
    PEND.write_text(json.dumps(list(new.values()), ensure_ascii=False, indent=1))
    print(json.dumps(list(new.values()), ensure_ascii=False, indent=1))

main()
