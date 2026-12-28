/* ==========================================================================
   SkinAI — İstemci Tarafı Etkileşim Modülü
   Güvenlik: Tüm kullanıcı/AI metinleri DOM node API (textContent) ile işlenir;
   API anahtarı istemci tarafında hiçbir zaman bulunmaz.
   ========================================================================== */

(function () {
  "use strict";

  const SESSION_CHAT_KEY = "skinai_chat_history_v1";
  let lastReportPlainText = "";

  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (typeof text === "string") node.textContent = text;
    return node;
  }

  function showToast(message) {
    const toast = document.getElementById("toast");
    if (!toast) return;
    toast.textContent = message;
    toast.hidden = false;
    window.clearTimeout(showToast._timer);
    showToast._timer = window.setTimeout(() => {
      toast.hidden = true;
    }, 2800);
  }

  function copyToClipboard(text, successMsg) {
    if (!navigator.clipboard) {
      showToast("Kopyalama desteklenmiyor.");
      return;
    }
    navigator.clipboard
      .writeText(text)
      .then(() => showToast(successMsg || "Panoya kopyalandı."))
      .catch(() => showToast("Kopyalama başarısız oldu."));
  }

  /* ------------------------------------------------------------------------
     Mobil Menü
     ------------------------------------------------------------------------ */
  function initNavigation() {
    const toggle = document.getElementById("navToggle");
    const nav = document.getElementById("siteNav");
    if (!toggle || !nav) return;

    function closeNav() {
      nav.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
    }

    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });

    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", closeNav);
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") closeNav();
    });
  }

  /* ------------------------------------------------------------------------
     Hızlı Örnek Doldurma Düğmeleri (Ana Sayfa + İçerik Analizi)
     ------------------------------------------------------------------------ */
  function initSampleFillButtons() {
    document.querySelectorAll("[data-fill-target]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const targetId = btn.getAttribute("data-fill-target");
        const value = btn.getAttribute("data-fill-value") || "";
        const target = targetId ? document.getElementById(targetId) : null;
        if (!target) return;

        target.value = value;
        target.dispatchEvent(new Event("input", { bubbles: true }));

        const nameVal = btn.getAttribute("data-fill-name");
        const nameInput = document.getElementById("productNameInput");
        if (nameInput && nameVal !== null) nameInput.value = nameVal;

        const claimVal = btn.getAttribute("data-fill-claim");
        const claimInput = document.getElementById("marketingClaimInput");
        if (claimInput && claimVal !== null) claimInput.value = claimVal;

        target.focus();
      });
    });
  }

  /* ------------------------------------------------------------------------
     XSS-Güvenli Hafif Markdown Oluşturucu (Asistan Yanıtları için)
     ------------------------------------------------------------------------ */
  function appendInlineMarkdown(parent, text) {
    const tokenRegex = /(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)/g;
    let lastIndex = 0;
    let match;

    while ((match = tokenRegex.exec(text)) !== null) {
      if (match.index > lastIndex) {
        parent.appendChild(document.createTextNode(text.slice(lastIndex, match.index)));
      }
      const token = match[0];
      if (token.startsWith("**") && token.endsWith("**")) {
        parent.appendChild(el("strong", "", token.slice(2, -2)));
      } else if (token.startsWith("`") && token.endsWith("`")) {
        parent.appendChild(el("code", "", token.slice(1, -1)));
      } else if (token.startsWith("*") && token.endsWith("*")) {
        parent.appendChild(el("em", "", token.slice(1, -1)));
      } else {
        parent.appendChild(document.createTextNode(token));
      }
      lastIndex = tokenRegex.lastIndex;
    }

    if (lastIndex < text.length) {
      parent.appendChild(document.createTextNode(text.slice(lastIndex)));
    }
  }

  function renderSafeMarkdown(container, rawText) {
    container.textContent = "";
    const lines = String(rawText || "").replace(/\r\n/g, "\n").split("\n");
    let currentList = null;
    let currentListType = null;

    function flushList() {
      if (currentList) {
        container.appendChild(currentList);
        currentList = null;
        currentListType = null;
      }
    }

    lines.forEach((rawLine) => {
      const line = rawLine.trim();
      if (!line) {
        flushList();
        return;
      }

      if (/^#{1,4}\s+/.test(line)) {
        flushList();
        const headingText = line.replace(/^#{1,4}\s+/, "");
        const h = el("h3");
        appendInlineMarkdown(h, headingText);
        container.appendChild(h);
        return;
      }

      const ulMatch = line.match(/^[-*•]\s+(.*)$/);
      if (ulMatch) {
        if (currentListType !== "ul") {
          flushList();
          currentList = el("ul");
          currentListType = "ul";
        }
        const li = el("li");
        appendInlineMarkdown(li, ulMatch[1]);
        currentList.appendChild(li);
        return;
      }

      const olMatch = line.match(/^\d+[.)]\s+(.*)$/);
      if (olMatch) {
        if (currentListType !== "ol") {
          flushList();
          currentList = el("ol");
          currentListType = "ol";
        }
        const li = el("li");
        appendInlineMarkdown(li, olMatch[1]);
        currentList.appendChild(li);
        return;
      }

      flushList();
      const p = el("p");
      appendInlineMarkdown(p, line);
      container.appendChild(p);
    });

    flushList();
  }

  /* ------------------------------------------------------------------------
     Yapay Zekâ Asistanı Sayfası
     ------------------------------------------------------------------------ */
  function initAssistantPage() {
    const form = document.getElementById("assistantForm");
    const input = document.getElementById("assistantInput");
    const charCount = document.getElementById("assistantCharCount");
    const messagesBox = document.getElementById("chatMessages");
    const welcomeBox = document.getElementById("chatWelcome");
    const errorBox = document.getElementById("chatError");
    const submitBtn = document.getElementById("assistantSubmitBtn");
    const clearBtn = document.getElementById("clearChatBtn");
    const skinSelect = document.getElementById("skinTypeSelect");
    const routineSelect = document.getElementById("routineTimeSelect");

    if (!form || !input || !messagesBox) return;

    let history = [];
    try {
      const saved = sessionStorage.getItem(SESSION_CHAT_KEY);
      if (saved) {
        const parsed = JSON.parse(saved);
        if (Array.isArray(parsed)) history = parsed.slice(-10);
      }
    } catch (_err) {
      history = [];
    }

    function saveHistory() {
      try {
        sessionStorage.setItem(SESSION_CHAT_KEY, JSON.stringify(history.slice(-10)));
      } catch (_err) {
        /* sessionStorage kapalıysa sessizce bellekte devam et */
      }
    }

    function updateCounter() {
      if (charCount) charCount.textContent = `${input.value.length} / 1500`;
    }

    function scrollBottom() {
      messagesBox.scrollTop = messagesBox.scrollHeight;
    }

    function showChatError(msg) {
      if (!errorBox) return;
      errorBox.textContent = msg;
      errorBox.hidden = false;
    }

    function hideChatError() {
      if (!errorBox) return;
      errorBox.textContent = "";
      errorBox.hidden = true;
    }

    function appendMessage(role, content, modelName) {
      if (welcomeBox) welcomeBox.hidden = true;
      const row = el("div", `msg-row ${role === "user" ? "msg-user" : "msg-assistant"}`);
      const bubble = el("div", role === "user" ? "msg-bubble" : "msg-bubble md-body");

      if (role === "user") {
        bubble.textContent = content;
      } else {
        renderSafeMarkdown(bubble, content);
      }

      row.appendChild(bubble);

      if (role === "assistant") {
        const meta = el("div", "msg-meta");
        meta.appendChild(el("span", "", modelName ? `SkinAI · ${modelName}` : "SkinAI"));
        const copyBtn = el("button", "msg-copy-btn", "Yanıtı kopyala");
        copyBtn.type = "button";
        copyBtn.addEventListener("click", () => copyToClipboard(content, "Yanıt kopyalandı."));
        meta.appendChild(copyBtn);
        row.appendChild(meta);
      }

      messagesBox.appendChild(row);
      scrollBottom();
      return row;
    }

    function appendTyping() {
      if (welcomeBox) welcomeBox.hidden = true;
      const row = el("div", "msg-row msg-assistant");
      const bubble = el("div", "msg-bubble");
      const dots = el("div", "typing-dots");
      dots.appendChild(el("span"));
      dots.appendChild(el("span"));
      dots.appendChild(el("span"));
      bubble.appendChild(dots);
      row.appendChild(bubble);
      messagesBox.appendChild(row);
      scrollBottom();
      return row;
    }

    if (history.length > 0) {
      history.forEach((turn) => appendMessage(turn.role, turn.content, ""));
    }

    input.addEventListener("input", updateCounter);
    updateCounter();

    input.addEventListener("keydown", (event) => {
      if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        form.requestSubmit();
      }
    });

    document.querySelectorAll("[data-starter]").forEach((btn) => {
      btn.addEventListener("click", () => {
        input.value = btn.getAttribute("data-starter") || "";
        updateCounter();
        input.focus();
      });
    });

    if (clearBtn) {
      clearBtn.addEventListener("click", () => {
        history = [];
        try {
          sessionStorage.removeItem(SESSION_CHAT_KEY);
        } catch (_err) {
          /* ignore */
        }
        messagesBox.querySelectorAll(".msg-row").forEach((node) => node.remove());
        if (welcomeBox) welcomeBox.hidden = false;
        hideChatError();
        showToast("Sohbet geçmişi temizlendi.");
      });
    }

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      hideChatError();

      const message = input.value.trim();
      if (message.length < 3) {
        showChatError("Lütfen en az 3 karakterlik bir soru yazın.");
        return;
      }

      const historySnapshot = history.slice(-8);
      appendMessage("user", message, "");
      input.value = "";
      updateCounter();

      if (submitBtn) {
        submitBtn.disabled = true;
        const lbl = submitBtn.querySelector(".btn-label");
        if (lbl) lbl.textContent = "Yanıtlanıyor...";
      }
      const typingRow = appendTyping();

      try {
        const res = await fetch("/api/assistant", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            message,
            skin_type: skinSelect ? skinSelect.value : "belirtilmedi",
            routine_time: routineSelect ? routineSelect.value : "genel",
            history: historySnapshot,
          }),
        });
        const data = await res.json().catch(() => ({}));
        typingRow.remove();

        if (!res.ok) {
          showChatError(data.error || "Yapay zekâ servisinden yanıt alınamadı.");
          return;
        }

        appendMessage("assistant", data.answer || "", data.model || "");
        history.push({ role: "user", content: message });
        history.push({ role: "assistant", content: data.answer || "" });
        if (history.length > 10) history = history.slice(-10);
        saveHistory();
      } catch (_err) {
        typingRow.remove();
        showChatError("Sunucuya bağlanılamadı. Uygulamanın çalıştığından emin olun.");
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          const lbl = submitBtn.querySelector(".btn-label");
          if (lbl) lbl.textContent = "Gönder";
        }
      }
    });
  }

  /* ------------------------------------------------------------------------
     İçerik Analizi Sayfası
     ------------------------------------------------------------------------ */
  function countPreviewItems(raw) {
    const cleaned = raw.replace(/^\s*(i̇çindekiler|içindekiler|ingredients?|inci)\s*[:\-]\s*/i, "");
    const parts = cleaned
      .split(/[,;\n•|]+/)
      .map((s) => s.trim())
      .filter((s) => s.length >= 2);
    return new Set(parts.map((p) => p.toLowerCase())).size;
  }

  function statusClassForCompatibility(status) {
    const lower = String(status || "").toLowerCase();
    if (lower.includes("önerilmez") || lower.includes("uyumsuz")) return "status-tag-avoid";
    if (lower.includes("dikkat")) return "status-tag-caution";
    return "status-tag-good";
  }

  function statusClassForEvidence(verdict) {
    const lower = String(verdict || "").toLowerCase();
    if (lower.includes("yetersiz") || lower.includes("desteklenmez")) return "status-tag-avoid";
    if (lower.includes("kısmen")) return "status-tag-caution";
    return "status-tag-good";
  }

  function renderAnalysisReport(container, data) {
    container.textContent = "";
    const report = data.report || {};
    const ingredients = Array.isArray(report.ingredients) ? report.ingredients : [];
    const compatList = Array.isArray(report.compatibility_notes) ? report.compatibility_notes : [];
    const claimsList = Array.isArray(report.evidence_and_claims) ? report.evidence_and_claims : [];
    const guidanceList = Array.isArray(report.usage_guidance) ? report.usage_guidance : [];

    // Düz metin özetini panoya kopyalama için hazırla
    const summaryLines = [
      `SkinAI İçerik Analizi (${report.estimated_category || "Kozmetik Ürün"})`,
      `Özet: ${report.overall_summary || ""}`,
      "",
      "İçerikler:",
      ...ingredients.map(
        (i) => `- ${i.inci_name || ""} (${i.function_category || ""}): ${i.purpose || ""}`
      ),
      "",
      `Uyarı: ${report.disclaimer || ""}`,
    ];
    lastReportPlainText = summaryLines.join("\n");

    // 1. Genel Değerlendirme Kartı
    const overview = el("section", "report-overview");
    const headTop = el("div", "report-head-top");
    const titleWrap = el("div");
    titleWrap.appendChild(el("span", "section-kicker", report.estimated_category || "Formülasyon Özeti"));
    titleWrap.appendChild(el("h2", "", report.primary_focus || "Genel İçerik Değerlendirmesi"));
    headTop.appendChild(titleWrap);

    const actions = el("div", "report-actions");
    const copyBtn = el("button", "btn btn-secondary btn-sm", "Özeti Kopyala");
    copyBtn.type = "button";
    copyBtn.addEventListener("click", () => copyToClipboard(lastReportPlainText, "Analiz özeti kopyalandı."));
    const printBtn = el("button", "btn btn-ghost btn-sm", "Yazdır / PDF");
    printBtn.type = "button";
    printBtn.addEventListener("click", () => window.print());
    actions.appendChild(copyBtn);
    actions.appendChild(printBtn);
    headTop.appendChild(actions);

    overview.appendChild(headTop);
    overview.appendChild(el("p", "page-subtitle", report.overall_summary || ""));

    const funcCounts = {};
    ingredients.forEach((item) => {
      const cat = String(item.function_category || "Diğer").trim();
      funcCounts[cat] = (funcCounts[cat] || 0) + 1;
    });

    const metaPills = el("div", "report-meta-pills");
    metaPills.appendChild(el("span", "category-tag", `${data.analyzed_count || ingredients.length} madde incelendi`));
    if (data.model) metaPills.appendChild(el("span", "category-tag", `Model: ${data.model}`));
    Object.entries(funcCounts).forEach(([cat, count]) => {
      metaPills.appendChild(el("span", "evidence-pill evidence-high", `${cat}: ${count}`));
    });
    overview.appendChild(metaPills);
    container.appendChild(overview);

    // 2. Madde Madde Açıklamalar
    if (ingredients.length > 0) {
      const ingSection = el("section", "panel-card");
      ingSection.appendChild(el("h2", "report-block-title", "İçerik Maddelerinin Tek Tek Açıklaması"));
      const grid = el("div", "report-ing-grid");

      ingredients.forEach((item) => {
        const card = el("article", "report-ing-card");
        const head = el("div", "report-ing-head");
        const left = el("div");
        left.appendChild(el("h3", "", item.inci_name || "Bileşen"));
        if (item.turkish_name) left.appendChild(el("p", "report-ing-sub", item.turkish_name));
        head.appendChild(left);

        const evLabel = String(item.evidence_level || "Orta");
        const evClass = evLabel.toLowerCase().includes("yüksek") ? "evidence-high" : "evidence-medium";
        head.appendChild(el("span", `evidence-pill ${evClass}`, `${evLabel} Kanıt`));
        card.appendChild(head);

        if (item.function_category) {
          const funcRow = el("div");
          funcRow.appendChild(el("span", "func-pill", item.function_category));
          card.appendChild(funcRow);
        }

        if (item.purpose) {
          const p = el("p");
          p.appendChild(el("strong", "", "Kullanım amacı: "));
          p.appendChild(document.createTextNode(item.purpose));
          card.appendChild(p);
        }

        if (item.scientific_explanation) {
          card.appendChild(el("p", "", item.scientific_explanation));
        }

        if (item.sensitivity_note) {
          const note = el("p", "sensitivity-line");
          note.appendChild(el("strong", "", "Hassasiyet notu: "));
          note.appendChild(document.createTextNode(item.sensitivity_note));
          card.appendChild(note);
        }

        if (item.library_match && item.library_match.slug) {
          const link = el(
            "a",
            "library-link-badge",
            `SkinAI Kütüphanesinde İncele: ${item.library_match.name} →`
          );
          link.href = `/bilesenler?incele=${encodeURIComponent(item.library_match.slug)}`;
          card.appendChild(link);
        }

        grid.appendChild(card);
      });

      ingSection.appendChild(grid);
      container.appendChild(ingSection);
    }

    // 3. Birlikte Kullanım & Uyumluluk Bilgileri
    if (compatList.length > 0) {
      const compatSection = el("section", "panel-card");
      compatSection.appendChild(el("h2", "report-block-title", "Birlikte Kullanım ve Uyumluluk Bilgileri"));
      const grid = el("div", "compat-grid");
      compatList.forEach((item) => {
        const card = el("article", "compat-card");
        card.appendChild(
          el("span", `status-badge ${statusClassForCompatibility(item.status)}`, item.status || "Bilgi")
        );
        card.appendChild(el("h4", "", item.pair || "Bileşen Eşleşmesi"));
        card.appendChild(el("p", "", item.explanation || ""));
        grid.appendChild(card);
      });
      compatSection.appendChild(grid);
      container.appendChild(compatSection);
    }

    // 4. Bilimsel Dayanak ve İddia Kontrolü
    if (claimsList.length > 0) {
      const claimsSection = el("section", "panel-card");
      claimsSection.appendChild(el("h2", "report-block-title", "Bilimsel Gerçeklik ve İddia Kontrolü"));
      const grid = el("div", "claims-grid");
      claimsList.forEach((item) => {
        const card = el("article", "claim-card");
        card.appendChild(
          el("span", `status-badge ${statusClassForEvidence(item.verdict)}`, item.verdict || "Değerlendirme")
        );
        card.appendChild(el("h4", "", item.claim || "Kozmetik İddia"));
        card.appendChild(el("p", "", item.explanation || ""));
        grid.appendChild(card);
      });
      claimsSection.appendChild(grid);
      container.appendChild(claimsSection);
    }

    // 5. Genel Kullanım İpuçları ve Tıbbi Uyarı
    const bottomSection = el("section", "panel-card");
    if (guidanceList.length > 0) {
      bottomSection.appendChild(el("h2", "report-block-title", "Genel Kullanım Notları"));
      const ul = el("ul", "guidance-list");
      guidanceList.forEach((tip) => ul.appendChild(el("li", "", String(tip))));
      bottomSection.appendChild(ul);
    }

    const disc = el("div", "disclaimer-box mt-lg");
    disc.appendChild(el("strong", "", "Tıbbi Bilgilendirme Uyarısı"));
    disc.appendChild(
      el(
        "p",
        "",
        report.disclaimer ||
          "Bu analiz yalnızca kozmetik içerik bilgilendirmesi amaçlıdır; tıbbi teşhis koymaz, hastalık tedavisi önermez ve dermatolog yerine geçmez."
      )
    );
    bottomSection.appendChild(disc);
    container.appendChild(bottomSection);

    container.hidden = false;
    container.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function initAnalysisPage() {
    const form = document.getElementById("analysisForm");
    const textarea = document.getElementById("ingredientsInput");
    const productInput = document.getElementById("productNameInput");
    const claimInput = document.getElementById("marketingClaimInput");
    const charCount = document.getElementById("analysisCharCount");
    const detectedPreview = document.getElementById("detectedPreview");
    const detectedCount = document.getElementById("detectedCount");
    const clearBtn = document.getElementById("clearAnalysisBtn");
    const submitBtn = document.getElementById("analyzeSubmitBtn");
    const loadingBox = document.getElementById("analysisLoading");
    const errorBox = document.getElementById("analysisError");
    const resultsBox = document.getElementById("analysisResults");

    if (!form || !textarea) return;

    function updatePreview() {
      const value = textarea.value;
      if (charCount) charCount.textContent = `${value.length} / 4000`;
      const count = countPreviewItems(value);
      if (detectedPreview && detectedCount) {
        detectedCount.textContent = `${count}`;
        detectedPreview.hidden = count === 0;
      }
    }

    textarea.addEventListener("input", updatePreview);
    updatePreview();

    if (clearBtn) {
      clearBtn.addEventListener("click", () => {
        textarea.value = "";
        if (productInput) productInput.value = "";
        if (claimInput) claimInput.value = "";
        if (errorBox) errorBox.hidden = true;
        if (resultsBox) resultsBox.hidden = true;
        updatePreview();
        textarea.focus();
      });
    }

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      if (errorBox) errorBox.hidden = true;
      if (resultsBox) resultsBox.hidden = true;

      const ingredientsText = textarea.value.trim();
      if (ingredientsText.length < 3) {
        if (errorBox) {
          errorBox.textContent = "Lütfen analiz için ürünün içerik listesini (INCI) yapıştırın.";
          errorBox.hidden = false;
        }
        return;
      }

      if (loadingBox) loadingBox.hidden = false;
      if (submitBtn) {
        submitBtn.disabled = true;
        const lbl = submitBtn.querySelector(".btn-label");
        if (lbl) lbl.textContent = "Analiz Ediliyor...";
      }

      try {
        const res = await fetch("/api/analyze", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            ingredients_text: ingredientsText,
            product_name: productInput ? productInput.value.trim() : "",
            marketing_claim: claimInput ? claimInput.value.trim() : "",
          }),
        });
        const data = await res.json().catch(() => ({}));

        if (!res.ok) {
          if (errorBox) {
            errorBox.textContent = data.error || "İçerik analizi tamamlanamadı.";
            errorBox.hidden = false;
          }
          return;
        }

        if (resultsBox) renderAnalysisReport(resultsBox, data);
      } catch (_err) {
        if (errorBox) {
          errorBox.textContent = "Sunucuya bağlanılamadı. Lütfen uygulamanın çalıştığından emin olun.";
          errorBox.hidden = false;
        }
      } finally {
        if (loadingBox) loadingBox.hidden = true;
        if (submitBtn) {
          submitBtn.disabled = false;
          const lbl = submitBtn.querySelector(".btn-label");
          if (lbl) lbl.textContent = "İçeriği Analiz Et";
        }
      }
    });
  }

  /* ------------------------------------------------------------------------
     Bileşen Kütüphanesi Modal Penceresi
     ------------------------------------------------------------------------ */
  function renderIngredientModal(container, ing) {
    container.textContent = "";

    const header = el("div", "modal-header-block");
    const badgeRow = el("div", "report-meta-pills");
    badgeRow.appendChild(el("span", "func-pill", ing.function_category));
    const evClass = ing.evidence_level === "Yüksek" ? "evidence-high" : "evidence-medium";
    badgeRow.appendChild(el("span", `evidence-pill ${evClass}`, `${ing.evidence_level} Kanıt`));
    header.appendChild(badgeRow);

    const title = el("h2", "", ing.name);
    title.id = "modalIngredientTitle";
    header.appendChild(title);
    header.appendChild(el("p", "report-ing-sub", `${ing.turkish_name} · INCI: ${ing.inci_name}`));
    header.appendChild(el("p", "page-subtitle", ing.summary));
    container.appendChild(header);

    function addTextSection(heading, bodyText) {
      const sec = el("div", "modal-section");
      sec.appendChild(el("h3", "", heading));
      sec.appendChild(el("p", "", bodyText));
      container.appendChild(sec);
    }

    addTextSection("Etki Mekanizması", ing.mechanism);
    addTextSection("Yaygın Kullanım Konsantrasyonu", ing.typical_concentration);
    addTextSection("Kullanım İpuçları", ing.usage_tips);

    if (Array.isArray(ing.suitable_skin_types) && ing.suitable_skin_types.length > 0) {
      const sec = el("div", "modal-section");
      sec.appendChild(el("h3", "", "Uygun Cilt Tipleri"));
      const row = el("div", "modal-pill-list");
      ing.suitable_skin_types.forEach((st) => row.appendChild(el("span", "skin-tag", st)));
      sec.appendChild(row);
      container.appendChild(sec);
    }

    if (Array.isArray(ing.compatible_with) && ing.compatible_with.length > 0) {
      const sec = el("div", "modal-section");
      sec.appendChild(el("h3", "", "Birlikte Kullanıma Genellikle Uyumlu"));
      const row = el("div", "modal-pill-list");
      ing.compatible_with.forEach((c) => row.appendChild(el("span", "evidence-pill evidence-high", c)));
      sec.appendChild(row);
      container.appendChild(sec);
    }

    if (Array.isArray(ing.caution_with) && ing.caution_with.length > 0) {
      const sec = el("div", "modal-section");
      sec.appendChild(el("h3", "", "Dikkat Edilmesi Gerekenler"));
      const ul = el("ul");
      ing.caution_with.forEach((item) => ul.appendChild(el("li", "", item)));
      sec.appendChild(ul);
      container.appendChild(sec);
    }

    addTextSection("Bilimsel Not & Kanıt Sınırı", ing.scientific_notes);

    const footerActions = el("div", "article-actions");
    const askLink = el("a", "btn btn-primary btn-sm", "Bu Bileşeni AI Asistana Sor");
    askLink.href = "/asistan";
    const meta = el("span", "meta-subtle", `Toplam ${ing.view_count} kez incelendi`);
    footerActions.appendChild(meta);
    footerActions.appendChild(askLink);
    container.appendChild(footerActions);
  }

  function initIngredientsPage() {
    const filterForm = document.getElementById("ingredientFilterForm");
    const skinSelect = document.getElementById("ingredientSkinFilter");
    if (filterForm && skinSelect) {
      skinSelect.addEventListener("change", () => filterForm.submit());
    }

    const modal = document.getElementById("ingredientModal");
    const modalBody = document.getElementById("ingredientModalBody");
    const closeBtn = document.getElementById("closeIngredientModal");
    if (!modal || !modalBody) return;

    function closeModal() {
      modal.hidden = true;
      document.body.style.overflow = "";
    }

    async function openIngredient(slug) {
      modalBody.textContent = "Yükleniyor...";
      modal.hidden = false;
      document.body.style.overflow = "hidden";

      try {
        const res = await fetch(`/api/ingredients/${encodeURIComponent(slug)}`);
        const data = await res.json().catch(() => ({}));
        if (!res.ok || !data.ingredient) {
          modalBody.textContent = data.error || "Bileşen bilgisi yüklenemedi.";
          return;
        }
        renderIngredientModal(modalBody, data.ingredient);

        const counter = document.querySelector(`[data-view-counter="${slug}"]`);
        if (counter) counter.textContent = `${data.ingredient.view_count} inceleme`;
      } catch (_err) {
        modalBody.textContent = "Bağlantı hatası nedeniyle detaylar yüklenemedi.";
      }
    }

    document.querySelectorAll("[data-open-ingredient]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const slug = btn.getAttribute("data-open-ingredient");
        if (slug) openIngredient(slug);
      });
    });

    if (closeBtn) closeBtn.addEventListener("click", closeModal);
    modal.addEventListener("click", (event) => {
      if (event.target === modal) closeModal();
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && !modal.hidden) closeModal();
    });

    const section = document.querySelector("[data-initial-slug]");
    const initialSlug = section ? section.getAttribute("data-initial-slug") : "";
    if (initialSlug) openIngredient(initialSlug);
  }

  /* ------------------------------------------------------------------------
     Başlatma
     ------------------------------------------------------------------------ */
  document.addEventListener("DOMContentLoaded", () => {
    initNavigation();
    initSampleFillButtons();

    const page = document.body.getAttribute("data-page");
    if (page === "assistant") initAssistantPage();
    if (page === "analysis") initAnalysisPage();
    if (page === "ingredients") initIngredientsPage();
  });
})();
