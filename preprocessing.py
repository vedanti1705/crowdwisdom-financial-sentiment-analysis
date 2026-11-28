import re
import pandas as pd

TEXT_FIELDS = ("text", "content", "title", "description", "body", "message")
DATE_FIELDS = ("created_at", "publishedAt", "published_at", "timestamp", "date")
SOURCE_FIELDS = ("source", "author", "username", "site")

def pick(row, fields):
    for field in fields:
        value = row.get(field)
        if value is not None and not pd.isna(value):
            return value
    return ""

def normalize_records(df):
    output = []
    for _, row in df.iterrows():
        text = re.sub(r"\s+", " ", str(pick(row, TEXT_FIELDS))).strip()
        if text:
            output.append({
                "text": text,
                "created_at": pick(row, DATE_FIELDS),
                "source": str(pick(row, SOURCE_FIELDS) or "unknown"),
                "url": str(row.get("url", row.get("link", "")) or ""),
            })
    result = pd.DataFrame(output, columns=["text", "created_at", "source", "url"])
    if not result.empty:
        result["created_at"] = pd.to_datetime(result["created_at"], errors="coerce", utc=True)
        result["source"] = result["source"].fillna("unknown")
        result = result.drop_duplicates(subset=["text"]).reset_index(drop=True)
    return result
