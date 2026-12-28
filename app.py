"""SkinAI - Bilimsel Temelli Yapay Zekâ Destekli Cilt Bakım Platformu.

Hem komut satırından (python app.py) hem de Spyder IDE üzerinden
doğrudan çalıştırılabilecek şekilde hazırlanmıştır.
"""

from __future__ import annotations

import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from flask import Flask, Response, jsonify, render_template, request, url_for
from werkzeug.exceptions import HTTPException, RequestEntityTooLarge
from werkzeug.middleware.proxy_fix import ProxyFix

# Spyder'da farklı bir çalışma dizininden çalıştırılsa bile yerel modüllerin bulunmasını sağlar.
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from config import Config
from database.db import (
    find_library_matches,
    get_blog_categories,
    get_blog_post_by_slug,
    get_blog_posts,
    get_ingredient_by_slug,
    get_ingredient_categories,
    get_ingredients,
    get_platform_stats,
    init_db,
)
from services.gemini_service import (
    GeminiServiceError,
    analyze_ingredients_list,
    ask_skincare_assistant,
    get_ai_status,
)
from services.security import (
    ALLOWED_ROUTINE_TIMES,
    ALLOWED_SKIN_TYPES,
    ValidationError,
    apply_rate_limit,
    validate_analysis_payload,
    validate_assistant_payload,
    validate_search_query,
)


