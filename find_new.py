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
    days = 365 if "中文" in kv[0] else 90  # 中文論文進索引約晚三個月
    since = datetime.date.today() - datetime.timedelta(days=days)
    all_results, page = [], 1
    while page <= 10:  # 安全上限 1,000 筆
        u = "https://api.openalex.org/works?" + urllib.parse.urlencode({
            "filter": f"title_and_abstract.search:{kv[1]},from_publication_date:{since}",
            "sort": "publication_date:desc", "per-page": 100, "page": page})
        req = urllib.request.Request(u, headers={"User-Agent": "forest-rs-papers/1.0"})
        for wait in (3, 8, 15, None):  # OpenAlex 會擋短時間連發，429/5xx 稍等再試
            try:
                with urllib.request.urlopen(req, timeout=40) as r:
                    data = json.load(r)
                    break
            except urllib.error.HTTPError as e:
                if e.code not in (429, 500, 502, 503, 504) or wait is None:
                    raise
                ra = e.headers.get("Retry-After")
                time.sleep(int(ra) if ra and ra.isdigit() else wait)
            except urllib.error.URLError:
                if wait is None:
                    raise
                time.sleep(wait)
        batch = data.get("results") or []
        all_results.extend(batch)
        if len(batch) < 100 or len(all_results) >= (data.get("meta") or {}).get("count", 0):
            break
        page += 1
    return kv[0], all_results

def abstract(inv):
    return " ".join(w for _, w in sorted((p, w) for w, ps in (inv or {}).items() for p in ps))

def main():
    seen = set(json.loads(SEEN.read_text(encoding="utf-8"))) if SEEN.exists() else set()
    if "--mark" in sys.argv:
        if not PEND.exists():
            sys.exit("找不到 pending.json，請先執行 find_new.py")
        ids = [p["id"] for p in json.loads(PEND.read_text(encoding="utf-8"))]
        SEEN.write_text(json.dumps(sorted(seen | set(ids))), encoding="utf-8")
        print(f"已標記 {len(ids)} 筆")
        return
    new = {}
    for kv in Q.items():  # 任一檢索失敗就報錯，不當成「沒有新論文」
        topic, works = fetch(kv)
        for w in works:
            if w["id"] in seen or w["id"] in new or w.get("type") in SKIP: continue
            loc = w.get("primary_location") or {}
            authors = [n for a in (w.get("authorships") or [])[:6]
                       if (n := a.get("raw_author_name") or (a.get("author") or {}).get("display_name"))]
            new[w["id"]] = {"id": w["id"], "topic": topic, "title": w["title"], "type": w.get("type"),
                "date": w.get("publication_date"), "venue": (loc.get("source") or {}).get("display_name"),
                "url": w.get("doi") or loc.get("landing_page_url"),
                "authors": authors,
                "abstract": abstract(w.get("abstract_inverted_index"))}
    payload = json.dumps(list(new.values()), ensure_ascii=False, indent=1)
    PEND.write_text(payload, encoding="utf-8")
    print(payload)

if __name__ == "__main__":
    main()
