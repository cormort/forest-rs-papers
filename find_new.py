#!/usr/bin/env python3
"""列出尚未通報的新論文。可用環境變數 OPENALEX_API_KEY 提供金鑰（選用）。
用法：
  find_new.py                （列出並寫入 pending.json）
  find_new.py --mark         （寫完報告後標記已通報）
  find_new.py --self-test    （檢查跳脫與離題過濾，不連網）
  find_new.py --write-daily  （自動產生 daily/YYYY-MM-DD.md、更新 daily/index.md 並標記已通報）
"""
import html, json, os, pathlib, re, sys, time, datetime, urllib.error, urllib.parse, urllib.request
H = pathlib.Path(__file__).parent
SEEN, PEND = H / "seen.json", H / "pending.json"
DAILY = H / "daily"
Q = {
 "1 開花物候": '(LiDAR OR "aerial photo" OR UAV OR drone) AND ("multi-temporal" OR "time series" OR multitemporal) AND ("floral phenology" OR "flowering phenology" OR "bloom index" OR flowering) AND (forest OR tree)',
 "2 單木分割": '(LiDAR OR "point cloud") AND "individual tree segmentation"',
 "3 樹種分類": '("spectral imagery" OR LiDAR OR multispectral OR hyperspectral) AND "tree species classification" AND (GEOBIA OR GLCM OR "object-based")',
 "4 蓄積量": '("individual tree segmentation" OR "individual tree") AND ("volume estimation" OR "growing stock" OR "stem volume") AND ("deep learning" OR "machine learning")',
 "5 中文": '"单木分割" OR "树种分类" OR "树种识别" OR "單木分割" OR "樹種分類" OR "激光雷达 蓄积量" OR "光達 材積"',
}
SKIP = {"dataset", "software", "supplementary-materials", "peer-review", "paratext"}

# ponytail: 只看標題的關鍵字過濾，漏網的離題論文再往這裡加
OFF = re.compile(r"\b(wheat|maize|corn|rice|cotton|soybeans?|sorghum|barley|seagrass)\b|小麦|玉米|水稻|棉花|大豆|木材|树皮", re.I)

def fetch(kv):
    days = 365 if "中文" in kv[0] else 90  # 中文論文進索引約晚三個月
    since = datetime.date.today() - datetime.timedelta(days=days)
    all_results, page = [], 1
    while page <= 10:  # 安全上限 1,000 筆
        u = "https://api.openalex.org/works?" + urllib.parse.urlencode({
            "filter": f"title_and_abstract.search:{kv[1]},from_publication_date:{since}",
            "sort": "publication_date:desc", "per-page": 100, "page": page,
            **({"api_key": os.environ["OPENALEX_API_KEY"]} if os.environ.get("OPENALEX_API_KEY") else {})})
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
                time.sleep(min(int(ra), 60) if ra and ra.isdigit() else wait)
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

def _md(s):
    """外部文字→安全的 Markdown：去標籤，並把 HTML／Markdown／Liquid 特殊字元轉成實體。"""
    s = html.unescape(re.sub(r"</?[a-zA-Z][^>]*>", "", html.unescape(s or "")))
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"[&<>{}\[\]*_`|\\~$#\"']", lambda m: f"&#{ord(m[0])};", s)

def self_test():
    bad = _md("A <i>Pinus</i> &lt;script&gt;x{{ y }} {% bad %} a*b [l](javascript:1) <img src=x onerror=1>")
    assert not re.search(r"[<>{}*\[\]]", bad) and "Pinus" in bad, bad
    assert _md("R < 0.5") == "R &#60; 0.5"
    assert OFF.search("Maize tassels from UAV") and not OFF.search("Price of forest LiDAR")
    print("self-test ok")

def write_daily(papers, today=None):
    if not papers:
        print("今日無新論文")
        return None
    today = today or datetime.date.today().isoformat()
    DAILY.mkdir(exist_ok=True)
    md_path = DAILY / f"{today}.md"
    blocks = []
    for p in papers:
        authors = "、".join(map(_md, p.get("authors") or [])) or "作者未載明"
        url = (p.get("url") or "").strip()
        link = f"<{url}>" if re.fullmatch(r"https?://[^\s<>\"{}|\\]+", url) else "（無連結）"
        blocks.append("\n".join([
            f"### {_md(p.get('title')) or '未命名論文'}〔書目〕",
            "",
            f"1. **論文資訊**：{authors}（{p.get('date') or today}），{_md(p.get('venue')) or '來源未載明'}。{link}",
            f"2. **檢索主題**：{_md(p.get('topic')) or '其他'}",
        ]))

    header = f"---\nlayout: default\ntitle: {today} 每日新論文\n---\n\n# {today} 每日新論文\n\n[回每日新論文](index.md)｜[回論文摘要](../index.md)\n\n由 GitHub Actions 自動自 OpenAlex 擷取，僅列書目，未經人工審閱；摘要請點連結至原出處閱讀。\n\n---\n\n"
    if md_path.exists():
        existing = md_path.read_text(encoding="utf-8").rstrip()
        md_path.write_text(existing + "\n\n" + "\n\n".join(blocks) + "\n", encoding="utf-8")
    else:
        md_path.write_text(header + "\n\n".join(blocks) + "\n", encoding="utf-8")

    # 更新 daily/index.md 列表
    idx_path = DAILY / "index.md"
    files = sorted((f for f in DAILY.glob("20*.md")), reverse=True)
    idx_lines = [
        "---",
        "layout: default",
        "title: 每日新論文",
        "---",
        "",
        "# 每日新論文",
        "",
        "[回論文摘要](../index.md)",
        "",
    ]
    if files:
        idx_lines.append("以下為每日自動檢查 OpenAlex 所得的新論文紀錄（僅列書目，未經人工審閱）：")
        idx_lines.append("")
        for f in files:
            cnt = len(re.findall(r"^### ", f.read_text(encoding="utf-8"), flags=re.M))
            idx_lines.append(f"- [{f.stem}]({f.name})（{cnt} 篇）")
    else:
        idx_lines.append("目前尚無每日紀錄；有新論文時才會新增。")
    idx_path.write_text("\n".join(idx_lines) + "\n", encoding="utf-8")
    return md_path

def main():
    if "--self-test" in sys.argv:
        return self_test()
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
    items = list(new.values())
    if "--write-daily" in sys.argv:
        if not items:
            print("今日無新論文")
            return
        off = [p for p in items if OFF.search(p["title"] or "")]
        for p in off:
            print("離題剔除：", p["title"])
        md_path = write_daily([p for p in items if p not in off])
        ids = [p["id"] for p in items]
        SEEN.write_text(json.dumps(sorted(seen | set(ids))), encoding="utf-8")
        print(f"{'已寫入 ' + str(md_path) if md_path else '未建檔'}（{len(items) - len(off)} 篇，剔除 {len(off)} 篇），並更新 seen.json")
        return
    payload = json.dumps(items, ensure_ascii=False, indent=1)
    PEND.write_text(payload, encoding="utf-8")
    print(payload)

if __name__ == "__main__":
    main()