def create_app() -> Flask:
    """SkinAI Flask uygulamasını oluşturur ve yapılandırır."""
    app = Flask(
        __name__,
        template_folder=str(BASE_DIR / "templates"),
        static_folder=str(BASE_DIR / "static"),
    )
    app.config.from_object(Config)
    app.json.ensure_ascii = False

    # Bulut platformları / ters vekil (Render, Railway, Cloudflare vb.) arkasında gerçek IP ve HTTPS tespiti.
    if app.config.get("TRUST_PROXY"):
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)  # type: ignore[assignment]

    # SQLite veritabanını oluştur ve başlangıç bilimsel içeriklerini ekle.
    init_db(app.config["DATABASE_PATH"])

    # ------------------------------------------------------------------
    # Güvenlik başlıkları ve şablon ortak değişkenleri
    # ------------------------------------------------------------------
    @app.after_request
    def add_security_headers(response: Any) -> Any:
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("Permissions-Policy", "geolocation=(), microphone=(), camera=()")
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; "
            "script-src 'self'; "
            "style-src 'self' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com data:; "
            "img-src 'self' data:; "
            "connect-src 'self'; "
            "base-uri 'self'; "
            "form-action 'self'; "
            "frame-ancestors 'none';",
        )
        return response

    def _resolve_base_url() -> str:
        """SEO meta etiketleri ve sitemap için kanonik site adresini döndürür."""
        configured = str(app.config.get("SITE_URL", "")).strip().rstrip("/")
        if configured:
            return configured
        return request.url_root.rstrip("/")

    @app.context_processor
    def inject_globals() -> dict[str, Any]:
        # API anahtarının kendisi asla şablonlara gönderilmez; yalnızca boolean durum bilgisi aktarılır.
        base_url = _resolve_base_url()
        return {
            "ai_status": get_ai_status(),
            "current_year": datetime.now().year,
            "skin_types": ALLOWED_SKIN_TYPES,
            "routine_times": ALLOWED_ROUTINE_TIMES,
            "canonical_url": f"{base_url}{request.path}",
            "google_site_verification": str(app.config.get("GOOGLE_SITE_VERIFICATION", "")).strip(),
        }

    # ------------------------------------------------------------------
    # Arama Motoru (SEO) Dosyaları: robots.txt & sitemap.xml
    # ------------------------------------------------------------------
    @app.route("/robots.txt", methods=["GET"])
    def robots_txt() -> Response:
        base_url = _resolve_base_url()
        lines = [
            "User-agent: *",
            "Allow: /",
            "Disallow: /api/",
            "",
            f"Sitemap: {base_url}/sitemap.xml",
            "",
        ]
        return Response("\n".join(lines), mimetype="text/plain; charset=utf-8")

    @app.route("/sitemap.xml", methods=["GET"])
    def sitemap_xml() -> Response:
        from xml.sax.saxutils import escape

        base_url = _resolve_base_url()
        db_path = app.config["DATABASE_PATH"]
        static_routes = [
            (url_for("index"), "weekly", "1.0", None),
            (url_for("analysis_page"), "weekly", "0.9", None),
            (url_for("assistant_page"), "weekly", "0.9", None),
            (url_for("blog_page"), "weekly", "0.8", None),
            (url_for("ingredients_page"), "weekly", "0.8", None),
        ]
        posts = get_blog_posts(db_path)

        url_entries: list[str] = []
        for path, changefreq, priority, lastmod in static_routes:
            loc = escape(f"{base_url}{path}")
            parts = [f"    <loc>{loc}</loc>"]
            if lastmod:
                parts.append(f"    <lastmod>{escape(lastmod)}</lastmod>")
            parts.append(f"    <changefreq>{changefreq}</changefreq>")
            parts.append(f"    <priority>{priority}</priority>")
            url_entries.append("  <url>\n" + "\n".join(parts) + "\n  </url>")

        for post in posts:
            loc = escape(f"{base_url}{url_for('blog_detail_page', slug=post['slug'])}")
            lastmod = escape(str(post.get("updated_date", "")))
            parts = [f"    <loc>{loc}</loc>"]
            if lastmod:
                parts.append(f"    <lastmod>{lastmod}</lastmod>")
            parts.append("    <changefreq>monthly</changefreq>")
            parts.append("    <priority>0.7</priority>")
            url_entries.append("  <url>\n" + "\n".join(parts) + "\n  </url>")

        xml_body = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(url_entries)
            + "\n</urlset>\n"
        )
        return Response(xml_body, mimetype="application/xml; charset=utf-8")

    # ------------------------------------------------------------------
    # Web Sayfaları (HTML Routes)
    # ------------------------------------------------------------------
    @app.route("/")
    def index() -> str:
        db_path = app.config["DATABASE_PATH"]
        popular_posts = get_blog_posts(db_path, popular_only=True, limit=3)
        top_ingredients = get_ingredients(db_path, limit=5)
        stats = get_platform_stats(db_path)
        return render_template(
            "index.html",
            popular_posts=popular_posts,
            top_ingredients=top_ingredients,
            stats=stats,
            active_page="home",
        )

    @app.route("/asistan")
    def assistant_page() -> str:
        return render_template("assistant.html", active_page="assistant")

    @app.route("/analiz")
    def analysis_page() -> str:
        initial_query = validate_search_query(request.args.get("q", ""), max_len=Config.MAX_INGREDIENT_TEXT_LENGTH)
        return render_template("analysis.html", initial_query=initial_query, active_page="analysis")

    @app.route("/blog")
    def blog_page() -> str:
        db_path = app.config["DATABASE_PATH"]
        selected_category = validate_search_query(request.args.get("kategori", ""), max_len=60)
        search_query = validate_search_query(request.args.get("q", ""), max_len=80)
        categories = get_blog_categories(db_path)
        if selected_category and selected_category not in categories:
            selected_category = ""
        posts = get_blog_posts(db_path, category=selected_category, query=search_query)
        return render_template(
            "blog.html",
            posts=posts,
            categories=categories,
            selected_category=selected_category,
            search_query=search_query,
            active_page="blog",
        )

    @app.route("/blog/<slug>")
    def blog_detail_page(slug: str) -> Any:
        db_path = app.config["DATABASE_PATH"]
        safe_slug = validate_search_query(slug, max_len=100)
        post = get_blog_post_by_slug(db_path, safe_slug, increment_view=True)
        if not post:
            return (
                render_template(
                    "error.html",
                    status_code=404,
                    title="Yazı bulunamadı",
                    message="Aradığınız cilt bakım yazısı mevcut değil veya taşınmış olabilir.",
                    active_page="blog",
                ),
                404,
            )
        related_posts = [p for p in get_blog_posts(db_path, limit=4) if p["slug"] != post["slug"]][:3]
        return render_template(
            "blog_detail.html",
            post=post,
            related_posts=related_posts,
            active_page="blog",
        )

    @app.route("/bilesenler")
    def ingredients_page() -> str:
        db_path = app.config["DATABASE_PATH"]
        selected_function = validate_search_query(request.args.get("islev", ""), max_len=60)
        selected_skin = validate_search_query(request.args.get("cilt", ""), max_len=40)
        search_query = validate_search_query(request.args.get("q", ""), max_len=80)
        selected_slug = validate_search_query(request.args.get("incele", ""), max_len=80)

        categories = get_ingredient_categories(db_path)
        if selected_function and selected_function not in categories:
            selected_function = ""

        skin_filters = ["Tüm ciltler", "Kuru", "Yağlı", "Karma", "Hassas", "Akneye Eğilimli", "Normal"]
        if selected_skin and selected_skin not in skin_filters:
            selected_skin = ""

        ingredients = get_ingredients(
            db_path,
            function_category=selected_function,
            skin_type=selected_skin,
            query=search_query,
        )
        return render_template(
            "ingredients.html",
            ingredients=ingredients,
            categories=categories,
            skin_filters=skin_filters,
            selected_function=selected_function,
            selected_skin=selected_skin,
            search_query=search_query,
            selected_slug=selected_slug,
            active_page="ingredients",
        )

    # ------------------------------------------------------------------
    # JSON API Uç Noktaları (Backend)
    # ------------------------------------------------------------------
    @app.route("/api/health", methods=["GET"])
    @apply_rate_limit("api", "API_RATE_LIMIT_PER_MINUTE", 60)
    def api_health() -> Any:
        return jsonify({"status": "ok", "service": "SkinAI", "ai": get_ai_status()})

    @app.route("/api/ingredients", methods=["GET"])
    @apply_rate_limit("api", "API_RATE_LIMIT_PER_MINUTE", 60)
    def api_ingredients_list() -> Any:
        db_path = app.config["DATABASE_PATH"]
        function_cat = validate_search_query(request.args.get("islev", ""), max_len=60)
        skin_filter = validate_search_query(request.args.get("cilt", ""), max_len=40)
        query = validate_search_query(request.args.get("q", ""), max_len=80)
        items = get_ingredients(db_path, function_category=function_cat, skin_type=skin_filter, query=query)
        return jsonify({"count": len(items), "ingredients": items})

    @app.route("/api/ingredients/<slug>", methods=["GET"])
    @apply_rate_limit("api", "API_RATE_LIMIT_PER_MINUTE", 60)
    def api_ingredient_detail(slug: str) -> Any:
        db_path = app.config["DATABASE_PATH"]
        safe_slug = validate_search_query(slug, max_len=80)
        item = get_ingredient_by_slug(db_path, safe_slug, increment_view=True)
        if not item:
            return jsonify({"error": "Bileşen bulunamadı.", "code": "not_found"}), 404
        return jsonify({"ingredient": item})

    @app.route("/api/assistant", methods=["POST"])
    @apply_rate_limit(
        "ai_assistant",
        "AI_RATE_LIMIT_PER_MINUTE",
        60,
        second_limit_key="AI_RATE_LIMIT_PER_HOUR",
        second_window=3600,
    )
    def api_assistant() -> Any:
        if not request.is_json:
            return (
                jsonify({"error": "İstek gövdesi JSON formatında olmalıdır.", "code": "invalid_content_type"}),
                400,
            )
        payload = request.get_json(silent=True)
        try:
            validated = validate_assistant_payload(
                payload,
                min_len=Config.MIN_QUESTION_LENGTH,
                max_len=Config.MAX_QUESTION_LENGTH,
                max_history=Config.MAX_HISTORY_MESSAGES,
            )
        except ValidationError as exc:
            return jsonify({"error": str(exc), "code": "validation_error"}), 400

        try:
            result = ask_skincare_assistant(
                message=validated["message"],
                skin_type_label=validated["skin_type_label"],
                routine_time_label=validated["routine_time_label"],
                history=validated["history"],
            )
        except GeminiServiceError as exc:
            return jsonify({"error": exc.message, "code": exc.code}), exc.status_code
        except Exception:
            return (
                jsonify(
                    {
                        "error": "Beklenmeyen bir sunucu hatası oluştu. Lütfen biraz sonra tekrar deneyin.",
                        "code": "internal_error",
                    }
                ),
                500,
            )

        return jsonify(result)

    @app.route("/api/analyze", methods=["POST"])
    @apply_rate_limit(
        "ai_analyze",
        "AI_RATE_LIMIT_PER_MINUTE",
        60,
        second_limit_key="AI_RATE_LIMIT_PER_HOUR",
        second_window=3600,
    )
    def api_analyze() -> Any:
        if not request.is_json:
            return (
                jsonify({"error": "İstek gövdesi JSON formatında olmalıdır.", "code": "invalid_content_type"}),
                400,
            )
        payload = request.get_json(silent=True)
        try:
            validated = validate_analysis_payload(
                payload,
                min_len=Config.MIN_INGREDIENT_TEXT_LENGTH,
                max_len=Config.MAX_INGREDIENT_TEXT_LENGTH,
                max_items=Config.MAX_INGREDIENT_ITEMS,
            )
        except ValidationError as exc:
            return jsonify({"error": str(exc), "code": "validation_error"}), 400

        try:
            result = analyze_ingredients_list(
                ingredients_items=validated["ingredients_items"],
                product_name=validated["product_name"],
                marketing_claim=validated["marketing_claim"],
            )
        except GeminiServiceError as exc:
            return jsonify({"error": exc.message, "code": exc.code}), exc.status_code
        except Exception:
            return (
                jsonify(
                    {
                        "error": "İçerik analizi sırasında beklenmeyen bir hata oluştu. Lütfen tekrar deneyin.",
                        "code": "internal_error",
                    }
                ),
                500,
            )

        # Gemini tarafından açıklanan maddeleri yerel bilimsel kütüphaneyle eşleştir (bağlantı rozeti için).
        db_path = app.config["DATABASE_PATH"]
        report_ingredients = result["report"].get("ingredients", [])
        inci_candidates = [str(item.get("inci_name", "")) for item in report_ingredients if isinstance(item, dict)]
        matches = find_library_matches(db_path, inci_candidates)
        for item in report_ingredients:
            if not isinstance(item, dict):
                continue
            key = str(item.get("inci_name", "")).strip().lower()
            if key in matches:
                item["library_match"] = matches[key]

        result["input_items"] = validated["ingredients_items"]
        return jsonify(result)

    # ------------------------------------------------------------------
    # Hata Yakalayıcılar (Kullanıcı dostu Türkçe yanıtlar)
    # ------------------------------------------------------------------
    @app.errorhandler(RequestEntityTooLarge)
    def handle_too_large(_err: RequestEntityTooLarge) -> Any:
        if request.path.startswith("/api/"):
            return jsonify({"error": "Gönderilen veri boyutu izin verilen sınırı aşıyor.", "code": "payload_too_large"}), 413
        return (
            render_template(
                "error.html",
                status_code=413,
                title="İstek boyutu çok büyük",
                message="Gönderilen metin güvenli boyut sınırını aşıyor. Lütfen içeriği kısaltarak tekrar deneyin.",
                active_page="",
            ),
            413,
        )

    @app.errorhandler(404)
    def handle_not_found(_err: HTTPException) -> Any:
        if request.path.startswith("/api/"):
            return jsonify({"error": "İstenen API adresi bulunamadı.", "code": "not_found"}), 404
        return (
            render_template(
                "error.html",
                status_code=404,
                title="Sayfa bulunamadı",
                message="Aradığınız sayfa SkinAI üzerinde bulunamadı.",
                active_page="",
            ),
            404,
        )

    @app.errorhandler(500)
    def handle_server_error(_err: Exception) -> Any:
        if request.path.startswith("/api/"):
            return jsonify({"error": "Sunucu tarafında beklenmeyen bir hata oluştu.", "code": "server_error"}), 500
        return (
            render_template(
                "error.html",
                status_code=500,
                title="Sunucu hatası",
                message="Beklenmeyen bir sorun oluştu. Lütfen sayfayı yenileyip tekrar deneyin.",
                active_page="",
            ),
            500,
        )

    return app


