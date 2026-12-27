"""SEO metadata validator & formatter for YouTube and Facebook creators."""
from typing import Dict, List


def build_seo_bundle(title: str, keywords: List[str], max_tags: int = 12) -> Dict[str, object]:
    clean_title = title.strip()[:98]
    dedup = []
    seen = set()
    for kw in keywords:
        k = kw.strip()
        if k and k.lower() not in seen:
            seen.add(k.lower())
            dedup.append(k)
    tags = dedup[:max_tags]
    hashtags = " ".join("#" + t.replace(" ", "") for t in tags[:6])
    return {"title": clean_title, "tags": tags, "hashtags": hashtags}
