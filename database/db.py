"""SQLite bağlantı yönetimi, şema oluşturma ve veri erişim fonksiyonları.

Gizlilik ilkesi:
- Kullanıcı soruları, sohbet geçmişi veya yapıştırılan ürün içerik listeleri
  izinsiz olarak veritabanına kaydedilmez.
- Yalnızca herkese açık blog yazıları, bileşen kütüphanesi kayıtları ve anonim
  görüntülenme sayaçları saklanır.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from database.seed_data import BLOG_POSTS, INGREDIENTS


def get_connection(db_path: Path) -> sqlite3.Connection:
    """SQLite veritabanına güvenli bağlantı döndürür."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=10.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db(db_path: Path) -> None:
    """Tabloları oluşturur ve başlangıç bilimsel içeriklerini (idempotent) yükler."""
    with get_connection(db_path) as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS blog_posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                excerpt TEXT NOT NULL,
                content_json TEXT NOT NULL,
                takeaways_json TEXT NOT NULL,
                references_json TEXT NOT NULL,
                read_time TEXT NOT NULL,
                accent_tone TEXT NOT NULL DEFAULT 'sage',
                is_popular INTEGER NOT NULL DEFAULT 0,
                view_count INTEGER NOT NULL DEFAULT 0,
                published_date TEXT NOT NULL,
                updated_date TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS ingredients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                inci_name TEXT NOT NULL,
                turkish_name TEXT NOT NULL,
                function_category TEXT NOT NULL,
                function_tags_json TEXT NOT NULL,
                evidence_level TEXT NOT NULL,
                suitable_skin_types_json TEXT NOT NULL,
                summary TEXT NOT NULL,
                mechanism TEXT NOT NULL,
                typical_concentration TEXT NOT NULL,
                usage_tips TEXT NOT NULL,
                compatible_with_json TEXT NOT NULL,
                caution_with_json TEXT NOT NULL,
                scientific_notes TEXT NOT NULL,
                view_count INTEGER NOT NULL DEFAULT 0,
                is_featured INTEGER NOT NULL DEFAULT 0
            );

            CREATE INDEX IF NOT EXISTS idx_blog_category ON blog_posts(category);
            CREATE INDEX IF NOT EXISTS idx_blog_popular ON blog_posts(is_popular, view_count DESC);
            CREATE INDEX IF NOT EXISTS idx_ingredients_function ON ingredients(function_category);
            CREATE INDEX IF NOT EXISTS idx_ingredients_views ON ingredients(view_count DESC);
            """
        )

        # Blog yazılarını ekle (mevcutsa üzerine yazmadan atla).
        for post in BLOG_POSTS:
            conn.execute(
                """
                INSERT OR IGNORE INTO blog_posts (
                    slug, title, category, excerpt, content_json, takeaways_json,
                    references_json, read_time, accent_tone, is_popular, view_count,
                    published_date, updated_date
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    post["slug"],
                    post["title"],
                    post["category"],
                    post["excerpt"],
                    json.dumps(post["sections"], ensure_ascii=False),
                    json.dumps(post["takeaways"], ensure_ascii=False),
                    json.dumps(post["references"], ensure_ascii=False),
                    post["read_time"],
                    post["accent_tone"],
                    1 if post.get("is_popular") else 0,
                    int(post.get("view_count", 0)),
                    post["published_date"],
                    post["updated_date"],
                ),
            )

        # Kozmetik bileşenlerini ekle (mevcutsa atla).
        for ing in INGREDIENTS:
            conn.execute(
                """
                INSERT OR IGNORE INTO ingredients (
                    slug, name, inci_name, turkish_name, function_category,
                    function_tags_json, evidence_level, suitable_skin_types_json,
                    summary, mechanism, typical_concentration, usage_tips,
                    compatible_with_json, caution_with_json, scientific_notes,
                    view_count, is_featured
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    ing["slug"],
                    ing["name"],
                    ing["inci_name"],
                    ing["turkish_name"],
                    ing["function_category"],
                    json.dumps(ing["function_tags"], ensure_ascii=False),
                    ing["evidence_level"],
                    json.dumps(ing["suitable_skin_types"], ensure_ascii=False),
                    ing["summary"],
                    ing["mechanism"],
                    ing["typical_concentration"],
                    ing["usage_tips"],
                    json.dumps(ing["compatible_with"], ensure_ascii=False),
                    json.dumps(ing["caution_with"], ensure_ascii=False),
                    ing["scientific_notes"],
                    int(ing.get("view_count", 0)),
                    1 if ing.get("is_featured") else 0,
                ),
            )
        conn.commit()


def _row_to_blog(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["id"],
        "slug": row["slug"],
        "title": row["title"],
        "category": row["category"],
        "excerpt": row["excerpt"],
        "sections": json.loads(row["content_json"]),
        "takeaways": json.loads(row["takeaways_json"]),
        "references": json.loads(row["references_json"]),
        "read_time": row["read_time"],
        "accent_tone": row["accent_tone"],
        "is_popular": bool(row["is_popular"]),
        "view_count": row["view_count"],
        "published_date": row["published_date"],
        "updated_date": row["updated_date"],
    }


def _row_to_ingredient(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["id"],
        "slug": row["slug"],
        "name": row["name"],
        "inci_name": row["inci_name"],
        "turkish_name": row["turkish_name"],
        "function_category": row["function_category"],
        "function_tags": json.loads(row["function_tags_json"]),
        "evidence_level": row["evidence_level"],
        "suitable_skin_types": json.loads(row["suitable_skin_types_json"]),
        "summary": row["summary"],
        "mechanism": row["mechanism"],
        "typical_concentration": row["typical_concentration"],
        "usage_tips": row["usage_tips"],
        "compatible_with": json.loads(row["compatible_with_json"]),
        "caution_with": json.loads(row["caution_with_json"]),
        "scientific_notes": row["scientific_notes"],
        "view_count": row["view_count"],
        "is_featured": bool(row["is_featured"]),
    }


def get_blog_posts(
    db_path: Path,
    *,
    category: str = "",
    query: str = "",
    popular_only: bool = False,
    limit: int | None = None,
) -> list[dict[str, Any]]:
    """Blog yazılarını güvenli parametreli SQL ile getirir."""
    sql = "SELECT * FROM blog_posts WHERE 1=1"
    params: list[Any] = []

    if popular_only:
        sql += " AND is_popular = 1"
    if category:
        sql += " AND category = ?"
        params.append(category)
    if query:
        like_term = f"%{query}%"
        sql += " AND (title LIKE ? OR excerpt LIKE ? OR category LIKE ? OR content_json LIKE ?)"
        params.extend([like_term, like_term, like_term, like_term])

    sql += " ORDER BY is_popular DESC, view_count DESC, id ASC"
    if limit is not None and limit > 0:
        sql += " LIMIT ?"
        params.append(int(limit))

    with get_connection(db_path) as conn:
        rows = conn.execute(sql, params).fetchall()
    return [_row_to_blog(row) for row in rows]


def get_blog_categories(db_path: Path) -> list[str]:
    """Blog kategorilerini sıralı döndürür."""
    with get_connection(db_path) as conn:
        rows = conn.execute("SELECT DISTINCT category FROM blog_posts ORDER BY category ASC").fetchall()
    return [row["category"] for row in rows]


def get_blog_post_by_slug(db_path: Path, slug: str, *, increment_view: bool = False) -> dict[str, Any] | None:
    """Slug değerine göre tekil blog yazısı döndürür ve istenirse okunma sayısını artırır."""
    with get_connection(db_path) as conn:
        row = conn.execute("SELECT * FROM blog_posts WHERE slug = ?", (slug,)).fetchone()
        if not row:
            return None
        if increment_view:
            conn.execute("UPDATE blog_posts SET view_count = view_count + 1 WHERE id = ?", (row["id"],))
            conn.commit()
            row = conn.execute("SELECT * FROM blog_posts WHERE id = ?", (row["id"],)).fetchone()
    return _row_to_blog(row)


def get_ingredients(
    db_path: Path,
    *,
    function_category: str = "",
    skin_type: str = "",
    query: str = "",
    limit: int | None = None,
) -> list[dict[str, Any]]:
    """Kozmetik bileşenlerini arama ve filtrelerle getirir."""
    sql = "SELECT * FROM ingredients WHERE 1=1"
    params: list[Any] = []

    if function_category:
        sql += " AND function_category = ?"
        params.append(function_category)
    if skin_type:
        sql += " AND suitable_skin_types_json LIKE ?"
        params.append(f"%{skin_type}%")
    if query:
        like_term = f"%{query}%"
        sql += (
            " AND (name LIKE ? OR inci_name LIKE ? OR turkish_name LIKE ? "
            "OR function_category LIKE ? OR summary LIKE ?)"
        )
        params.extend([like_term, like_term, like_term, like_term, like_term])

    sql += " ORDER BY view_count DESC, name ASC"
    if limit is not None and limit > 0:
        sql += " LIMIT ?"
        params.append(int(limit))

    with get_connection(db_path) as conn:
        rows = conn.execute(sql, params).fetchall()
    return [_row_to_ingredient(row) for row in rows]


def get_ingredient_categories(db_path: Path) -> list[str]:
    """Mevcut bileşen işlev kategorilerini döndürür."""
    with get_connection(db_path) as conn:
        rows = conn.execute(
            "SELECT DISTINCT function_category FROM ingredients ORDER BY function_category ASC"
        ).fetchall()
    return [row["function_category"] for row in rows]


def get_ingredient_by_slug(db_path: Path, slug: str, *, increment_view: bool = False) -> dict[str, Any] | None:
    """Slug değerine göre tekil bileşen detayını döndürür."""
    with get_connection(db_path) as conn:
        row = conn.execute("SELECT * FROM ingredients WHERE slug = ?", (slug,)).fetchone()
        if not row:
            return None
        if increment_view:
            conn.execute("UPDATE ingredients SET view_count = view_count + 1 WHERE id = ?", (row["id"],))
            conn.commit()
            row = conn.execute("SELECT * FROM ingredients WHERE id = ?", (row["id"],)).fetchone()
    return _row_to_ingredient(row)


def find_library_matches(db_path: Path, raw_names: list[str]) -> dict[str, dict[str, str]]:
    """Analiz edilen INCI adlarını yerel SkinAI bileşen kütüphanesiyle eşleştirir."""
    if not raw_names:
        return {}
    all_ingredients = get_ingredients(db_path)
    lookup: dict[str, dict[str, str]] = {}
    for ing in all_ingredients:
        meta = {
            "slug": ing["slug"],
            "name": ing["name"],
            "turkish_name": ing["turkish_name"],
            "evidence_level": ing["evidence_level"],
        }
        candidates = {
            ing["name"].lower(),
            ing["inci_name"].lower(),
            ing["turkish_name"].lower(),
            ing["slug"].replace("-", " "),
        }
        # Parantez içi veya '/' ile ayrılmış alternatif INCI isimlerini ekle.
        for token in ing["inci_name"].replace("(", ",").replace(")", ",").split(","):
            t = token.strip().lower()
            if len(t) >= 4:
                candidates.add(t)
        for cand in candidates:
            lookup[cand] = meta

    # Yaygın eşanlamlılar (Vitamin C -> L-Ascorbic Acid vb.)
    alias_map = {
        "ascorbic acid": "vitamin-c",
        "l-ascorbic acid": "vitamin-c",
        "c vitamini": "vitamin-c",
        "sodium hyaluronate": "hyaluronic-acid",
        "hydrolyzed hyaluronic acid": "hyaluronic-acid",
        "hyalüronik asit": "hyaluronic-acid",
        "bha": "salicylic-acid",
        "salisilik asit": "salicylic-acid",
        "niacin": "niacinamide",
        "vitamin b3": "niacinamide",
        "b3 vitamini": "niacinamide",
        "vitamin e": "tocopherol",
        "e vitamini": "tocopherol",
        "cica": "centella-asiatica",
        "gotu kola": "centella-asiatica",
        "provitamin b5": "panthenol",
        "d-panthenol": "panthenol",
        "ceramide np": "ceramides",
        "ceramide ap": "ceramides",
        "ceramide eop": "ceramides",
        "ceramide": "ceramides",
        "aha": "glycolic-acid",
    }
    by_slug = {
        ing["slug"]: {
            "slug": ing["slug"],
            "name": ing["name"],
            "turkish_name": ing["turkish_name"],
            "evidence_level": ing["evidence_level"],
        }
        for ing in all_ingredients
    }
    for alias, slug in alias_map.items():
        if slug in by_slug:
            lookup[alias] = by_slug[slug]

    matches: dict[str, dict[str, str]] = {}
    for raw in raw_names:
        key = raw.strip().lower()
        if key in lookup:
            matches[key] = lookup[key]
        else:
            for cand, meta in lookup.items():
                if len(cand) >= 6 and cand in key:
                    matches[key] = meta
                    break
    return matches


def get_platform_stats(db_path: Path) -> dict[str, int]:
    """Ana sayfa istatistik özetini döndürür."""
    with get_connection(db_path) as conn:
        blog_count = conn.execute("SELECT COUNT(*) FROM blog_posts").fetchone()[0]
        ingredient_count = conn.execute("SELECT COUNT(*) FROM ingredients").fetchone()[0]
        total_views = (
            conn.execute("SELECT COALESCE(SUM(view_count), 0) FROM ingredients").fetchone()[0]
            + conn.execute("SELECT COALESCE(SUM(view_count), 0) FROM blog_posts").fetchone()[0]
        )
    return {
        "blog_count": int(blog_count),
        "ingredient_count": int(ingredient_count),
        "total_views": int(total_views),
    }