app = create_app()


def _running_in_spyder_or_ipython() -> bool:
    """Kodun Spyder veya IPython konsolu içinde çalışıp çalışmadığını tespit eder."""
    return "SPYDER_ARGS" in os.environ or "IPython" in sys.modules


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    host = Config.HOST
    port = Config.PORT
    ai_info = get_ai_status()
    in_spyder = _running_in_spyder_or_ipython()

    print("\n" + "=" * 56)
    print("  SkinAI - Yapay Zekâ Destekli Cilt Bakım Platformu")
    print("=" * 56)
    print(f"  Adres          : http://{host}:{port}")
    print(f"  Veritabanı     : {Config.DATABASE_PATH}")
    print(f"  Gemini SDK     : {'Yüklü' if ai_info['sdk_installed'] else 'Eksik (requirements.txt kurun)'}")
    print(f"  Gemini API     : {'Hazır' if ai_info['ready'] else 'Anahtar bekleniyor (.env)'}")
    if ai_info["ready"]:
        print(f"  Gemini Model   : {ai_info['model']}")
    print(f"  Çalışma Ortamı : {'Spyder / IPython' if in_spyder else 'Standart Python'}")
    print("  Durdurmak için : Ctrl+C (Spyder'da kırmızı Stop düğmesi)")
    print("=" * 56 + "\n")

    # Spyder içinde Werkzeug reloader çakışma oluşturabildiği için use_reloader=False kullanılır.
    app.run(
        host=host,
        port=port,
        debug=Config.DEBUG and not in_spyder,
        use_reloader=False,
        threaded=True,
    )
