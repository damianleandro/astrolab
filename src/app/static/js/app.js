/**
 * AstroLab Open — Frontend ES Module
 * Connects editorial UI with FastAPI backend, native <dialog> source citations,
 * interactive SVG chart wheel, Living Almanac, Encyclopedic Atlas, Educational
 * Synastry, Multi-School Comparator, Tarot, Private Browser Storage (with JSON
 * Export/Import) & Glossary.
 */

import { renderNatalWheel } from "/static/js/chart-wheel.js";

const STORAGE_KEYS = {
  profiles: "astrolab_v1_profiles",
  journal: "astrolab_v1_journal",
  activeProfile: "astrolab_v1_active_profile",
  theme: "astrolab-theme",
  coverIdx: "astrolab_v2_cover_idx",
};

const HERO_COVERS = [
  {
    src: "/static/img/astrolabe.jpg",
    caption: "Esfera armilar clásica — referencia histórica de la eclíptica y los círculos celestes.",
    alt: "Grabado clásico de una esfera armilar astronómica sobre fondo marfil con anillos zodiacales.",
  },
  {
    src: "/static/img/covers/lunar_cycle.svg",
    caption: "Lámina del ciclo sinódico — las ocho fases de iluminación de la Luna.",
    alt: "Lámina astronómica editorial del ciclo sinódico lunar con las ocho fases de iluminación.",
  },
  {
    src: "/static/img/covers/ecliptic_seasons.svg",
    caption: "Lámina de la eclíptica — inclinación de 23,4°, equinoccios y solsticios.",
    alt: "Lámina editorial de la eclíptica solar mostrando la inclinación axial de 23,4 grados, equinoccios y solsticios.",
  },
  {
    src: "/static/img/covers/planetary_aspects.svg",
    caption: "Geometría ptolemaica — órbitas planetarias y ángulos mayores (60°, 90°, 120°).",
    alt: "Lámina geométrica de aspectos ptolemaicos con ángulos de 60, 90 y 120 grados sobre fondo marfil.",
  },
];

const QUIZ_QUESTIONS = [
  {
    id: "q1",
    topic: "Astronomía orbital",
    question: "Cuando escuchas que «Mercurio o Marte está retrógrado», ¿qué ocurre realmente en el espacio?",
    options: [
      "El planeta frena y gira físicamente al revés alrededor del Sol durante varias semanas.",
      "Es un efecto óptico de perspectiva (paralaje) al adelantarse la Tierra y el otro planeta en sus órbitas.",
      "El planeta se aleja temporalmente del plano de la eclíptica y desaparece del cielo nocturno.",
    ],
    correctIndex: 1,
    explanation:
      "Ningún planeta invierte jamás su órbita. La retrogradación es un fenómeno aparente de perspectiva desde la Tierra —como cuando adelantas a un coche más lento en autopista y parece retroceder contra el paisaje—.",
    sources: ["IAU-NASA", "SWISS"],
  },
  {
    id: "q2",
    topic: "Zodíaco tropical vs. sidéreo",
    question: "¿Por qué tu signo solar en astrología Védica (Jyotish) suele estar ~24° detrás de tu signo Occidental?",
    options: [
      "Porque el zodíaco Occidental (tropical) se ancla a las estaciones (equinoccio de marzo) y el Védico (sidéreo) a las estrellas fijas, desplazadas por la precesión de los equinoccios.",
      "Porque en India se utiliza un calendario puramente lunar que siempre resta un mes a la fecha de nacimiento.",
      "Porque las latitudes del hemisferio norte y sur invierten el orden de los doce signos.",
    ],
    correctIndex: 0,
    explanation:
      "La precesión axial de la Tierra (~1° cada 72 años) ha acumulado unos ~24° de diferencia (ayanamsa Lahiri) entre el punto vernal estacional (0° Aries tropical) y el fondo estelar fijo usado en Jyotish.",
    sources: ["IAU-NASA", "PAR-BPHS", "PTO-150"],
  },
  {
    id: "q3",
    topic: "Ascendente y Casas",
    question: "¿Por qué AstroLab omite el Ascendente y las 12 Casas cuando marcas «hora de nacimiento desconocida»?",
    options: [
      "Porque los planetas rápidos tampoco pueden calcularse sin la hora exacta.",
      "Porque el Ascendente es el grado del horizonte este que rota ~1° cada 4 minutos y cambia de signo aproximadamente cada 2 horas.",
      "Porque solo el sistema Placidus depende de la hora, mientras que Signos Enteros funciona sin ella.",
    ],
    correctIndex: 1,
    explanation:
      "El Ascendente depende directamente de la rotación diaria de la Tierra en tu ciudad: cambia de signo cada ~2 horas. Tanto Signos Enteros como Placidus necesitan el Ascendente para situar las 12 casas con rigor.",
    sources: ["SWISS", "VAL-175", "BREN-2017"],
  },
  {
    id: "q4",
    topic: "Tránsitos en vivo",
    question: "En tus tránsitos de hoy, ¿qué diferencia a un aspecto «aplicativo» de uno «separativo»?",
    options: [
      "Aplicativo significa que es armónico (trígono/sextil) y separativo significa que es tenso (cuadratura/oposición).",
      "Aplicativo solo aplica a planetas lentos (Saturno–Plutón) y separativo a planetas rápidos (Sol–Marte).",
      "Aplicativo indica que el planeta en tránsito se está acercando al punto exacto (orbe disminuyendo); separativo indica que ya pasó el exacto y comienza a alejarse.",
    ],
    correctIndex: 2,
    explanation:
      "La fase aplicativo/separativo describe la dirección geométrica del orbe: los tránsitos aplicativos suelen sentirse como energía en ascenso o preparación, mientras que los separativos acompañan la integración y el cierre.",
    sources: ["HAN-1976", "BRA-1992"],
  },
  {
    id: "q5",
    topic: "Pensamiento crítico",
    question: "¿Para qué sirve el «enunciado de control aleatorio» en el Diario y Auditoría de AstroLab?",
    options: [
      "Para comprobar con honestidad si tus aciertos superan el efecto Barnum/Forer (la tendencia humana a ver como «muy exactas» frases generales).",
      "Para corregir automáticamente el huso horario de nacimiento si hay margen de error.",
      "Para sustituir los aspectos mayores por cartas de Tarot cuando no hay tránsitos.",
    ],
    correctIndex: 0,
    explanation:
      "Bertram Forer (1949) demostró que tendemos a sentir como muy personales descripciones vagas. Comparar tus notas astrológicas con enunciados de control al azar te da criterio propio sin autoengaño.",
    sources: ["EPIST-FORER", "EPIST-CARLSON"],
  },
  {
    id: "q6",
    topic: "Astrología China (BaZi)",
    question: "¿Qué marca realmente el cambio de año y de mes en los Cuatro Pilares del Destino (BaZi)?",
    options: [
      "Siempre el 1 de enero del calendario gregoriano moderno.",
      "Los 24 términos solares astronómicos (Jieqi) sobre la eclíptica —como Li Chun (~4 de febrero, 315° del Sol)—, no solo el Año Nuevo Lunar.",
      "La fase de Luna Llena más cercana al solsticio de verano.",
    ],
    correctIndex: 1,
    explanation:
      "Aunque el Año Nuevo chino popular sigue el calendario lunisolar, el sistema BaZi fija los pilares de Año y Mes según la longitud eclíptica exacta del Sol (Jieqi), empezando el año solar en Li Chun (~4 de febrero).",
    sources: ["LIU-BAZI", "YAP-BAZI", "SWISS"],
  },
];

const RANDOM_CONTROL_STATEMENTS = [
  "En estos días surgirá una conversación inesperada que aclarará un asunto pendiente.",
  "Notarás una necesidad mayor de ordenar tus tiempos o descansar del ruido habitual.",
  "Un detalle práctico pequeño requerirá revisión antes de dar por cerrada una tarea.",
  "Sentirás impulso de retomar un proyecto personal o idea que habías postergado.",
  "Una persona cercana reflejará una preocupación parecida a la tuya, abriendo diálogo útil.",
  "Te convendrá equilibrar entusiasmo con paciencia frente a una decisión cotidiana.",
];

const state = {
  cities: [],
  sourcesList: [],
  sourcesMap: new Map(),
  sourceFilter: "all",
  sourceQuery: "",
  activeProfile: null, // { nombre, fecha, hora, hora_desconocida, ciudad, lat, lon, timezone, sistema_casas }
  currentData: null, // { carta_natal, escuelas, transitos_hoy, tarot_personal }
  lifeCyclesData: null,
  transitWriterData: null,
  transitCalendarData: null,
  houseComparisonData: null,
  coverIndex: 0,
  quizAnswers: {},
  biWheelEnabled: false,
  extendedMode: true,
  activeInspector: null, // { type: 'planet'|'aspect'|'transit', data }
  almanacData: null,
  atlasData: null,
  atlasTab: "signs",
  atlasQuery: "",
  glossaryLoaded: false,
  glossaryEntries: [],
  glossaryCategory: "all",
  glossaryQuery: "",
  tarotGallery: null,
  tarotTab: "draw",
  profiles: [],
  journal: [],
};

// =========================================================================
// Helpers
// =========================================================================
function escapeHtml(str) {
  return String(str ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function announce(msg) {
  const region = document.getElementById("live-status");
  if (!region) return;
  region.textContent = "";
  setTimeout(() => {
    region.textContent = msg;
  }, 40);
}

async function api(url, options = {}) {
  const headers = { ...(options.headers || {}) };
  if (options.body && !headers["Content-Type"]) {
    headers["Content-Type"] = "application/json";
  }
  const res = await fetch(url, {
    ...options,
    headers,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.detail || `Error HTTP ${res.status}`);
  }
  return data;
}

function renderSourceChips(sources = []) {
  if (!sources || !sources.length) return "";
  return `
    <div class="sources-row" aria-label="Fuentes citadas">
      ${sources
        .map(
          (s) =>
            `<button type="button" class="cite-chip" data-source-id="${escapeHtml(s.id)}">${escapeHtml(s.short)}</button>`
        )
        .join("")}
    </div>
  `;
}

function dignityToGlossarySlug(status = "") {
  const s = String(status).toLowerCase();
  if (s.includes("peregrino")) return "peregrino";
  if (s.includes("transpersonal") || s.includes("punto")) return "transpersonales";
  return "dignidades";
}

function renderRetroPillButton(label = "℞ Retrógrado") {
  return `<button type="button" class="retro-pill pill-link" data-glossary-slug="retrogrado" title="Ver explicación, simulador orbital y video en el Glosario">${escapeHtml(label)}</button>`;
}

function renderDignityPillButton(status) {
  const slug = dignityToGlossarySlug(status);
  return `<button type="button" class="dignity-pill pill-link" data-glossary-slug="${slug}" title="Ver explicación de ${escapeHtml(status)} en el Glosario">${escapeHtml(status)}</button>`;
}

function formatParagraphs(text = "") {
  return String(text || "")
    .split(/\n{2,}/)
    .map((p) => p.trim())
    .filter(Boolean)
    .map((p) => `<p>${escapeHtml(p)}</p>`)
    .join("");
}

// =========================================================================
// RFC 5545 iCalendar (.ics) Export Utility
// =========================================================================
function escapeIcsText(text = "") {
  return String(text || "")
    .replaceAll("\\", "\\\\")
    .replaceAll("\r\n", "\\n")
    .replaceAll("\n", "\\n")
    .replaceAll(",", "\\,")
    .replaceAll(";", "\\;");
}

function toIcsUtcStamp(dateObj) {
  const pad = (n) => String(n).padStart(2, "0");
  return (
    `${dateObj.getUTCFullYear()}${pad(dateObj.getUTCMonth() + 1)}${pad(dateObj.getUTCDate())}` +
    `T${pad(dateObj.getUTCHours())}${pad(dateObj.getUTCMinutes())}${pad(dateObj.getUTCSeconds())}Z`
  );
}

function parseUtcStringToDate(utcStr = "") {
  const m = String(utcStr || "").match(/^(\d{4})-(\d{2})-(\d{2})(?:\s+(\d{2}):(\d{2}))?/);
  if (!m) return null;
  const [, y, mo, d, h = "12", mi = "00"] = m;
  return new Date(Date.UTC(Number(y), Number(mo) - 1, Number(d), Number(h), Number(mi), 0));
}

function formatIcsDateOnly(dateStr = "") {
  const m = String(dateStr || "").match(/^(\d{4})-(\d{2})-(\d{2})/);
  if (!m) return null;
  const d = new Date(Date.UTC(Number(m[1]), Number(m[2]) - 1, Number(m[3])));
  const next = new Date(d.getTime() + 24 * 60 * 60 * 1000);
  const pad = (n) => String(n).padStart(2, "0");
  return {
    start: `${d.getUTCFullYear()}${pad(d.getUTCMonth() + 1)}${pad(d.getUTCDate())}`,
    end: `${next.getUTCFullYear()}${pad(next.getUTCMonth() + 1)}${pad(next.getUTCDate())}`,
  };
}

function downloadIcsFile(filename, events = []) {
  if (!events || !events.length) {
    announce("No hay eventos disponibles para exportar al calendario.");
    return;
  }
  const nowStamp = toIcsUtcStamp(new Date());
  const lines = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//AstroLab Open//Almanaque Celeste v2.2//ES",
    "CALSCALE:GREGORIAN",
    "METHOD:PUBLISH",
  ];

  events.forEach((ev, idx) => {
    const uid = `${ev.uid || `astrolab-${Date.now()}-${idx}`}@astrolab.open`;
    lines.push("BEGIN:VEVENT");
    lines.push(`UID:${uid}`);
    lines.push(`DTSTAMP:${nowStamp}`);
    if (ev.allDay && ev.dateStr) {
      const span = formatIcsDateOnly(ev.dateStr);
      if (span) {
        lines.push(`DTSTART;VALUE=DATE:${span.start}`);
        lines.push(`DTEND;VALUE=DATE:${span.end}`);
      }
    } else {
      const startDt = ev.startDate instanceof Date ? ev.startDate : parseUtcStringToDate(ev.utcDatetime || ev.dateStr);
      if (startDt) {
        const endDt = new Date(startDt.getTime() + (ev.durationMinutes || 60) * 60 * 1000);
        lines.push(`DTSTART:${toIcsUtcStamp(startDt)}`);
        lines.push(`DTEND:${toIcsUtcStamp(endDt)}`);
      }
    }
    lines.push(`SUMMARY:${escapeIcsText(ev.summary || "Evento AstroLab Open")}`);
    if (ev.description) {
      lines.push(`DESCRIPTION:${escapeIcsText(ev.description)}`);
    }
    lines.push("END:VEVENT");
  });

  lines.push("END:VCALENDAR");
  const blob = new Blob([lines.join("\r\n") + "\r\n"], { type: "text/calendar;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename.endsWith(".ics") ? filename : `${filename}.ics`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
  announce(`Calendario exportado (${events.length} eventos en ${a.download}).`);
}

// =========================================================================
// Function 1: Dynamic Hero Cover + Daily Celestial Milestone
// =========================================================================
function applyHeroCover(idx) {
  const safeIdx = ((idx % HERO_COVERS.length) + HERO_COVERS.length) % HERO_COVERS.length;
  state.coverIndex = safeIdx;
  const cover = HERO_COVERS[safeIdx];
  const img = document.getElementById("hero-cover-img");
  const caption = document.getElementById("hero-cover-caption");
  const counter = document.getElementById("hero-cover-counter");
  if (img) {
    img.src = cover.src;
    img.alt = cover.alt;
  }
  if (caption) caption.textContent = cover.caption;
  if (counter) counter.textContent = `Lámina ${safeIdx + 1} / ${HERO_COVERS.length}`;
}

function initHeroCover() {
  let nextIdx = 0;
  try {
    const prev = localStorage.getItem(STORAGE_KEYS.coverIdx);
    if (prev !== null && !Number.isNaN(Number(prev))) {
      nextIdx = (Number(prev) + 1) % HERO_COVERS.length;
    }
    localStorage.setItem(STORAGE_KEYS.coverIdx, String(nextIdx));
  } catch {
    nextIdx = 0;
  }
  applyHeroCover(nextIdx);

  document.getElementById("btn-cycle-cover")?.addEventListener("click", () => {
    const rotated = (state.coverIndex + 1) % HERO_COVERS.length;
    try {
      localStorage.setItem(STORAGE_KEYS.coverIdx, String(rotated));
    } catch {
      // ignore storage errors
    }
    applyHeroCover(rotated);
    announce(`Lámina de portada cambiada a: ${HERO_COVERS[rotated].caption}`);
  });
}

function daysUntilUtcDatetime(utcStr) {
  const dt = parseUtcStringToDate(utcStr);
  if (!dt) return null;
  const diffMs = dt.getTime() - Date.now();
  return Math.max(0, Math.round(diffMs / (24 * 60 * 60 * 1000)));
}

function renderDailyMilestoneCard() {
  const card = document.getElementById("daily-milestone-card");
  if (!card) return;
  const kickerEl = document.getElementById("daily-milestone-kicker");
  const badgeEl = document.getElementById("daily-milestone-badge");
  const titleEl = document.getElementById("daily-milestone-heading");
  const descEl = document.getElementById("daily-milestone-desc");
  const actionsEl = document.getElementById("daily-milestone-actions");

  const alm = state.almanacData;
  const personalTransits = state.currentData?.transitos_hoy?.transits || [];
  const hasProfile = Boolean(state.activeProfile && state.currentData?.carta_natal);

  if (hasProfile && personalTransits.length > 0) {
    const top = personalTransits[0];
    const nameLabel = getActiveProfileDisplayName();
    kickerEl.textContent = `Hito celeste a destacar hoy · ${nameLabel}`;
    badgeEl.textContent = `Orbe ${top.orb}° · ${(top.phase || "").split(" ")[0] || "Activo"}`;
    titleEl.textContent = `${top.glyph_a} ${top.planet_a} ${top.glyph} tu ${top.planet_b} natal (${top.aspect})`;
    descEl.textContent =
      top.plain_explanation ||
      `${top.summary} ${top.duration_hint ? `Duración estimada: ${top.duration_hint}.` : ""}`;
    actionsEl.innerHTML = `
      <button type="button" id="btn-milestone-transits" class="btn btn-primary btn-sm">Ir a Tus Tránsitos →</button>
      <button type="button" class="btn btn-ghost btn-sm" data-jump-view="cielo">Ver Almanaque</button>
    `;
    document.getElementById("btn-milestone-transits")?.addEventListener("click", () => {
      switchView("carta");
      activateChartSubtab("transitos");
      document.getElementById("details-explorer-heading")?.scrollIntoView({ behavior: "smooth", block: "start" });
    });
    return;
  }

  if (!alm) return;
  const nextLun = alm.lunations?.[0];
  const nextIng = alm.ingresses?.[0];
  const retros = alm.retrogrades || [];

  kickerEl.textContent = "Hito celeste a destacar hoy · Almanaque vivo";
  if (nextLun) {
    const d = daysUntilUtcDatetime(nextLun.utc_datetime);
    const whenTxt = d === 0 ? "Hoy" : d === 1 ? "En 1 día" : d !== null ? `En ${d} días` : nextLun.local_date;
    badgeEl.textContent = `${whenTxt} · ${nextLun.local_date}`;
    titleEl.textContent = `${nextLun.emoji} Próxima ${nextLun.type} exacta en ${nextLun.sign_glyph} ${nextLun.sign}`;
    descEl.textContent = `${nextLun.formatted} (${nextLun.local_datetime} hora local). ${nextLun.note}`;
  } else if (nextIng) {
    const d = daysUntilUtcDatetime(nextIng.utc_datetime);
    const whenTxt = d === 0 ? "Hoy" : d === 1 ? "En 1 día" : d !== null ? `En ${d} días` : nextIng.local_date;
    badgeEl.textContent = `${whenTxt} · ${nextIng.local_date}`;
    titleEl.textContent = `${nextIng.glyph} Ingreso de ${nextIng.planet} en ${nextIng.to_sign_glyph} ${nextIng.to_sign}`;
    descEl.textContent = nextIng.note;
  } else if (retros.length) {
    const r = retros[0];
    badgeEl.textContent = `${retros.length} retrógrado${retros.length > 1 ? "s" : ""} hoy`;
    titleEl.textContent = `${r.glyph} ${r.name} retrógrado aparente (℞) en ${r.formatted}`;
    descEl.textContent = r.retrograde_note;
  } else {
    badgeEl.textContent = alm.sky_today?.moon_phase?.name || "Cielo hoy";
    titleEl.textContent = `☉ ${alm.solar_season?.season_title || "Temporada solar activa"}`;
    descEl.textContent = alm.solar_season?.editorial_note || "";
  }

  actionsEl.innerHTML = `
    <button type="button" class="btn btn-secondary btn-sm" data-jump-view="cielo">Abrir Almanaque completo →</button>
  `;
}

function showFormError(id, msg) {
  const el = document.getElementById(id);
  if (!el) return;
  if (!msg) {
    el.hidden = true;
    el.textContent = "";
  } else {
    el.hidden = false;
    el.textContent = msg;
  }
}

function formatDateInTimeZone(dateObj, timeZone) {
  try {
    const parts = new Intl.DateTimeFormat("en-GB", {
      timeZone,
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
      hour: "2-digit",
      minute: "2-digit",
      hour12: false,
    }).formatToParts(dateObj);
    const get = (type) => parts.find((p) => p.type === type)?.value || "00";
    const hour = get("hour") === "24" ? "00" : get("hour");
    return {
      fecha: `${get("year")}-${get("month")}-${get("day")}`,
      hora: `${hour}:${get("minute")}`,
    };
  } catch {
    const pad = (n) => String(n).padStart(2, "0");
    return {
      fecha: `${dateObj.getFullYear()}-${pad(dateObj.getMonth() + 1)}-${pad(dateObj.getDate())}`,
      hora: `${pad(dateObj.getHours())}:${pad(dateObj.getMinutes())}`,
    };
  }
}

function matchCityByInput(rawInput) {
  const cleaned = String(rawInput || "").trim().toLowerCase();
  if (!cleaned) return null;
  const firstPart = cleaned.split(",")[0].trim();
  return (
    state.cities.find(
      (c) =>
        `${c.name}, ${c.country}`.toLowerCase() === cleaned ||
        c.name.toLowerCase() === cleaned ||
        c.name.toLowerCase() === firstPart
    ) || null
  );
}

// =========================================================================
// Private Browser Persistence (localStorage + JSON Export/Import)
// =========================================================================
function readStorageArray(key) {
  try {
    const raw = localStorage.getItem(key);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function writeStorageArray(key, arr) {
  try {
    localStorage.setItem(key, JSON.stringify(arr));
  } catch (err) {
    console.error("Error escribiendo en localStorage:", err);
  }
}

function readActiveProfile() {
  try {
    const raw = localStorage.getItem(STORAGE_KEYS.activeProfile);
    if (!raw) return null;
    const parsed = JSON.parse(raw);
    return parsed && typeof parsed === "object" && parsed.fecha ? parsed : null;
  } catch {
    return null;
  }
}

function writeActiveProfile(profile) {
  try {
    if (!profile) {
      localStorage.removeItem(STORAGE_KEYS.activeProfile);
    } else {
      localStorage.setItem(STORAGE_KEYS.activeProfile, JSON.stringify(profile));
    }
  } catch (err) {
    console.error("Error guardando perfil activo en localStorage:", err);
  }
}

function getActiveProfileLabel() {
  const prof = state.activeProfile;
  if (!prof) return "";
  const cleanName = String(prof.nombre || "").trim();
  return cleanName || prof.fecha || "";
}

function getActiveProfileDisplayName() {
  const prof = state.activeProfile;
  if (!prof) return "";
  const cleanName = String(prof.nombre || "").trim();
  if (cleanName) return cleanName;
  return prof.fecha ? `tu carta (${prof.fecha})` : "tu carta";
}

function renderActiveProfileBar() {
  const bar = document.getElementById("active-profile-bar");
  const summary = document.getElementById("active-profile-summary");
  if (!bar || !summary) return;

  if (!state.activeProfile || !state.currentData?.carta_natal) {
    bar.hidden = true;
    summary.innerHTML = "";
    return;
  }

  const natal = state.currentData.carta_natal;
  const planets = natal.planets || [];
  const sun = planets.find((p) => p.name === "Sol");
  const moon = planets.find((p) => p.name === "Luna");
  const asc = !natal.meta?.time_unknown ? natal.angles?.ascendant : null;
  const label = getActiveProfileLabel();

  const pieces = [
    `<span class="active-profile-label">Perfil activo: ${escapeHtml(label)}</span>`,
  ];
  if (sun?.sign) {
    pieces.push(`<span class="active-profile-sep" aria-hidden="true">·</span><span class="active-profile-placement">☉ ${escapeHtml(sun.sign)}</span>`);
  }
  if (moon?.sign) {
    pieces.push(`<span class="active-profile-sep" aria-hidden="true">·</span><span class="active-profile-placement">☽ ${escapeHtml(moon.sign)}</span>`);
  }
  if (asc?.sign) {
    pieces.push(`<span class="active-profile-sep" aria-hidden="true">·</span><span class="active-profile-placement">↑ ${escapeHtml(asc.sign)}</span>`);
  }

  summary.innerHTML = pieces.join("");
  bar.hidden = false;
}

function syncJournalProfileIndicator() {
  const noteEl = document.getElementById("journal-profile-note");
  if (!noteEl) return;
  const label = getActiveProfileLabel();
  if (!label) {
    noteEl.hidden = true;
    noteEl.textContent = "";
    return;
  }
  noteEl.textContent = `Registrando para: ${label}`;
  noteEl.hidden = false;
}

function syncActiveProfileAcrossViews() {
  renderActiveProfileBar();
  renderDailyMilestoneCard();
  renderTarotPersonalBanner();
  renderAlmanacPersonalBridge();
  if (state.atlasData) {
    renderAtlasContent();
  }
  syncJournalProfileIndicator();
  if (state.activeProfile) {
    fillSynastryPerson("a", {
      ...state.activeProfile,
      nombre: state.activeProfile.nombre || state.activeProfile.fecha || "Persona A",
    });
  }
}

function clearActiveProfile() {
  state.activeProfile = null;
  state.currentData = null;
  state.lifeCyclesData = null;
  state.transitWriterData = null;
  state.transitCalendarData = null;
  state.houseComparisonData = null;
  writeActiveProfile(null);

  const chartResults = document.getElementById("chart-results");
  if (chartResults) chartResults.hidden = true;

  const schoolsContainer = document.getElementById("schools-content");
  if (schoolsContainer) {
    schoolsContainer.innerHTML = `
      <div class="card empty-state">
        <h3>Calcula primero una carta natal</h3>
        <p>Introduce una fecha en <strong>Mi Carta</strong> (o carga el ejemplo) para ver tu comparación completa en Jyotish Sidéreo (con tu Nakshatra lunar) y BaZi (Cuatro Pilares del Destino).</p>
        <button type="button" class="btn btn-primary" data-jump-view="carta">Ir a Mi Carta</button>
      </div>
    `;
  }

  syncActiveProfileAcrossViews();
  announce("Perfil activo limpiado. Has vuelto al modo general.");
}

function initActiveProfileControls() {
  document.getElementById("btn-change-active-profile")?.addEventListener("click", () => {
    switchView("carta");
    const form = document.getElementById("natal-form");
    if (form) form.scrollIntoView({ behavior: "smooth", block: "start" });
    document.getElementById("input-nombre")?.focus();
  });

  document.getElementById("btn-clear-active-profile")?.addEventListener("click", () => {
    clearActiveProfile();
  });
}

function generateLocalId(prefix = "loc") {
  return `${prefix}_${Date.now()}_${Math.random().toString(36).slice(2, 7)}`;
}

function exportPrivateBackup() {
  const payload = {
    app: "AstroLab Open",
    schema_version: 1,
    exported_at: new Date().toISOString(),
    profiles: state.profiles,
    journal: state.journal,
  };
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  const stamp = new Date().toISOString().slice(0, 10);
  a.href = url;
  a.download = `astrolab-respaldo-${stamp}.json`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
  announce("Copia de seguridad JSON descargada.");
}

async function importPrivateBackup(file) {
  try {
    const text = await file.text();
    const parsed = JSON.parse(text);
    if (!parsed || typeof parsed !== "object") {
      throw new Error("El archivo no tiene formato JSON válido.");
    }
    const incomingProfiles = Array.isArray(parsed.profiles) ? parsed.profiles : [];
    const incomingJournal = Array.isArray(parsed.journal) ? parsed.journal : [];

    if (!incomingProfiles.length && !incomingJournal.length) {
      throw new Error("El respaldo no contiene perfiles ni registros de diario.");
    }

    const existingProfileIds = new Set(state.profiles.map((p) => String(p.id)));
    for (const prof of incomingProfiles) {
      if (!prof || !prof.fecha) continue;
      const pid = prof.id ? String(prof.id) : generateLocalId("prof");
      if (!existingProfileIds.has(pid)) {
        state.profiles.unshift({
          ...prof,
          id: pid,
          nombre: String(prof.nombre || `Carta ${prof.fecha}`).slice(0, 80),
        });
        existingProfileIds.add(pid);
      }
    }

    const existingJournalIds = new Set(state.journal.map((r) => String(r.id)));
    for (const rec of incomingJournal) {
      if (!rec || !rec.enunciado_es) continue;
      const rid = rec.id ? String(rec.id) : generateLocalId("jrn");
      if (!existingJournalIds.has(rid)) {
        state.journal.unshift({ ...rec, id: rid });
        existingJournalIds.add(rid);
      }
    }

    writeStorageArray(STORAGE_KEYS.profiles, state.profiles);
    writeStorageArray(STORAGE_KEYS.journal, state.journal);
    renderProfiles();
    syncSynastryProfileSelects();
    renderJournalView();
    announce(
      `Respaldo importado: ${incomingProfiles.length} perfiles y ${incomingJournal.length} registros revisados.`
    );
  } catch (err) {
    showFormError("natal-form-error", `No se pudo importar el respaldo: ${err.message}`);
    showFormError("journal-form-error", `No se pudo importar el respaldo: ${err.message}`);
  }
}

function initBackupControls() {
  const fileInput = document.getElementById("backup-import-input");
  document.querySelectorAll("[data-backup-export]").forEach((btn) => {
    btn.addEventListener("click", exportPrivateBackup);
  });
  document.querySelectorAll("[data-backup-import]").forEach((btn) => {
    btn.addEventListener("click", () => {
      fileInput.value = "";
      fileInput.click();
    });
  });
  fileInput.addEventListener("change", () => {
    const file = fileInput.files?.[0];
    if (file) importPrivateBackup(file);
  });
}

// =========================================================================
// Theme Toggle
// =========================================================================
function initTheme() {
  const toggle = document.getElementById("theme-toggle");
  const saved = localStorage.getItem(STORAGE_KEYS.theme);
  const initial = saved || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");

  const applyTheme = (theme) => {
    document.documentElement.dataset.theme = theme;
    const isDark = theme === "dark";
    toggle.setAttribute("aria-pressed", String(isDark));
    toggle.setAttribute("aria-label", isDark ? "Cambiar a modo diurno" : "Cambiar a modo nocturno");
    toggle.querySelector(".theme-icon").textContent = isDark ? "☀" : "☾";
    toggle.querySelector(".theme-label").textContent = isDark ? "Diurno" : "Nocturno";
  };

  applyTheme(initial);

  toggle.addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    localStorage.setItem(STORAGE_KEYS.theme, next);
    applyTheme(next);
  });
}

// =========================================================================
// Source Citation Modal (<dialog>)
// =========================================================================
async function loadSourcesCatalog() {
  try {
    const { fuentes } = await api("/api/fuentes");
    state.sourcesList = fuentes;
    fuentes.forEach((f) => state.sourcesMap.set(f.id, f));
    renderSourcesLibrary();
  } catch (err) {
    console.error("Error cargando fuentes:", err);
  }
}

function openSourceDialog(sourceId) {
  const src = state.sourcesMap.get(sourceId);
  if (!src) return;
  const dialog = document.getElementById("source-dialog");
  const badge = document.getElementById("source-dialog-badge");
  badge.className = `epist-badge epist-${src.epistemology}`;
  badge.textContent = src.epistemology_label;

  document.getElementById("source-dialog-title").textContent = src.title;
  document.getElementById("source-dialog-author").textContent = src.author;
  document.getElementById("source-dialog-year").textContent = src.year;
  document.getElementById("source-dialog-tradition").textContent = src.tradition;
  document.getElementById("source-dialog-summary").textContent = src.summary;

  const link = document.getElementById("source-dialog-url");
  if (src.url) {
    link.href = src.url;
    link.hidden = false;
  } else {
    link.hidden = true;
  }

  dialog.showModal();
}

function initSourceDialogDelegation() {
  const dialog = document.getElementById("source-dialog");
  document.getElementById("source-dialog-close").addEventListener("click", () => dialog.close());
  document.addEventListener("click", (e) => {
    const trigger = e.target.closest("[data-source-id]");
    if (trigger) {
      openSourceDialog(trigger.dataset.sourceId);
    }
  });
}

// =========================================================================
// Top-Level View Navigation (Accessible Tabs + Keyboard Arrow/Home/End)
// =========================================================================
const VIEW_TITLES = {
  carta: "Mi Carta Natal | AstroLab Open",
  cielo: "Almanaque Celeste Hoy | AstroLab Open",
  atlas: "Atlas de Signos, Planetas, Casas y Aspectos | AstroLab Open",
  sinastria: "Sinastría Educativa | AstroLab Open",
  escuelas: "Otras Escuelas (Védica y BaZi) | AstroLab Open",
  tarot: "Tarot Reflexivo e Ilustrado | AstroLab Open",
  glosario: "Glosario y Simulador Orbital | AstroLab Open",
  diario: "Diario y Auditoría Personal | AstroLab Open",
  fuentes: "Biblioteca de 22 Fuentes | AstroLab Open",
};

function switchView(viewName) {
  const tabs = Array.from(document.querySelectorAll('.primary-nav [role="tab"]'));
  tabs.forEach((t) => {
    const active = t.dataset.view === viewName;
    t.setAttribute("aria-selected", String(active));
    if (active) {
      t.scrollIntoView({ block: "nearest", inline: "nearest" });
    }
  });

  document.querySelectorAll(".view-panel").forEach((panel) => {
    panel.hidden = panel.id !== `view-${viewName}`;
  });

  document.title = VIEW_TITLES[viewName] || "AstroLab Open";

  if (viewName === "cielo" && !state.almanacData) {
    loadLivingAlmanac();
  }
  if (viewName === "atlas" && !state.atlasData) {
    loadAtlasCatalog();
  }
  if (viewName === "tarot" && state.tarotTab === "gallery" && !state.tarotGallery) {
    loadTarotGallery();
  }
  if (viewName === "glosario") {
    if (!state.glossaryLoaded) {
      loadGlossary();
    }
    setRetroSimulatorVisible(true);
  } else {
    setRetroSimulatorVisible(false);
  }
  if (viewName === "diario") {
    renderJournalView();
  }
}

async function jumpToGlossaryTerm(slug) {
  if (!slug) return;
  switchView("glosario");
  state.glossaryCategory = "all";
  state.glossaryQuery = "";
  const searchEl = document.getElementById("glossary-search");
  if (searchEl) searchEl.value = "";
  if (!state.glossaryLoaded) {
    await loadGlossary();
  } else {
    renderGlossaryEntries();
  }
  requestAnimationFrame(() => {
    const target = document.getElementById(`glossary-entry-${slug}`);
    if (!target) return;
    document.querySelectorAll(".glossary-item.is-highlighted").forEach((n) => n.classList.remove("is-highlighted"));
    target.classList.add("is-highlighted");
    target.scrollIntoView({ behavior: "smooth", block: "center" });
    target.setAttribute("tabindex", "-1");
    target.focus({ preventScroll: true });
    announce(`Mostrando definición de ${target.querySelector("h4")?.textContent || slug} en el Glosario.`);
    setTimeout(() => target.classList.remove("is-highlighted"), 3600);
  });
}

function initNavigation() {
  const tabs = Array.from(document.querySelectorAll('.primary-nav [role="tab"]'));
  tabs.forEach((tab, idx) => {
    tab.addEventListener("click", () => switchView(tab.dataset.view));
    tab.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") {
        e.preventDefault();
        const next = tabs[(idx + 1) % tabs.length];
        next.focus();
        switchView(next.dataset.view);
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        const prev = tabs[(idx - 1 + tabs.length) % tabs.length];
        prev.focus();
        switchView(prev.dataset.view);
      } else if (e.key === "Home") {
        e.preventDefault();
        tabs[0].focus();
        switchView(tabs[0].dataset.view);
      } else if (e.key === "End") {
        e.preventDefault();
        tabs[tabs.length - 1].focus();
        switchView(tabs[tabs.length - 1].dataset.view);
      }
    });
  });

  document.addEventListener("click", (e) => {
    const glossaryTrigger = e.target.closest("[data-glossary-slug]");
    if (glossaryTrigger) {
      e.preventDefault();
      e.stopPropagation();
      jumpToGlossaryTerm(glossaryTrigger.dataset.glossarySlug);
      return;
    }
    const jump = e.target.closest("[data-view-link], [data-jump-view]");
    if (!jump) return;
    e.preventDefault();
    const target = jump.dataset.viewLink || jump.dataset.jumpView;
    switchView(target);
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
}

// =========================================================================
// Cities, Global Geocoding & Private Profiles (localStorage primary)
// =========================================================================
async function loadCities() {
  try {
    const { ciudades } = await api("/api/ciudades?limit=80");
    state.cities = ciudades;
  } catch (err) {
    console.error("Error cargando catálogo rápido de ciudades:", err);
  }
}

function syncCityCoordinates(cityId = "input-ciudad", latId = "input-lat", lonId = "input-lon", tzId = "input-tz") {
  const inputEl = document.getElementById(cityId);
  if (!inputEl) return;
  const matched = matchCityByInput(inputEl.value);
  if (matched) {
    document.getElementById(latId).value = matched.lat;
    document.getElementById(lonId).value = matched.lon;
    document.getElementById(tzId).value = matched.tz;
  }
}

async function geocodeCityIntoInputs({ cityId, latId, lonId, tzId, statusId, btnId }) {
  const cityEl = document.getElementById(cityId);
  const statusEl = document.getElementById(statusId);
  const btnEl = document.getElementById(btnId);
  const query = cityEl?.value.trim() || "";
  if (query.length < 2) {
    if (statusEl) {
      statusEl.textContent = "Escribe al menos 2 letras para buscar coordenadas.";
      statusEl.classList.add("is-error");
    }
    cityEl?.focus();
    return null;
  }

  const prevLabel = btnEl?.textContent || "Buscar coordenadas";
  if (btnEl) {
    btnEl.disabled = true;
    btnEl.textContent = "Buscando…";
  }
  if (statusEl) {
    statusEl.classList.remove("is-error");
    statusEl.textContent = "Consultando coordenadas y zona horaria…";
  }

  try {
    const res = await api(`/api/geocodificar?q=${encodeURIComponent(query)}`);
    const c = res.ciudad || res;
    cityEl.value = c.display_name || `${c.name}${c.country ? `, ${c.country}` : ""}`;
    document.getElementById(latId).value = c.lat;
    document.getElementById(lonId).value = c.lon;
    document.getElementById(tzId).value = c.tz || c.timezone;
    const srcLabel = c.source === "catalogo_local" ? "catálogo local" : "Open-Meteo global";
    if (statusEl) {
      statusEl.classList.remove("is-error");
      statusEl.textContent = `✓ ${cityEl.value} (${c.lat}, ${c.lon} · ${c.tz || c.timezone}) vía ${srcLabel}`;
    }
    announce(`Coordenadas encontradas para ${cityEl.value}.`);
    return c;
  } catch (err) {
    if (statusEl) {
      statusEl.classList.add("is-error");
      statusEl.textContent = err.message;
    }
    return null;
  } finally {
    if (btnEl) {
      btnEl.disabled = false;
      btnEl.textContent = prevLabel;
    }
  }
}

function loadProfiles() {
  state.profiles = readStorageArray(STORAGE_KEYS.profiles);
  renderProfiles();
  syncSynastryProfileSelects();
}

function renderProfiles() {
  const container = document.getElementById("profiles-list");
  if (!state.profiles.length) {
    container.innerHTML = `<p class="muted-note">Todavía no guardaste perfiles en este navegador. Calcula tu carta y pulsa <strong>Guardar en mis perfiles</strong> para acceder en un clic.</p>`;
    return;
  }

  container.innerHTML = state.profiles
    .map(
      (p) => `
      <div class="profile-pill">
        <button type="button" class="profile-pill-load" data-profile-id="${escapeHtml(p.id)}">
          <strong>${escapeHtml(p.nombre)}</strong>
          <small>${escapeHtml(p.fecha)}${p.hora_desconocida ? " · hora s/d" : ` · ${escapeHtml(p.hora || "")}`}</small>
        </button>
        <button type="button" class="profile-pill-del" data-delete-profile="${escapeHtml(p.id)}" aria-label="Eliminar perfil ${escapeHtml(p.nombre)}">✕</button>
      </div>
    `
    )
    .join("");

  container.querySelectorAll(".profile-pill-load").forEach((btn) => {
    btn.addEventListener("click", () => {
      const prof = state.profiles.find((p) => String(p.id) === btn.dataset.profileId);
      if (!prof) return;
      fillBirthForm(prof);
      calculateFromForm();
    });
  });

  container.querySelectorAll(".profile-pill-del").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.dataset.deleteProfile;
      state.profiles = state.profiles.filter((p) => String(p.id) !== String(id));
      writeStorageArray(STORAGE_KEYS.profiles, state.profiles);
      announce("Perfil eliminado de este navegador.");
      renderProfiles();
      syncSynastryProfileSelects();
    });
  });
}

function fillBirthForm(prof) {
  document.getElementById("input-nombre").value = prof.nombre || "";
  document.getElementById("input-fecha").value = prof.fecha || "";
  const unknown = Boolean(prof.hora_desconocida);
  const chk = document.getElementById("input-hora-desconocida");
  chk.checked = unknown;
  const timeInput = document.getElementById("input-hora");
  timeInput.disabled = unknown;
  timeInput.value = unknown ? "" : prof.hora || "12:00";
  document.getElementById("input-ciudad").value = prof.ciudad || "Madrid, España";
  document.getElementById("input-lat").value = prof.lat ?? "";
  document.getElementById("input-lon").value = prof.lon ?? "";
  document.getElementById("input-tz").value = prof.timezone || "";
  const radio = document.querySelector(`input[name="sistema_casas"][value="${prof.sistema_casas || "whole_sign"}"]`);
  if (radio) radio.checked = true;
}

// =========================================================================
// Natal Chart Form, Rendering, Print & Copy Markdown Summary
// =========================================================================
function readBirthFormPayload() {
  const fecha = document.getElementById("input-fecha").value.trim();
  const horaDesconocida = document.getElementById("input-hora-desconocida").checked;
  const hora = horaDesconocida ? null : document.getElementById("input-hora").value.trim() || "12:00";
  const ciudad = document.getElementById("input-ciudad").value.trim();
  const latRaw = document.getElementById("input-lat").value.trim();
  const lonRaw = document.getElementById("input-lon").value.trim();
  const tzRaw = document.getElementById("input-tz").value.trim();
  const sistemaCasas = document.querySelector('input[name="sistema_casas"]:checked')?.value || "whole_sign";

  return {
    nombre: document.getElementById("input-nombre").value.trim(),
    fecha,
    hora,
    hora_desconocida: horaDesconocida,
    ciudad,
    lat: latRaw !== "" ? Number(latRaw) : null,
    lon: lonRaw !== "" ? Number(lonRaw) : null,
    timezone: tzRaw || null,
    sistema_casas: sistemaCasas,
    incluir_escuelas: true,
    incluir_transitos: true,
  };
}

async function calculateFromForm(options = {}) {
  showFormError("natal-form-error", "");
  syncCityCoordinates();
  const payload = readBirthFormPayload();
  if (!payload.fecha) {
    showFormError("natal-form-error", "Por favor, indica una fecha de nacimiento.");
    document.getElementById("input-fecha").focus();
    return;
  }
  if (!payload.ciudad && (payload.lat === null || payload.lon === null || !payload.timezone)) {
    showFormError(
      "natal-form-error",
      "Escribe una ciudad (y pulsa «Buscar coordenadas») o indica latitud, longitud y zona horaria directamente."
    );
    document.getElementById("input-ciudad").focus();
    return;
  }

  const btn = document.getElementById("btn-calculate");
  btn.disabled = true;
  btn.textContent = "Calculando efemérides…";

  try {
    const data = await api("/api/carta", {
      method: "POST",
      body: JSON.stringify(payload),
    });
    state.currentData = data;
    state.transitWriterData = null;
    state.transitCalendarData = null;
    state.houseComparisonData = null;
    // Reflect resolved coordinates back into the visible Coordenadas y zona horaria fields
    const meta = data.carta_natal.meta;
    if (meta) {
      document.getElementById("input-lat").value = meta.lat;
      document.getElementById("input-lon").value = meta.lon;
      document.getElementById("input-tz").value = meta.timezone;
    }

    const activeProfile = {
      nombre: payload.nombre || "",
      fecha: meta?.date || payload.fecha,
      hora: meta?.time_unknown ? null : meta?.time || payload.hora || "12:00",
      hora_desconocida: Boolean(meta?.time_unknown),
      ciudad: meta?.city || payload.ciudad,
      lat: meta?.lat ?? payload.lat,
      lon: meta?.lon ?? payload.lon,
      timezone: meta?.timezone || payload.timezone,
      sistema_casas: meta?.house_system || payload.sistema_casas || "whole_sign",
    };
    state.activeProfile = activeProfile;
    writeActiveProfile(activeProfile);

    renderFullChartExperience(data);
    renderSchoolsComparison(data);
    syncActiveProfileAcrossViews();
    if (!options.silent) {
      announce(`Carta natal calculada: ${data.carta_natal.big_three.sun.title}, ${data.carta_natal.big_three.moon.title}.`);
    }

    // Preload Life Cycles (Saturno, Júpiter, Nodos) automatically in parallel
    preloadLifeCycles({
      ...payload,
      ciudad: meta.city,
      lat: meta.lat,
      lon: meta.lon,
      timezone: meta.timezone,
    });
  } catch (err) {
    showFormError("natal-form-error", err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "Calcular carta natal";
  }
}

async function preloadLifeCycles(payload) {
  const wrap = document.getElementById("subpanel-ciclos");
  if (wrap) {
    wrap.innerHTML = `<p class="muted-note">Calculando fechas exactas de tus retornos de Saturno, Júpiter y Nodos Lunares…</p>`;
  }
  try {
    const cycles = await api("/api/ciclos-vitales", {
      method: "POST",
      body: JSON.stringify(payload),
    });
    state.lifeCyclesData = cycles;
    renderSubpanelLifeCycles(cycles);
  } catch (err) {
    if (wrap) {
      wrap.innerHTML = `<div class="alert-banner" role="alert">No se pudieron calcular los ciclos vitales: ${escapeHtml(err.message)}</div>`;
    }
  }
}

async function saveCurrentProfile() {
  showFormError("natal-form-error", "");
  syncCityCoordinates();
  let payload = readBirthFormPayload();
  if (!payload.fecha) {
    showFormError("natal-form-error", "Introduce al menos tu fecha de nacimiento antes de guardar.");
    return;
  }

  let matched = matchCityByInput(payload.ciudad);
  let lat = payload.lat ?? matched?.lat ?? null;
  let lon = payload.lon ?? matched?.lon ?? null;
  let tz = payload.timezone || matched?.tz || null;

  if ((lat === null || lon === null || !tz) && payload.ciudad.length >= 2) {
    const geo = await geocodeCityIntoInputs({
      cityId: "input-ciudad",
      latId: "input-lat",
      lonId: "input-lon",
      tzId: "input-tz",
      statusId: "ciudad-geocode-status",
      btnId: "btn-geocode-ciudad",
    });
    if (geo) {
      payload = readBirthFormPayload();
      lat = payload.lat;
      lon = payload.lon;
      tz = payload.timezone;
    }
  }

  if (lat === null || lon === null || !tz) {
    showFormError(
      "natal-form-error",
      "Antes de guardar el perfil, pulsa «Buscar coordenadas» o completa latitud, longitud y zona horaria."
    );
    return;
  }

  const nombre = payload.nombre || `Carta ${payload.fecha}`;
  const profile = {
    id: generateLocalId("prof"),
    nombre,
    fecha: payload.fecha,
    hora: payload.hora,
    hora_desconocida: payload.hora_desconocida,
    ciudad: matched ? `${matched.name}, ${matched.country}` : payload.ciudad,
    lat,
    lon,
    timezone: tz,
    sistema_casas: payload.sistema_casas,
    creado_en: new Date().toISOString(),
  };

  state.profiles.unshift(profile);
  writeStorageArray(STORAGE_KEYS.profiles, state.profiles);
  announce(`Perfil "${nombre}" guardado en privado en este navegador.`);
  renderProfiles();
  syncSynastryProfileSelects();
}

function collectChartSourceIds(data) {
  const ids = new Set(["SWISS"]);
  const pushList = (arr) => {
    if (!Array.isArray(arr)) return;
    arr.forEach((s) => {
      if (s && s.id) ids.add(s.id);
    });
  };
  const natal = data.carta_natal;
  pushList(natal.big_three?.sun?.sources);
  pushList(natal.big_three?.moon?.sources);
  pushList(natal.big_three?.ascendant?.sources);
  pushList(natal.angles?.midheaven?.sources);
  pushList(natal.moon_phase?.sources);
  pushList(natal.sect?.sources);
  pushList(natal.balance?.sources);
  (natal.planets || []).forEach((p) => {
    pushList(p.sources);
    pushList(p.dignity?.sources);
  });
  (natal.houses || []).forEach((h) => pushList(h.sources));
  (natal.aspects || []).forEach((a) => pushList(a.sources));
  if (data.escuelas?.vedica) pushList(data.escuelas.vedica.sources);
  if (data.escuelas?.china_bazi) pushList(data.escuelas.china_bazi.sources);
  if (data.transitos_hoy) pushList(data.transitos_hoy.sources);
  return Array.from(ids);
}

function buildChartMarkdownSummary(data) {
  const natal = data.carta_natal;
  const meta = natal.meta;
  const b3 = natal.big_three;
  const lines = [];
  lines.push(`# Carta Natal — AstroLab Open`);
  lines.push("");
  lines.push(`## Datos técnicos (Cálculo astronómico verificable)`);
  lines.push(`- **Fecha y hora local:** ${meta.date} ${meta.time_unknown ? "(hora desconocida)" : meta.time} (${meta.utc_offset})`);
  lines.push(`- **Instante UTC:** ${meta.utc_datetime} · **Día Juliano:** ${meta.julian_day}`);
  lines.push(`- **Lugar:** ${meta.city} (${meta.lat}, ${meta.lon}) · **Zona IANA:** ${meta.timezone}`);
  lines.push(`- **Zodíaco y Casas:** ${meta.zodiac} · ${meta.house_system_label}`);
  lines.push(`- **Fase lunar natal:** ${natal.moon_phase.name} (${natal.moon_phase.illumination_pct}% iluminada)`);
  if (natal.sect) lines.push(`- **Secta helenística:** Carta ${natal.sect.type}`);
  if (meta.house_note) lines.push(`- **Nota metodológica de casas:** ${meta.house_note}`);
  lines.push("");
  lines.push(`## Los Tres Grandes`);
  lines.push(`- **${b3.sun.title}** (${b3.sun.position}${b3.sun.house ? `, Casa ${b3.sun.house}` : ""}): ${b3.sun.reading}`);
  lines.push(`- **${b3.moon.title}** (${b3.moon.position}${b3.moon.house ? `, Casa ${b3.moon.house}` : ""}): ${b3.moon.reading}`);
  lines.push(`- **${b3.ascendant.title}** (${b3.ascendant.position}): ${b3.ascendant.reading}`);
  if (natal.angles?.midheaven) {
    lines.push(`- **Medio Cielo (MC) en ${natal.angles.midheaven.sign}** (${natal.angles.midheaven.formatted}): ${natal.angles.midheaven.plain_meaning}`);
  }
  lines.push("");
  lines.push(`## Posiciones Planetarias`);
  lines.push(`| Cuerpo | Posición | Elemento | Casa | Dignidad clásica | Estado |`);
  lines.push(`|---|---|---|---|---|---|`);
  for (const p of natal.planets || []) {
    lines.push(
      `| ${p.name} | ${p.formatted} | ${p.element} (${p.modality}) | ${p.house ? `Casa ${p.house}` : "—"} | ${p.dignity.status} | ${p.retrograde ? "Retrógrado (℞)" : "Directo"} |`
    );
  }
  lines.push("");
  lines.push(`## Aspectos Clave`);
  const topAspects = (natal.aspects || []).slice(0, 10);
  if (!topAspects.length) {
    lines.push(`- Sin aspectos mayores dentro de los orbes estándar.`);
  } else {
    for (const a of topAspects) {
      lines.push(`- **${a.planet_a} ${a.aspect} ${a.planet_b}** (orbe ${a.orb}° · ${a.nature}): ${a.summary}`);
    }
  }
  if (data.escuelas?.vedica || data.escuelas?.china_bazi) {
    lines.push("");
    lines.push(`## Perspectiva Multi-Escuela`);
    if (data.escuelas.vedica) {
      const v = data.escuelas.vedica;
      lines.push(
        `- **Jyotish Védico (Ayanamsa ${v.ayanamsa_name} ${v.ayanamsa_deg}°):** Luna Sidérea en ${v.moon_rashi.formatted} (${v.moon_rashi.rashi_sanskrit}), Sol Sidéreo en ${v.sun_rashi.formatted}, Nakshatra lunar **${v.nakshatra.name}** (Pada ${v.nakshatra.pada}).`
      );
    }
    if (data.escuelas.china_bazi) {
      const b = data.escuelas.china_bazi;
      const pillarsText = (b.pillars || []).map((p) => `${p.label}: ${p.chinese} (${p.title})`).join(" · ");
      lines.push(`- **BaZi Chino (Cuatro Pilares):** Maestro del Día **${b.day_master.pinyin}** (${b.day_master.element} ${b.day_master.polarity}). ${pillarsText}`);
    }
  }

  lines.push("");
  lines.push(`## Bibliografía y Fuentes Citadas`);
  const sourceIds = collectChartSourceIds(data);
  for (const sid of sourceIds) {
    const src = state.sourcesMap.get(sid);
    if (src) {
      lines.push(`- **[${src.id}]** ${src.author} (${src.year}). *${src.title}*. ${src.tradition} — ${src.epistemology_label}. ${src.url || ""}`);
    } else {
      lines.push(`- **[${sid}]**`);
    }
  }
  lines.push("");
  lines.push(`> Nota epistemológica: Los cálculos astronómicos son verificables; las interpretaciones simbolizan tradiciones culturales e históricas y no sustituyen criterio médico, financiero ni legal.`);

  return lines.join("\n");
}

async function copyChartSummaryMarkdown() {
  if (!state.currentData) return;
  const md = buildChartMarkdownSummary(state.currentData);
  const btn = document.getElementById("btn-copy-summary");
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(md);
    } else {
      const ta = document.createElement("textarea");
      ta.value = md;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    const prev = btn.textContent;
    btn.textContent = "✓ Resumen copiado";
    announce("Resumen en Markdown con bibliografía completa copiado al portapapeles.");
    setTimeout(() => {
      btn.textContent = prev;
    }, 2400);
  } catch (err) {
    announce("No se pudo copiar al portapapeles automáticamente.");
    showFormError("natal-form-error", `No se pudo copiar automáticamente: ${err.message}`);
  }
}

function renderBigThreeSection(natal) {
  const b3 = natal.big_three;
  const pillars = [
    { key: "Sol", glyph: "☉", data: b3.sun },
    { key: "Luna", glyph: "☽", data: b3.moon },
    { key: "Ascendente", glyph: "↑", data: b3.ascendant },
  ];
  document.getElementById("big-three-grid").innerHTML = pillars
    .map(
      ({ key, glyph, data: p }) => `
      <article class="pillar-card">
        <span class="pillar-kicker">${glyph} ${escapeHtml(key)} · ${escapeHtml(p.subtitle)}</span>
        <h3>${escapeHtml(p.title)}</h3>
        <div class="pillar-pos">${escapeHtml(p.position)}${p.house ? ` · Casa ${p.house}` : ""}</div>
        <p>${escapeHtml(p.reading)}</p>
        ${
          state.extendedMode && p.extended_meaning
            ? `<div class="extended-box"><h4>Lectura ampliada (tradición y psicología)</h4><p>${escapeHtml(p.extended_meaning)}</p></div>`
            : ""
        }
        <p class="pillar-reflection"><strong>Pregunta reflexiva:</strong> ${escapeHtml(p.reflection)}</p>
        ${renderSourceChips(p.sources)}
      </article>
    `
    )
    .join("");
}

function rerenderWheel() {
  if (!state.currentData) return;
  const natal = state.currentData.carta_natal;
  const meta = natal.meta;
  const wheelWrap = document.getElementById("chart-wheel-container");
  const transitPlanets = state.biWheelEnabled
    ? state.currentData.transitos_hoy?.sky_planets || state.almanacData?.sky_today?.planets || []
    : [];

  const legendDot = document.getElementById("legend-biwheel-dot");
  if (legendDot) legendDot.hidden = !state.biWheelEnabled;

  renderNatalWheel(
    wheelWrap,
    natal,
    {
      onSelectPlanet: (planet) => renderPlanetInspector(planet),
      onSelectAspect: (aspect) => renderAspectInspector(aspect),
      onSelectTransitPlanet: (tp) => renderTransitPlanetInspector(tp),
    },
    { transitPlanets }
  );

  const biNote = state.biWheelEnabled ? " · Anillo exterior (T): posiciones actuales del cielo hoy." : "";
  document.getElementById("wheel-caption").textContent = meta.time_unknown
    ? `Carta sin hora exacta (0° Aries a la izquierda): planetas y aspectos son precisos; Ascendente y casas se omiten por rigor.${biNote}`
    : `Carta natal (${meta.house_system_label}) con Ascendente en ${natal.angles.ascendant.formatted} a la izquierda (horizonte este) y Medio Cielo en ${natal.angles.midheaven.formatted}.${biNote}`;
}

function renderFullChartExperience(data) {
  const natal = data.carta_natal;
  const resultsEl = document.getElementById("chart-results");
  resultsEl.hidden = false;

  const meta = natal.meta;
  const titleEl = document.getElementById("chart-result-title");
  if (titleEl) {
    titleEl.textContent = `Ficha de carta natal · ${meta.date} · ${meta.city}`;
  }

  // 1. Meta strip + polar house_note (if any)
  const metaItems = [
    `<span><strong>Nacimiento:</strong> ${escapeHtml(meta.date)} ${meta.time_unknown ? "(hora desconocida)" : escapeHtml(meta.time)} (${escapeHtml(meta.utc_offset)})</span>`,
    `<span><strong>UTC:</strong> <span class="mono">${escapeHtml(meta.utc_datetime)}</span></span>`,
    `<span><strong>Lugar:</strong> ${escapeHtml(meta.city)} (<span class="mono">${meta.lat}, ${meta.lon}</span>)</span>`,
    `<span><strong>Casas:</strong> ${escapeHtml(meta.house_system_label)}</span>`,
    `<span><strong>Fase lunar natal:</strong> ${natal.moon_phase.emoji} ${escapeHtml(natal.moon_phase.name)} (${natal.moon_phase.illumination_pct}%)</span>`,
    natal.sect ? `<span><strong>Secta:</strong> Carta ${escapeHtml(natal.sect.type)}</span>` : "",
  ].filter(Boolean);
  document.getElementById("chart-meta-items").innerHTML =
    metaItems.join("") +
    `<button type="button" class="cite-chip" data-source-id="SWISS">Swiss Ephemeris · JD ${meta.julian_day}</button>`;

  const houseNoteEl = document.getElementById("chart-house-note");
  if (meta.house_note) {
    houseNoteEl.hidden = false;
    houseNoteEl.textContent = meta.house_note;
  } else {
    houseNoteEl.hidden = true;
    houseNoteEl.textContent = "";
  }

  // 2. Big Three + Midheaven (MC)
  renderBigThreeSection(natal);

  const mcContainer = document.getElementById("midheaven-container");
  if (natal.angles && natal.angles.midheaven) {
    const mc = natal.angles.midheaven;
    mcContainer.hidden = false;
    mcContainer.innerHTML = `
      <article class="midheaven-card">
        <div class="journal-item-head" style="margin-bottom:0.3rem">
          <span class="pillar-kicker">MC · ${escapeHtml(mc.label)} · Vocación y lugar público</span>
          <span class="mono">${mc.glyph} ${escapeHtml(mc.formatted)}</span>
        </div>
        <p>${escapeHtml(mc.plain_meaning)}</p>
        ${renderSourceChips(mc.sources)}
      </article>
    `;
  } else {
    mcContainer.hidden = true;
    mcContainer.innerHTML = "";
  }

  // 3. Interactive SVG Natal Wheel (with optional Bi-Wheel) + Default Inspector (Sun)
  rerenderWheel();
  renderPlanetInspector(natal.planets[0]);

  // 4. Elements, Modalities & Sect
  const bal = natal.balance;
  const elementsHtml = Object.entries(bal.elements)
    .map(
      ([elName, info]) => `
      <div class="bar-row">
        <div class="bar-label"><strong>${escapeHtml(elName)}</strong><span class="mono">${info.count}/10 (${info.pct}%)</span></div>
        <div class="bar-track"><div class="bar-fill el-${escapeHtml(elName)}" style="width:${info.pct}%"></div></div>
      </div>
    `
    )
    .join("");

  const modalitiesHtml = Object.entries(bal.modalities)
    .map(
      ([modName, info]) => `
      <div class="bar-row">
        <div class="bar-label"><strong>${escapeHtml(modName)}</strong><span class="mono">${info.count}/10 (${info.pct}%)</span></div>
        <div class="bar-track"><div class="bar-fill" style="width:${info.pct}%"></div></div>
      </div>
    `
    )
    .join("");

  document.getElementById("balance-grid").innerHTML = `
    <article class="card">
      <h3>Cuatro Elementos</h3>
      ${elementsHtml}
      <p class="muted-note"><strong>Predomina ${escapeHtml(bal.dominant_element)}:</strong> ${escapeHtml(bal.dominant_element_note)}</p>
      <p class="muted-note" style="margin-top:0.4rem"><strong>Menor peso en ${escapeHtml(bal.least_element)}:</strong> ${escapeHtml(bal.least_element_note)}</p>
      ${renderSourceChips(bal.sources)}
    </article>
    <article class="card">
      <h3>Tres Modalidades (Ritmo)</h3>
      ${modalitiesHtml}
      <p class="muted-note"><strong>Ritmo dominante (${escapeHtml(bal.dominant_modality)}):</strong> ${escapeHtml(bal.dominant_modality_note)}</p>
      ${renderSourceChips(bal.sources)}
    </article>
    <article class="card">
      <h3>Clima Lunar y Secta</h3>
      <p><span class="moon-emoji-big" aria-hidden="true">${natal.moon_phase.emoji}</span></p>
      <p><strong>${escapeHtml(natal.moon_phase.name)}</strong> (${natal.moon_phase.illumination_pct}% iluminada)</p>
      <p class="muted-note">${escapeHtml(natal.moon_phase.description)}</p>
      ${
        natal.sect
          ? `<div class="inspector-block"><h4>Secta helenística · Carta ${escapeHtml(natal.sect.type)}</h4><p class="muted-note">${escapeHtml(natal.sect.explanation)}</p>${renderSourceChips(natal.sect.sources)}</div>`
          : `<div class="inspector-block"><h4>Secta helenística</h4><p class="muted-note">Requiere hora de nacimiento para saber si el Sol estaba sobre o bajo el horizonte.</p></div>`
      }
    </article>
  `;

  // 5. Subpanels
  renderSubpanelPlanets(natal);
  renderSubpanelHouses(natal);
  renderSubpanelAspects(natal);
  renderSubpanelTransits(data.transitos_hoy);

  resultsEl.scrollIntoView({ behavior: "smooth", block: "start" });
}

function renderPlanetInspector(planet) {
  state.activeInspector = { type: "planet", data: planet };
  const el = document.getElementById("inspector-content");
  el.innerHTML = `
    <div class="inspector-head">
      <div>
        <span class="pillar-kicker">${escapeHtml(planet.category)}</span>
        <h3 id="inspector-title">${escapeHtml(planet.name)} en ${escapeHtml(planet.sign)}</h3>
        <div class="pillar-pos">
          ${escapeHtml(planet.formatted)}${planet.house ? ` · Casa ${planet.house}` : ""}
          ${planet.retrograde ? ` ${renderRetroPillButton("℞ Retrógrado")}` : ""}
        </div>
      </div>
      <div class="inspector-glyph" aria-hidden="true">${planet.glyph}</div>
    </div>

    <p><strong>¿Qué pregunta responde?</strong> ${escapeHtml(planet.question)}</p>
    <p>${escapeHtml(planet.in_sign_reading)}</p>

    ${
      state.extendedMode && planet.extended_meaning
        ? `<div class="extended-box"><h4>Explicación ampliada de ${escapeHtml(planet.name)}</h4><p>${escapeHtml(planet.extended_meaning)}</p></div>`
        : ""
    }

    ${
      planet.retrograde || (state.extendedMode && planet.retrograde_natal_vs_transit)
        ? `<div class="example-callout">
            <h4>${planet.retrograde ? `¿Qué significa nacer con ${escapeHtml(planet.name)} retrógrado (℞)?` : `Retrógrado natal vs. en tránsito`}</h4>
            <p>${escapeHtml(planet.retrograde_natal_vs_transit || planet.retrograde_note)}</p>
            <div style="margin-top:0.45rem">${renderRetroPillButton("Ver simulador orbital y videos en el Glosario →")}</div>
          </div>`
        : ""
    }

    ${
      planet.house_area
        ? `<div class="inspector-block"><h4>Escenario de vida (Casa ${planet.house})</h4><p>${escapeHtml(planet.house_area)}</p></div>`
        : ""
    }

    <div class="inspector-block">
      <h4>Dignidad clásica (Ptolomeo / Lilly)</h4>
      <p>${renderDignityPillButton(planet.dignity.status)} ${escapeHtml(planet.dignity.explanation)}</p>
      ${renderSourceChips(planet.dignity.sources)}
    </div>

    <div class="inspector-block">
      <h4>Base astronómica verificable</h4>
      <p class="muted-note">${escapeHtml(planet.astronomy)} (Longitud eclíptica: <span class="mono">${planet.longitude}°</span>, velocidad: <span class="mono">${planet.speed}°/día</span>).</p>
    </div>

    <div class="inspector-block">
      <h4>Pregunta para tu reflexión personal</h4>
      <p><em>${escapeHtml(planet.reflection)}</em></p>
    </div>

    ${renderSourceChips(planet.sources)}
  `;
}

function renderTransitPlanetInspector(tp) {
  state.activeInspector = { type: "transit", data: tp };
  const el = document.getElementById("inspector-content");
  const activeTransits = (state.currentData?.transitos_hoy?.transits || []).filter(
    (t) => t.planet_a === tp.name
  );
  el.innerHTML = `
    <div class="inspector-head">
      <div>
        <span class="pillar-kicker">Bi-Wheel · Tránsito del cielo hoy</span>
        <h3 id="inspector-title">${escapeHtml(tp.name)} hoy en ${escapeHtml(tp.sign)}</h3>
        <div class="pillar-pos">
          ${escapeHtml(tp.formatted)}
          ${tp.retrograde ? ` ${renderRetroPillButton("℞ Retrógrado hoy")}` : " · Directo"}
        </div>
      </div>
      <div class="inspector-glyph" aria-hidden="true">${tp.glyph}</div>
    </div>

    <p>${escapeHtml(tp.plain_meaning)}</p>
    <p class="muted-note">Velocidad actual: <span class="mono">${tp.speed}°/día</span> · Longitud eclíptica: <span class="mono">${tp.longitude}°</span>.</p>

    <div class="inspector-block">
      <h4>Aspectos exactos con tu carta natal hoy (orbe ≤ 3°)</h4>
      ${
        activeTransits.length
          ? activeTransits
              .map(
                (t) =>
                  `<p style="margin-bottom:0.45rem"><strong>${t.glyph_a} ${escapeHtml(t.planet_a)} ${t.glyph} ${t.glyph_b} ${escapeHtml(t.planet_b)}</strong> <span class="mono">(orbe ${t.orb}°)</span>: ${escapeHtml(t.summary)}</p>`
              )
              .join("")
          : `<p class="muted-note">${escapeHtml(tp.name)} no forma hoy un aspecto mayor exacto (≤ 3°) con tus planetas natales; simplemente colorea el clima general de su casa en tu rueda.</p>`
      }
    </div>

    ${
      state.extendedMode && tp.retrograde_natal_vs_transit
        ? `<div class="extended-box"><h4>Sobre la retrogradación de ${escapeHtml(tp.name)}</h4><p>${escapeHtml(tp.retrograde_natal_vs_transit)}</p></div>`
        : ""
    }

    ${renderSourceChips(tp.sources)}
  `;
}

function renderAspectInspector(asp) {
  state.activeInspector = { type: "aspect", data: asp };
  const el = document.getElementById("inspector-content");
  el.innerHTML = `
    <div class="inspector-head">
      <div>
        <span class="pillar-kicker">Aspecto ptolemaico · ${escapeHtml(asp.nature)}</span>
        <h3 id="inspector-title">${escapeHtml(asp.planet_a)} ${asp.glyph} ${escapeHtml(asp.aspect)} ${escapeHtml(asp.planet_b)}</h3>
        <div class="pillar-pos">Ángulo exacto: ${asp.exact_angle}° · Orbe: ${asp.orb}° (precisión ${asp.exactness_pct}%)</div>
      </div>
      <div class="inspector-glyph" aria-hidden="true">${asp.glyph}</div>
    </div>

    <p><strong>En síntesis:</strong> ${escapeHtml(asp.summary)}</p>
    <p>${escapeHtml(asp.plain_meaning)}</p>

    ${
      state.extendedMode && asp.extended_meaning
        ? `<div class="extended-box"><h4>Historia y enfoque psicológico</h4><p>${escapeHtml(asp.extended_meaning)}</p></div>`
        : ""
    }
    ${
      state.extendedMode && asp.example
        ? `<div class="example-callout"><h4>Ejemplo cotidiano</h4><p>${escapeHtml(asp.example)}</p></div>`
        : ""
    }

    <div class="inspector-block">
      <h4>Cómo trabajar con este aspecto</h4>
      <p>${escapeHtml(asp.advice)}</p>
    </div>

    ${renderSourceChips(asp.sources)}
  `;
}

function renderSubpanelPlanets(natal) {
  const wrap = document.getElementById("subpanel-planetas");
  wrap.innerHTML = `
    <div class="table-scroll">
      <table>
        <caption>Posiciones planetarias exactas (zodíaco tropical). Pulsa una fila para ver la lectura completa, o pulsa una insignia de Dignidad o ℞ Retrógrado para abrir su explicación en el Glosario.</caption>
        <thead>
          <tr>
            <th scope="col">Cuerpo</th>
            <th scope="col">Posición</th>
            <th scope="col">Elemento</th>
            <th scope="col">Casa</th>
            <th scope="col">Dignidad clásica</th>
            <th scope="col">Estado</th>
          </tr>
        </thead>
        <tbody>
          ${natal.planets
            .map(
              (p, i) => `
            <tr class="clickable-row" data-planet-idx="${i}" tabindex="0">
              <td><strong>${p.glyph} ${escapeHtml(p.name)}</strong></td>
              <td class="mono">${escapeHtml(p.formatted)}</td>
              <td>${escapeHtml(p.element)} · ${escapeHtml(p.modality)}</td>
              <td>${p.house ? `Casa ${p.house}` : "—"}</td>
              <td>${renderDignityPillButton(p.dignity.status)}</td>
              <td>${p.retrograde ? renderRetroPillButton("℞ Retrógrado") : "Directo"}</td>
            </tr>
          `
            )
            .join("")}
        </tbody>
      </table>
    </div>
  `;

  wrap.querySelectorAll("tr.clickable-row").forEach((row) => {
    const activate = () => {
      const planet = natal.planets[Number(row.dataset.planetIdx)];
      if (planet) {
        renderPlanetInspector(planet);
        document.getElementById("inspector-content").scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    };
    row.addEventListener("click", (e) => {
      if (e.target.closest("[data-glossary-slug]")) return;
      activate();
    });
    row.addEventListener("keydown", (e) => {
      if (e.target.closest("[data-glossary-slug]")) return;
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        activate();
      }
    });
  });
}

function buildCurrentBirthApiPayload() {
  const prof = state.activeProfile;
  const meta = state.currentData?.carta_natal?.meta;
  if (prof && prof.fecha) {
    return {
      nombre: prof.nombre || "",
      fecha: prof.fecha,
      hora: prof.hora_desconocida ? null : prof.hora || "12:00",
      hora_desconocida: Boolean(prof.hora_desconocida),
      ciudad: prof.ciudad || meta?.city || "Madrid, España",
      lat: prof.lat ?? meta?.lat ?? null,
      lon: prof.lon ?? meta?.lon ?? null,
      timezone: prof.timezone || meta?.timezone || null,
      sistema_casas: prof.sistema_casas || meta?.house_system || "whole_sign",
    };
  }
  return readBirthFormPayload();
}

function renderHouseComparisonResult(cmp, container) {
  if (!container || !cmp) return;
  container.innerHTML = `
    <div class="house-compare-panel card">
      <div class="journal-item-head" style="margin-bottom:0.45rem">
        <div>
          <span class="pillar-kicker">Comparador en vivo · Signos Enteros vs. Placidus</span>
          <h4>${cmp.changed_count} de ${cmp.total_planets} planetas cambian de casa (${cmp.unchanged_count} se mantienen igual)</h4>
        </div>
        <button type="button" id="btn-close-house-compare" class="btn btn-ghost btn-sm" aria-label="Ocultar comparador de sistemas de casas">Ocultar</button>
      </div>
      <p class="muted-note" style="margin-bottom:0.75rem">${escapeHtml(cmp.pedagogical_note)}</p>
      <div class="table-scroll">
        <table>
          <caption>Comparación planeta por planeta entre Signos Enteros (helenístico) y Placidus (cuadrantes).</caption>
          <thead>
            <tr>
              <th scope="col">Planeta</th>
              <th scope="col">Posición</th>
              <th scope="col">Signos Enteros</th>
              <th scope="col">Placidus</th>
              <th scope="col">Estado</th>
            </tr>
          </thead>
          <tbody>
            ${(cmp.planets_comparison || [])
              .map(
                (row) => `
              <tr class="${row.changed ? "house-row-changed" : ""}">
                <td><strong>${row.glyph} ${escapeHtml(row.planet)}</strong></td>
                <td class="mono">${escapeHtml(row.formatted)}</td>
                <td><strong>Casa ${row.whole_sign_house}</strong> <span class="muted-note">(${escapeHtml(row.whole_sign_area || "")})</span></td>
                <td><strong>Casa ${row.placidus_house}</strong> <span class="muted-note">(${escapeHtml(row.placidus_area || "")})</span></td>
                <td>
                  ${
                    row.changed
                      ? `<span class="house-diff-badge is-changed">⇄ Cambia</span>`
                      : `<span class="house-diff-badge is-same">✓ Igual</span>`
                  }
                </td>
              </tr>
            `
              )
              .join("")}
          </tbody>
        </table>
      </div>
      ${renderSourceChips(cmp.sources)}
    </div>
  `;
  container.hidden = false;
  document.getElementById("btn-close-house-compare")?.addEventListener("click", () => {
    container.hidden = true;
  });
}

function renderSubpanelHouses(natal) {
  const wrap = document.getElementById("subpanel-casas");
  if (!natal.houses || !natal.houses.length) {
    wrap.innerHTML = `<p class="muted-note">Las 12 casas astrológicas dependen de la rotación de la Tierra y requieren tu hora de nacimiento. Si la añades arriba, aparecerán aquí.</p>`;
    return;
  }
  const hasKnownTime = !natal.meta?.time_unknown;
  wrap.innerHTML = `
    ${
      hasKnownTime
        ? `
      <div class="subpanel-action-row no-print">
        <p class="muted-note" style="margin:0">Sistema actual: <strong>${escapeHtml(natal.meta?.house_system_label || "")}</strong>. ¿Tienes curiosidad por ver si tus planetas cambian en el otro sistema?</p>
        <button type="button" id="btn-compare-houses" class="btn btn-secondary btn-sm">Comparar Signos Enteros vs. Placidus</button>
      </div>
      <div id="house-compare-container" hidden></div>
    `
        : ""
    }
    <div class="houses-grid">
      ${natal.houses
        .map(
          (h) => `
        <article class="glossary-item">
          <div class="journal-item-head">
            <strong>${escapeHtml(h.name)}</strong>
            <span class="mono">${h.glyph} ${escapeHtml(h.formatted)}</span>
          </div>
          <p class="muted-note"><strong>Área:</strong> ${escapeHtml(h.area)}</p>
          <p style="margin-top:0.45rem">${escapeHtml(h.plain_meaning)}</p>
          ${
            state.extendedMode && h.extended_meaning
              ? `<div class="extended-box"><h4>Mirada histórica y psicológica</h4><p>${escapeHtml(h.extended_meaning)}</p></div>`
              : ""
          }
          ${
            h.planets_in_house.length
              ? `<p class="muted-note"><strong>Planetas aquí:</strong> ${h.planets_in_house.map(escapeHtml).join(", ")}</p>`
              : ""
          }
          ${renderSourceChips(h.sources)}
        </article>
      `
        )
        .join("")}
    </div>
  `;

  const compareContainer = document.getElementById("house-compare-container");
  if (state.houseComparisonData && compareContainer) {
    renderHouseComparisonResult(state.houseComparisonData, compareContainer);
  }

  document.getElementById("btn-compare-houses")?.addEventListener("click", async (e) => {
    const btn = e.currentTarget;
    if (!compareContainer) return;
    if (state.houseComparisonData && !compareContainer.hidden) {
      compareContainer.hidden = true;
      return;
    }
    if (state.houseComparisonData) {
      renderHouseComparisonResult(state.houseComparisonData, compareContainer);
      return;
    }
    btn.disabled = true;
    const origText = btn.textContent;
    btn.textContent = "Comparando sistemas…";
    try {
      const payload = buildCurrentBirthApiPayload();
      const cmp = await api("/api/casas/comparar", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      state.houseComparisonData = cmp;
      renderHouseComparisonResult(cmp, compareContainer);
      announce(`Comparación lista: ${cmp.changed_count} de ${cmp.total_planets} planetas cambian de casa.`);
    } catch (err) {
      compareContainer.hidden = false;
      compareContainer.innerHTML = `<div class="alert-banner" role="alert">${escapeHtml(err.message)}</div>`;
    } finally {
      btn.disabled = false;
      btn.textContent = origText;
    }
  });
}

function renderSubpanelLifeCycles(cyclesData) {
  const wrap = document.getElementById("subpanel-ciclos");
  if (!wrap) return;
  if (!cyclesData || !cyclesData.cycles) {
    wrap.innerHTML = `<p class="muted-note">Calcula una carta natal para ver tus Retornos de Saturno, Júpiter y Nodos Lunares.</p>`;
    return;
  }

  const statusLabels = {
    pasado: { text: "Pasado", cls: "cycle-status-pasado" },
    activo: { text: "Activo ahora", cls: "cycle-status-activo" },
    "próximo": { text: "Próximo", cls: "cycle-status-proximo" },
  };

  const renderReturnRows = (returnsList = []) =>
    returnsList
      .map((r) => {
        const st = statusLabels[r.status] || statusLabels.pasado;
        const multiPasses =
          r.passes_count > 1
            ? `<p class="muted-note" style="font-size:0.78rem;margin-top:0.25rem">Incluye ${r.passes_count} cruces exactos por retrogradación: ${r.passes
                .map((p) => `${p.local_date}${p.is_retrograde_pass ? " (℞)" : ""}`)
                .join(" · ")}</p>`
            : "";
        return `
          <div class="cycle-return-row ${r.status === "activo" ? "is-active" : ""}">
            <div class="journal-item-head" style="margin-bottom:0.2rem">
              <strong>${escapeHtml(r.label)}</strong>
              <span class="cycle-status-badge ${st.cls}">${st.text}</span>
            </div>
            <div><span class="mono"><strong>${escapeHtml(r.primary_date)}</strong></span> · Edad aproximada: <strong>${r.age_years} años</strong></div>
            ${multiPasses}
          </div>
        `;
      })
      .join("");

  const order = [
    cyclesData.cycles.saturno,
    cyclesData.cycles.jupiter,
    cyclesData.cycles.nodos_lunares,
  ].filter(Boolean);

  wrap.innerHTML = `
    <div class="subpanel-action-row no-print">
      <p class="muted-note" style="margin:0">
        ${escapeHtml(cyclesData.methodology_note)}
        ${cyclesData.current_age_years >= 0 ? ` (Edad actual calculada: <strong class="mono">${cyclesData.current_age_years} años</strong>.)` : ""}
      </p>
      <button type="button" id="btn-export-cycles-ics" class="btn btn-secondary btn-sm">Exportar a mi calendario (.ics)</button>
    </div>
    <div class="cycles-grid">
      ${order
        .map((c) => {
          const g = c.guide || {};
          const displayReturns = c.planet === "Júpiter" && c.returns.length > 4
            ? [
                ...(c.highlighted_return ? [c.highlighted_return] : []),
                ...c.returns.filter((r) => r.occurrence !== c.highlighted_return?.occurrence),
              ]
            : c.returns;

          return `
            <article class="cycle-card">
              <div class="atlas-card-head">
                <div>
                  <span class="pillar-kicker">${escapeHtml(c.planet)} natal en ${escapeHtml(c.natal_position)}${c.natal_house ? ` · Casa ${c.natal_house}` : ""}</span>
                  <h3>${escapeHtml(g.title || c.planet)}</h3>
                </div>
                <div class="atlas-glyph-badge" aria-hidden="true">${c.glyph}</div>
              </div>
              <p class="muted-note" style="font-size:0.83rem"><strong>Cadencia:</strong> ${escapeHtml(g.cycle_years || "")} · ${escapeHtml(g.typical_ages || "")}</p>

              <div class="cycle-return-list">
                ${
                  c.planet === "Júpiter" && c.highlighted_return
                    ? renderReturnRows([c.highlighted_return]) +
                      `<details style="margin-top:0.25rem"><summary style="font-size:0.82rem;cursor:pointer;color:var(--accent-slate);font-weight:600">Ver todos los retornos de Júpiter (${c.returns.length})</summary><div class="cycle-return-list" style="margin-top:0.45rem">${renderReturnRows(c.returns)}</div></details>`
                    : renderReturnRows(displayReturns)
                }
              </div>

              <div class="inspector-block">
                <h4>Astronomía verificable</h4>
                <p class="muted-note" style="font-size:0.84rem">${escapeHtml(g.astronomy || "")}</p>
              </div>
              <p style="font-size:0.89rem">${escapeHtml(g.psychological_meaning || "")}</p>
              ${
                state.extendedMode && g.everyday_experience
                  ? `<div class="example-callout"><h4>Cómo se vive en lo cotidiano</h4><p>${escapeHtml(g.everyday_experience)}</p></div>`
                  : ""
              }
              <p class="pillar-reflection"><strong>Pregunta reflexiva:</strong> ${escapeHtml(g.reflection_prompt || "")}</p>
              ${renderSourceChips(g.source_details || cyclesData.sources)}
            </article>
          `;
        })
        .join("")}
    </div>
  `;

  document.getElementById("btn-export-cycles-ics")?.addEventListener("click", () => {
    const icsEvents = [];
    order.forEach((c) => {
      (c.returns || []).forEach((r) => {
        (r.passes || []).forEach((p, idx) => {
          const passSuffix = r.passes_count > 1 ? ` (Cruce ${idx + 1}/${r.passes_count}${p.is_retrograde_pass ? " ℞" : ""})` : "";
          icsEvents.push({
            uid: `cycle-${c.planet}-${r.occurrence}-${idx}-${p.local_date}`,
            allDay: true,
            dateStr: p.local_date,
            summary: `${r.label}${passSuffix} · AstroLab`,
            description: `${c.planet} vuelve a tu posición natal (${c.natal_position}). Edad aprox.: ${p.age_years} años. ${c.guide?.psychological_meaning || ""}`,
          });
        });
      });
    });
    downloadIcsFile(`astrolab-ciclos-vitales-${cyclesData.birth_date || "carta"}.ics`, icsEvents);
  });
}

function renderSubpanelAspects(natal) {
  const wrap = document.getElementById("subpanel-aspectos");
  if (!natal.aspects.length) {
    wrap.innerHTML = `<p class="muted-note">No se detectaron aspectos mayores dentro de los orbes estándar.</p>`;
    return;
  }
  wrap.innerHTML = `
    <div class="table-scroll">
      <table>
        <caption>Aspectos ptolemaicos mayores ordenados por exactitud (menor orbe = mayor claridad).</caption>
        <thead>
          <tr>
            <th scope="col">Relación</th>
            <th scope="col">Naturaleza</th>
            <th scope="col">Orbe</th>
            <th scope="col">Lectura en palabras simples</th>
          </tr>
        </thead>
        <tbody>
          ${natal.aspects
            .map(
              (a, i) => `
            <tr class="clickable-row" data-aspect-idx="${i}" tabindex="0">
              <td><strong>${a.glyph_a} ${escapeHtml(a.planet_a)} ${a.glyph} ${a.glyph_b} ${escapeHtml(a.planet_b)}</strong><br><small class="muted-note">${escapeHtml(a.aspect)}</small></td>
              <td>${escapeHtml(a.nature)}</td>
              <td class="mono">${a.orb}°</td>
              <td>${escapeHtml(a.summary)} <span class="muted-note">${escapeHtml(a.advice)}</span></td>
            </tr>
          `
            )
            .join("")}
        </tbody>
      </table>
    </div>
  `;
  wrap.querySelectorAll("tr.clickable-row").forEach((row) => {
    const activate = () => {
      const asp = natal.aspects[Number(row.dataset.aspectIdx)];
      if (asp) {
        renderAspectInspector(asp);
        document.getElementById("inspector-content").scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    };
    row.addEventListener("click", activate);
    row.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        activate();
      }
    });
  });
}

function renderTransitWriterBody(data, container) {
  if (!container) return;
  if (!data) {
    container.innerHTML = `
      <p class="muted-note" style="margin:0">
        Pulsa el botón para que nuestro Agente Redactor traduzca tus tránsitos exactos de hoy (calculados con Swiss Ephemeris)
        en una lectura editorial clara, práctica y sin fatalismos.
      </p>
    `;
    return;
  }
  const prot = data.transito_protagonista || {};
  const tips = data.consejos_practicos || [];
  container.innerHTML = `
    <div class="transit-writer-meta">
      <span class="dignity-pill">${escapeHtml(data.mode_label || "Lectura editorial")}</span>
      ${data.cached ? `<span class="muted-note" style="font-size:0.78rem">Desde caché reciente</span>` : ""}
    </div>
    <h4 class="transit-writer-headline">${escapeHtml(data.headline || "")}</h4>
    <div class="transit-writer-panorama">${formatParagraphs(data.panorama_general || "")}</div>
    ${
      prot.titulo
        ? `
      <div class="transit-writer-protagonist">
        <span class="pillar-kicker">Tránsito protagonista</span>
        <h5>${escapeHtml(prot.titulo)}</h5>
        <p>${escapeHtml(prot.explicacion || "")}</p>
        <p class="muted-note" style="font-size:0.86rem;margin:0"><strong>Casa y ritmo:</strong> ${escapeHtml(prot.casa_y_ritmo || "")}</p>
      </div>
    `
        : ""
    }
    ${
      tips.length
        ? `
      <div class="transit-writer-tips">
        <h5>3 sugerencias concretas para hoy</h5>
        <ul>
          ${tips.map((tip) => `<li>${escapeHtml(tip)}</li>`).join("")}
        </ul>
      </div>
    `
        : ""
    }
    ${
      data.pregunta_del_dia
        ? `<p class="pillar-reflection"><strong>Pregunta del día:</strong> ${escapeHtml(data.pregunta_del_dia)}</p>`
        : ""
    }
    ${
      data.aviso_transparencia
        ? `<p class="muted-note transit-writer-disclaimer">${escapeHtml(data.aviso_transparencia)}</p>`
        : ""
    }
    ${renderSourceChips(data.sources)}
  `;
}

function renderTransitCalendarBody(calData, container) {
  if (!container || !calData) return;
  const events = calData.events || [];
  container.innerHTML = `
    <div class="transit-calendar-panel card">
      <div class="subpanel-action-row" style="margin-bottom:0.65rem">
        <div>
          <span class="pillar-kicker">Agenda personal exacta · Próximos ${calData.days} días (${escapeHtml(calData.timezone)})</span>
          <h4>${events.length} ${events.length === 1 ? "tránsito exacto" : "tránsitos exactos"} del ${escapeHtml((calData.start_local || "").slice(0, 10))} al ${escapeHtml((calData.end_local || "").slice(0, 10))}</h4>
        </div>
        <div class="backup-actions no-print">
          ${
            events.length
              ? `<button type="button" id="btn-export-transits-ics" class="btn btn-secondary btn-sm">Exportar a mi calendario (.ics)</button>`
              : ""
          }
          <button type="button" id="btn-close-transit-cal" class="btn btn-ghost btn-sm">Ocultar</button>
        </div>
      </div>
      <p class="muted-note" style="margin-bottom:0.8rem">${escapeHtml(calData.methodology_note || "")}</p>
      ${
        !events.length
          ? `<p class="muted-note">No hay aspectos mayores exactos de Sol–Plutón sobre tus planetas natales en los próximos ${calData.days} días.</p>`
          : `
        <ol class="transit-calendar-list">
          ${events
            .map(
              (ev) => `
            <li class="transit-calendar-item">
              <div class="journal-item-head">
                <strong>${ev.glyph_a} ${escapeHtml(ev.planet_a)}${ev.is_retrograde ? " ℞" : ""} ${ev.glyph} ${ev.glyph_b} ${escapeHtml(ev.planet_b)} natal</strong>
                <span class="mono">${escapeHtml(ev.local_datetime)}</span>
              </div>
              <p class="muted-note" style="font-size:0.82rem;margin:0.15rem 0 0.35rem">
                <strong>${escapeHtml(ev.aspect)}</strong> · ${escapeHtml(ev.rhythm)} · Duración aprox.: ${escapeHtml(ev.duration_hint || "")}
                ${ev.natal_house ? ` · Casa ${ev.natal_house} (${escapeHtml(ev.natal_house_area || "")})` : ""}
              </p>
              <p style="font-size:0.88rem;margin:0">${escapeHtml(ev.brief_explanation || ev.summary)}</p>
            </li>
          `
            )
            .join("")}
        </ol>
      `
      }
      ${renderSourceChips(calData.sources)}
    </div>
  `;
  container.hidden = false;

  document.getElementById("btn-close-transit-cal")?.addEventListener("click", () => {
    container.hidden = true;
  });

  document.getElementById("btn-export-transits-ics")?.addEventListener("click", () => {
    const icsEvents = events.map((ev, idx) => ({
      uid: `transit14-${idx}-${ev.planet_a}-${ev.aspect}-${ev.planet_b}-${ev.local_date}`,
      utcDatetime: ev.utc_datetime,
      durationMinutes: 60,
      summary: `${ev.planet_a} ${ev.aspect} tu ${ev.planet_b} natal · AstroLab`,
      description: `${ev.brief_explanation || ev.summary} (${ev.rhythm}, duración aprox.: ${ev.duration_hint}).`,
    }));
    downloadIcsFile(`astrolab-transitos-14d-${new Date().toISOString().slice(0, 10)}.ics`, icsEvents);
  });
}

function renderSubpanelTransits(transitsData) {
  const wrap = document.getElementById("subpanel-transitos");
  if (!transitsData) {
    wrap.innerHTML = `<p class="muted-note">No hay datos de tránsitos disponibles.</p>`;
    return;
  }
  const items = transitsData.transits || [];
  const writerReady = Boolean(state.transitWriterData);

  wrap.innerHTML = `
    <!-- Tarjeta editorial destacada: Agente Redactor de Tránsitos -->
    <article class="transit-writer-card card" aria-labelledby="transit-writer-heading">
      <div class="subpanel-action-row" style="margin-bottom:0.75rem">
        <div>
          <span class="pillar-kicker">Redacción personalizada en lenguaje claro · Gemini Helium + Swiss Ephemeris</span>
          <h3 id="transit-writer-heading">Análisis redactado de tus tránsitos hoy</h3>
        </div>
        <button type="button" id="btn-write-transits" class="btn btn-primary btn-sm no-print">
          ${writerReady ? "Regenerar redacción" : "Redactar análisis personalizado (Agente Gemini)"}
        </button>
      </div>
      <div id="transit-writer-body" aria-live="polite"></div>
    </article>

    <!-- Barra de acciones: Metodología + Calendario 14 días -->
    <div class="subpanel-action-row" style="margin:1rem 0 0.9rem">
      <p class="muted-note" style="margin:0">${escapeHtml(transitsData.methodology_note)}</p>
      <button type="button" id="btn-load-transit-calendar" class="btn btn-secondary btn-sm no-print">
        Ver calendario de los próximos 14 días
      </button>
    </div>

    <div id="transit-calendar-container" hidden></div>

    ${
      !items.length
        ? `<p class="muted-note">Hoy no hay tránsitos exactos (orbe ≤ 3°) sobre tus planetas natales: jornada tranquila en el cielo personal.</p>`
        : `
      <div class="houses-grid">
        ${items
          .map((t, idx) => {
            const isApplying = String(t.phase || "").startsWith("Aplicativo");
            const phaseShort = isApplying ? "↗ Aplicativo" : "↘ Separativo";
            const tips = Array.isArray(t.practical_tips) ? t.practical_tips : [];
            return `
          <article class="glossary-item transit-detail-card">
            <div class="journal-item-head">
              <strong>${t.glyph_a} ${escapeHtml(t.planet_a)} ${t.glyph} ${t.glyph_b} ${escapeHtml(t.planet_b)}</strong>
              <span class="mono">Orbe ${t.orb}°</span>
            </div>
            <div class="transit-badges-row">
              ${
                t.phase
                  ? `<span class="phase-badge ${isApplying ? "is-applying" : "is-separating"}" title="${escapeHtml(t.phase)}">${phaseShort}</span>`
                  : ""
              }
              ${t.duration_hint ? `<span class="dignity-pill">Duración: ${escapeHtml(t.duration_hint)}</span>` : ""}
              ${
                t.natal_house
                  ? `<span class="dignity-pill">Casa ${t.natal_house}${t.natal_house_area ? ` · ${escapeHtml(t.natal_house_area)}` : ""}</span>`
                  : ""
              }
            </div>
            <p class="muted-note" style="margin-top:0.35rem"><strong>${escapeHtml(t.rhythm)}</strong> · ${escapeHtml(t.nature)}</p>
            <p style="margin-top:0.45rem">${escapeHtml(t.plain_explanation || t.summary)}</p>
            ${
              tips.length
                ? `
              <div class="transit-tips-box">
                <strong>Sugerencias para hoy:</strong>
                <ul>
                  ${tips.map((tip) => `<li>${escapeHtml(tip)}</li>`).join("")}
                </ul>
              </div>
            `
                : `<p class="muted-note">${escapeHtml(t.advice)}</p>`
            }
            ${
              t.reflection_question
                ? `<p class="pillar-reflection" style="margin-top:0.5rem"><strong>Pregunta reflexiva:</strong> ${escapeHtml(t.reflection_question)}</p>`
                : ""
            }
            <div style="margin-top:0.7rem">
              <button type="button" class="btn btn-ghost btn-sm" data-log-transit="${idx}">Anotar en mi Diario →</button>
            </div>
            ${renderSourceChips(t.sources)}
          </article>
        `;
          })
          .join("")}
      </div>
    `
    }
  `;

  const writerBody = document.getElementById("transit-writer-body");
  renderTransitWriterBody(state.transitWriterData, writerBody);

  const calContainer = document.getElementById("transit-calendar-container");
  if (state.transitCalendarData && calContainer) {
    renderTransitCalendarBody(state.transitCalendarData, calContainer);
  }

  document.getElementById("btn-write-transits")?.addEventListener("click", async (e) => {
    const btn = e.currentTarget;
    const forceRefresh = Boolean(state.transitWriterData);
    btn.disabled = true;
    btn.textContent = "Redactando lectura personalizada…";
    if (writerBody) {
      writerBody.innerHTML = `<p class="muted-note">Consultando efemérides y redactando tu análisis editorial de hoy…</p>`;
    }
    try {
      const payload = {
        ...buildCurrentBirthApiPayload(),
        forzar_actualizacion: forceRefresh,
      };
      const result = await api("/api/transitos/redactar", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      state.transitWriterData = result;
      renderTransitWriterBody(result, writerBody);
      btn.textContent = "Regenerar redacción";
      announce(`Análisis redactado listo (${result.mode_label}).`);
    } catch (err) {
      if (writerBody) {
        writerBody.innerHTML = `<div class="alert-banner" role="alert">No se pudo redactar el análisis: ${escapeHtml(err.message)}</div>`;
      }
      btn.textContent = state.transitWriterData
        ? "Regenerar redacción"
        : "Redactar análisis personalizado (Agente Gemini)";
    } finally {
      btn.disabled = false;
    }
  });

  document.getElementById("btn-load-transit-calendar")?.addEventListener("click", async (e) => {
    const btn = e.currentTarget;
    if (!calContainer) return;
    if (state.transitCalendarData && !calContainer.hidden) {
      calContainer.hidden = true;
      return;
    }
    if (state.transitCalendarData) {
      renderTransitCalendarBody(state.transitCalendarData, calContainer);
      return;
    }
    btn.disabled = true;
    const orig = btn.textContent;
    btn.textContent = "Calculando próximos 14 días…";
    try {
      const payload = {
        ...buildCurrentBirthApiPayload(),
        dias: 14,
      };
      const calData = await api("/api/transitos/calendario", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      state.transitCalendarData = calData;
      renderTransitCalendarBody(calData, calContainer);
      announce(`Calendario de 14 días listo: ${calData.count} tránsitos exactos encontrados.`);
    } catch (err) {
      calContainer.hidden = false;
      calContainer.innerHTML = `<div class="alert-banner" role="alert">${escapeHtml(err.message)}</div>`;
    } finally {
      btn.disabled = false;
      btn.textContent = orig;
    }
  });

  wrap.querySelectorAll("[data-log-transit]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const t = items[Number(btn.dataset.logTransit)];
      if (!t) return;
      prefillJournal({
        escuela: "occidental",
        evento: `${t.planet_a} en tránsito ${t.aspect.toLowerCase()} mi ${t.planet_b} natal (orbe ${t.orb}°)`,
        enunciado: `${t.summary} Voy a observar si noto esta dinámica (${t.nature.toLowerCase()}) en los próximos días.`,
      });
    });
  });
}

function activateChartSubtab(key) {
  const buttons = Array.from(document.querySelectorAll(".subtab-btn"));
  buttons.forEach((b) => b.setAttribute("aria-selected", String(b.dataset.subtab === key)));
  document.querySelectorAll(".subpanel").forEach((p) => {
    p.hidden = p.id !== `subpanel-${key}`;
  });
}

function initSubtabs() {
  const buttons = Array.from(document.querySelectorAll(".subtab-btn"));
  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      activateChartSubtab(btn.dataset.subtab);
    });
  });
}

// =========================================================================
// View 2 & Homepage Ribbon: Living Almanac (GET /api/almanaque)
// =========================================================================
function renderAlmanacPersonalBridge() {
  const bridge = document.getElementById("almanac-personal-bridge");
  if (!bridge) return;

  if (!state.activeProfile || !state.currentData?.carta_natal || !state.almanacData) {
    bridge.hidden = true;
    bridge.innerHTML = "";
    return;
  }

  const displayName = getActiveProfileDisplayName();
  const season = state.almanacData.solar_season || {};
  const bal = state.currentData.carta_natal.balance || {};
  const domEl = bal.dominant_element || "";
  const leastEl = bal.least_element || "";
  const seasonEl = season.element || "";
  const transits = state.currentData.transitos_hoy?.transits || [];
  const transitCount = transits.length;

  let elementLine = "";
  if (seasonEl && domEl && seasonEl === domEl) {
    elementLine = `La temporada solar actual (<strong>${escapeHtml(season.season_title || season.sign || "")}</strong> · elemento <strong>${escapeHtml(seasonEl)}</strong>) coincide con tu elemento dominante (<strong>${escapeHtml(domEl)}</strong>): un clima celeste afín a tus recursos habituales.`;
  } else if (seasonEl && leastEl && seasonEl === leastEl) {
    elementLine = `La temporada solar actual (<strong>${escapeHtml(season.season_title || season.sign || "")}</strong> · elemento <strong>${escapeHtml(seasonEl)}</strong>) complementa el elemento menos presente en tu carta (<strong>${escapeHtml(leastEl)}</strong>): buena ocasión para practicar ese ritmo.`;
  } else if (seasonEl && domEl) {
    elementLine = `La temporada solar actual (<strong>${escapeHtml(season.season_title || season.sign || "")}</strong> · elemento <strong>${escapeHtml(seasonEl)}</strong>) dialoga con tu elemento dominante (<strong>${escapeHtml(domEl)}</strong>), invitando a equilibrar ambos enfoques.`;
  }

  const tightest = transits[0];
  const transitLine =
    transitCount > 0
      ? `Hoy tienes <strong>${transitCount} ${transitCount === 1 ? "tránsito exacto" : "tránsitos exactos"}</strong> sobre tu carta natal${tightest ? ` (el más cerrado: ${escapeHtml(tightest.planet_a)} ${escapeHtml(tightest.aspect.toLowerCase())} tu ${escapeHtml(tightest.planet_b)}, orbe ${tightest.orb}°)` : ""}.`
      : "Hoy no hay tránsitos mayores exactos dentro de orbe estricto sobre tus planetas natales: una jornada tranquila para consolidar.";

  bridge.innerHTML = `
    <div class="almanac-bridge-head">
      <div>
        <span class="pillar-kicker">Puente personal con el cielo hoy</span>
        <h3 id="almanac-bridge-heading">Cómo dialoga hoy el cielo con ${escapeHtml(displayName)}</h3>
      </div>
      <button type="button" id="btn-almanac-to-transits" class="btn btn-primary btn-sm">Ver mis tránsitos hoy →</button>
    </div>
    ${elementLine ? `<p>${elementLine}</p>` : ""}
    <p class="muted-note">${transitLine}</p>
  `;
  bridge.hidden = false;

  document.getElementById("btn-almanac-to-transits")?.addEventListener("click", () => {
    switchView("carta");
    activateChartSubtab("transitos");
    document.getElementById("details-explorer-heading")?.scrollIntoView({ behavior: "smooth", block: "start" });
  });
}

async function loadLivingAlmanac() {
  const ribbonBody = document.getElementById("live-ribbon-body");
  const container = document.getElementById("sky-today-content");
  try {
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "Europe/Madrid";
    const alm = await api(`/api/almanaque?tz=${encodeURIComponent(tz)}`);
    state.almanacData = alm;
    renderLiveRibbon(alm, ribbonBody);
    renderDailyMilestoneCard();
    renderLivingAlmanacFull(alm, container);
    renderAlmanacPersonalBridge();
  } catch (err) {
    if (ribbonBody) {
      ribbonBody.innerHTML = `<p class="muted-note">No se pudo actualizar el pulso del cielo (${escapeHtml(err.message)}).</p>`;
    }
    if (container) {
      container.innerHTML = `<div class="alert-banner" role="alert">No se pudo cargar el almanaque: ${escapeHtml(err.message)}</div>`;
    }
  }
}

function renderLiveRibbon(alm, ribbonBody) {
  if (!ribbonBody) return;
  const sky = alm.sky_today;
  const season = alm.solar_season;
  const nextLun = alm.lunations?.[0];
  const nextIng = alm.ingresses?.[0];
  const retroNames = alm.retrogrades.length
    ? alm.retrogrades.map((r) => `${r.glyph} ${r.name}`).join(", ")
    : "Ninguno hoy";

  ribbonBody.innerHTML = `
    <div class="live-ribbon-item">
      <strong>☉ ${escapeHtml(season.season_title)}</strong>
      <span class="muted-note">Sol en <span class="mono">${escapeHtml(season.formatted)}</span> · ${escapeHtml(season.element)}</span>
    </div>
    <div class="live-ribbon-item">
      <strong>${sky.moon_phase.emoji} ${escapeHtml(sky.moon_phase.name)} (${sky.moon_phase.illumination_pct}%)</strong>
      <span class="muted-note">${escapeHtml(sky.local_datetime)} (${escapeHtml(alm.timezone)})</span>
    </div>
    <div class="live-ribbon-item">
      <strong>${nextLun ? `${nextLun.emoji} Próxima ${escapeHtml(nextLun.type)}` : "Lunaciones"}</strong>
      <span class="muted-note">${nextLun ? `${escapeHtml(nextLun.local_date)} en ${escapeHtml(nextLun.formatted)}` : "Sin lunación en ventana"}</span>
    </div>
    <div class="live-ribbon-item">
      <strong>℞ Retrógrados hoy (${alm.retrogrades.length})</strong>
      <span class="muted-note">${escapeHtml(retroNames)}${nextIng ? ` · Próx. ingreso: ${escapeHtml(nextIng.planet)} → ${escapeHtml(nextIng.to_sign)}` : ""}</span>
    </div>
  `;
}

function renderLivingAlmanacFull(alm, container) {
  if (!container) return;
  const sky = alm.sky_today;
  const season = alm.solar_season;

  const retroHtml = alm.retrogrades.length
    ? alm.retrogrades
        .map(
          (r) => `
        <details style="margin-top:0.55rem">
          <summary><strong>${r.glyph} ${escapeHtml(r.name)} ℞</strong> en ${escapeHtml(r.formatted)}</summary>
          <p class="muted-note" style="margin-top:0.35rem">${escapeHtml(r.retrograde_note)}</p>
        </details>
      `
        )
        .join("")
    : `<p class="muted-note">Ningún planeta principal se encuentra en retrogradación aparente hoy.</p>`;

  const lunationsHtml = (alm.lunations || []).length
    ? `<div class="almanac-timeline-grid">
        ${alm.lunations
          .map(
            (l) => `
          <article class="almanac-event-card">
            <div class="journal-item-head">
              <strong>${l.emoji} ${escapeHtml(l.type)} en ${l.sign_glyph} ${escapeHtml(l.sign)}</strong>
              <span class="mono">${escapeHtml(l.formatted)}</span>
            </div>
            <p class="mono muted-note" style="font-size:0.8rem">Local: ${escapeHtml(l.local_datetime)} · ${escapeHtml(l.utc_datetime)}</p>
            <p style="font-size:0.9rem">${escapeHtml(l.note)}</p>
            <p class="pillar-reflection"><strong>Pregunta reflexiva:</strong> ${escapeHtml(l.reflection_prompt)}</p>
            ${renderSourceChips(l.sources)}
          </article>
        `
          )
          .join("")}
      </div>`
    : `<p class="muted-note">No hay lunaciones exactas en esta ventana.</p>`;

  const ingressesHtml = (alm.ingresses || []).length
    ? `<div class="almanac-timeline-grid">
        ${alm.ingresses
          .map(
            (ing) => `
          <article class="almanac-event-card">
            <div class="journal-item-head">
              <strong>${ing.glyph} ${escapeHtml(ing.planet)}: ${escapeHtml(ing.from_sign)} → ${ing.to_sign_glyph} ${escapeHtml(ing.to_sign)}</strong>
              ${ing.es_reingreso_retrogrado ? '<span class="retro-pill">℞ Reingreso retrógrado</span>' : '<span class="dignity-pill">Ingreso directo</span>'}
            </div>
            <p class="mono muted-note" style="font-size:0.8rem">Local: ${escapeHtml(ing.local_datetime)} · ${escapeHtml(ing.utc_datetime)}</p>
            <p style="font-size:0.88rem">${escapeHtml(ing.note)}</p>
            ${renderSourceChips(ing.sources)}
          </article>
        `
          )
          .join("")}
      </div>`
    : `<p class="muted-note">Sin ingresos planetarios mayores en los próximos ${alm.days_ahead} días.</p>`;

  const stationsHtml = (alm.stations || []).length
    ? `<div class="almanac-timeline-grid">
        ${alm.stations
          .map(
            (st) => `
          <article class="almanac-event-card">
            <div class="journal-item-head">
              <strong>${st.glyph} ${escapeHtml(st.label)}</strong>
              <span class="mono">${escapeHtml(st.formatted)}</span>
            </div>
            <p class="mono muted-note" style="font-size:0.8rem">Local: ${escapeHtml(st.local_datetime)} · ${escapeHtml(st.utc_datetime)}</p>
            <p style="font-size:0.88rem">${escapeHtml(st.note)}</p>
            ${renderSourceChips(st.sources)}
          </article>
        `
          )
          .join("")}
      </div>`
    : `<p class="muted-note">Ningún planeta cambia entre movimiento directo y retrógrado en los próximos ${alm.days_ahead} días.</p>`;

  const skyAspectsHtml = (alm.sky_aspects || []).length
    ? `<div class="houses-grid">
        ${alm.sky_aspects
          .map(
            (a) => `
          <article class="glossary-item">
            <div class="journal-item-head">
              <strong>${a.glyph_a} ${escapeHtml(a.planet_a)} ${a.glyph} ${a.glyph_b} ${escapeHtml(a.planet_b)}</strong>
              <span class="mono">Orbe ${a.orb}°</span>
            </div>
            <p class="muted-note">${escapeHtml(a.aspect)} · ${escapeHtml(a.nature)}</p>
            <p style="font-size:0.88rem;margin-top:0.35rem">${escapeHtml(a.plain_meaning)}</p>
            ${renderSourceChips(a.sources)}
          </article>
        `
          )
          .join("")}
      </div>`
    : `<p class="muted-note">Hoy no hay aspectos mayores cerrados (orbe ≤ 3,5°) entre planetas en el cielo.</p>`;

  const pillarJumpMap = {
    vedic_jyotish: { view: "escuelas", label: "Comparar con Jyotish →" },
    chinese_bazi: { view: "escuelas", label: "Comparar con BaZi →" },
    symbolic_tarot: { view: "tarot", label: "Abrir Tarot Reflexivo →" },
    critical_thinking: { view: "diario", label: "Ir al Diario & Control →" },
  };

  container.innerHTML = `
    <div class="subpanel-action-row no-print" style="margin-bottom:0">
      <p class="muted-note" style="margin:0">Exporta todas las lunaciones exactas, ingresos y estaciones de los próximos ${alm.days_ahead} días a tu calendario personal.</p>
      <button type="button" id="btn-export-almanac-ics" class="btn btn-secondary btn-sm">Exportar a mi calendario (.ics)</button>
    </div>

    <!-- Temporada Solar actual -->
    <article class="card season-hero-card">
      <div class="journal-item-head">
        <span class="pillar-kicker">Temporada Solar Activa · Sol en ${season.glyph} ${escapeHtml(season.formatted)}</span>
        <span class="dignity-pill">${escapeHtml(season.element)} · ${escapeHtml(season.modality)}</span>
      </div>
      <h3>${escapeHtml(season.season_title)}</h3>
      <p>${escapeHtml(season.editorial_note)}</p>
      <div class="season-comparison-box">
        <h4>Tradición Clásica vs. Astrología Psicológica Moderna</h4>
        <p>${escapeHtml(season.classical_vs_modern)}</p>
      </div>
      ${renderSourceChips(season.source_details)}
    </article>

    <!-- Fase lunar + Retrogradaciones -->
    <div class="sky-hero-grid">
      <article class="card">
        <span class="pillar-kicker">Fase lunar hoy · ${escapeHtml(sky.local_datetime)} (${escapeHtml(alm.timezone)})</span>
        <div style="display:flex;align-items:center;gap:0.85rem;margin:0.5rem 0">
          <span class="moon-emoji-big" aria-hidden="true">${sky.moon_phase.emoji}</span>
          <div>
            <h3>${escapeHtml(sky.moon_phase.name)}</h3>
            <p class="mono muted-note">Iluminación: ${sky.moon_phase.illumination_pct}% · Elongación: ${sky.moon_phase.elongation_deg}°</p>
          </div>
        </div>
        <p>${escapeHtml(sky.moon_phase.description)}</p>
        ${renderSourceChips(sky.moon_phase.sources)}
      </article>

      <article class="card">
        <span class="pillar-kicker">Retrogradaciones aparentes activas</span>
        <h3>Planetas retrógrados hoy (${alm.retrogrades.length})</h3>
        <p class="muted-note">Recordatorio astronómico: ningún planeta gira hacia atrás; es un efecto orbital de perspectiva que la tradición lee como pausa para revisar.</p>
        ${retroHtml}
        ${renderSourceChips(sky.sources)}
      </article>
    </div>

    <!-- Próximas Lunaciones exactas (30 días) -->
    <article class="card">
      <span class="pillar-kicker">Calendario sinódico exacto · Próximos ${alm.days_ahead} días</span>
      <h3>Próximas Lunaciones (Luna Nueva y Luna Llena)</h3>
      <p class="muted-note" style="margin-bottom:0.9rem">Calculadas por bisección sobre efemérides reales hasta precisión &lt; 0,001° en longitud eclíptica.</p>
      ${lunationsHtml}
    </article>

    <!-- Próximos Ingresos Planetarios -->
    <article class="card">
      <span class="pillar-kicker">Cambios de signo en el cielo · Próximos ${alm.days_ahead} días</span>
      <h3>Ingresos Planetarios</h3>
      <p class="muted-note" style="margin-bottom:0.9rem">Sol y planetas de Mercurio a Plutón entrando en un nuevo signo zodiacal (se señalan reingresos retrógrados).</p>
      ${ingressesHtml}
    </article>

    <!-- Estaciones retrógradas / directas -->
    <article class="card">
      <span class="pillar-kicker">Cambios de dirección aparente · Próximos ${alm.days_ahead} días</span>
      <h3>Estaciones Retrógradas y Directas</h3>
      ${stationsHtml}
    </article>

    <!-- Aspectos del cielo hoy (≤ 3.5°) -->
    <article class="card">
      <span class="pillar-kicker">Geometría celeste hoy · Orbe estricto ≤ 3,5°</span>
      <h3>Aspectos exactos del cielo hoy</h3>
      ${skyAspectsHtml}
    </article>

    <!-- Posiciones actuales -->
    <article class="card">
      <h3>Posiciones planetarias actuales</h3>
      <div class="table-scroll">
        <table>
          <caption>Cielo geocéntrico tropical calculado para ${escapeHtml(sky.utc_datetime)} (JD ${sky.julian_day}).</caption>
          <thead>
            <tr>
              <th scope="col">Planeta</th>
              <th scope="col">Signo y grado</th>
              <th scope="col">Velocidad</th>
              <th scope="col">Tema cotidiano</th>
            </tr>
          </thead>
          <tbody>
            ${sky.planets
              .map(
                (p) => `
              <tr>
                <td><strong>${p.glyph} ${escapeHtml(p.name)}</strong> ${p.retrograde ? '<span class="retro-pill">℞</span>' : ""}</td>
                <td class="mono">${escapeHtml(p.formatted)}</td>
                <td class="mono">${p.speed}°/d</td>
                <td class="muted-note">${escapeHtml(p.plain_meaning)}</td>
              </tr>
            `
              )
              .join("")}
          </tbody>
        </table>
      </div>
    </article>

    <!-- Cuatro pilares permanentes del almanaque -->
    <section class="section-block" style="margin-top:0">
      <h3>Cuatro miradas permanentes del almanaque</h3>
      <p class="section-subtitle" style="margin-bottom:1rem">Puentes cotidianos con el Jyotish védico, el BaZi chino, el Tarot reflexivo y el pensamiento crítico.</p>
      <div class="pillars-grid">
        ${(alm.living_pillars || [])
          .map((pil) => {
            const cta = pillarJumpMap[pil.id];
            return `
              <article class="card" style="display:flex;flex-direction:column;gap:0.45rem">
                <span class="pillar-kicker">${escapeHtml(pil.tradition)}</span>
                <h4>${escapeHtml(pil.title)}</h4>
                <p class="muted-note" style="font-size:0.82rem">${escapeHtml(pil.epistemology_note)}</p>
                <p style="font-size:0.9rem">${escapeHtml(pil.body)}</p>
                <p class="pillar-reflection"><strong>Pregunta del día:</strong> ${escapeHtml(pil.daily_question)}</p>
                ${cta ? `<div style="margin-top:0.4rem"><button type="button" class="btn btn-ghost btn-sm" data-jump-view="${cta.view}">${cta.label}</button></div>` : ""}
                ${renderSourceChips(pil.source_details)}
              </article>
            `;
          })
          .join("")}
      </div>
    </section>
  `;

  document.getElementById("btn-export-almanac-ics")?.addEventListener("click", () => {
    const icsEvents = [];
    (alm.lunations || []).forEach((l, i) => {
      icsEvents.push({
        uid: `lunation-${i}-${l.local_date}`,
        utcDatetime: l.utc_datetime,
        durationMinutes: 60,
        summary: `${l.emoji} ${l.type} en ${l.sign} (${l.formatted}) · AstroLab`,
        description: `${l.note} Pregunta reflexiva: ${l.reflection_prompt}`,
      });
    });
    (alm.ingresses || []).forEach((ing, i) => {
      icsEvents.push({
        uid: `ingress-${i}-${ing.planet}-${ing.local_date}`,
        utcDatetime: ing.utc_datetime,
        durationMinutes: 30,
        summary: `${ing.planet} entra en ${ing.to_sign}${ing.es_reingreso_retrogrado ? " (℞)" : ""} · AstroLab`,
        description: ing.note,
      });
    });
    (alm.stations || []).forEach((st, i) => {
      icsEvents.push({
        uid: `station-${i}-${st.planet}-${st.local_date}`,
        utcDatetime: st.utc_datetime,
        durationMinutes: 30,
        summary: `${st.label} (${st.formatted}) · AstroLab`,
        description: st.note,
      });
    });
    downloadIcsFile(`astrolab-almanaque-${alm.days_ahead}d.ics`, icsEvents);
  });
}

// =========================================================================
// View 3 & Beginner Guide: Encyclopedic Atlas (GET /api/atlas)
// =========================================================================
async function loadAtlasCatalog() {
  try {
    const catalog = await api("/api/atlas");
    state.atlasData = catalog;
    renderBeginnerGuide(catalog.beginner_guide || []);
    renderAtlasContent();
  } catch (err) {
    console.error("Error cargando Atlas:", err);
    const guideEl = document.getElementById("beginner-guide-content");
    if (guideEl) guideEl.innerHTML = `<p class="muted-note">No se pudo cargar la guía introductoria.</p>`;
    const atlasEl = document.getElementById("atlas-content");
    if (atlasEl) atlasEl.innerHTML = `<div class="alert-banner" role="alert">No se pudo cargar el Atlas: ${escapeHtml(err.message)}</div>`;
  }
}

function renderBeginnerGuide(steps) {
  const container = document.getElementById("beginner-guide-content");
  if (!container || !steps.length) return;
  container.innerHTML = steps
    .map(
      (s) => `
      <article class="guide-step-card">
        <span class="pillar-kicker">Guía paso ${s.step} de ${steps.length}</span>
        <h3>${escapeHtml(s.title)}</h3>
        <p style="font-size:0.9rem">${escapeHtml(s.summary)}</p>
        <p class="pillar-reflection"><strong>Consejo práctico:</strong> ${escapeHtml(s.practical_tip)}</p>
        ${renderSourceChips(s.source_details)}
      </article>
    `
    )
    .join("");
}

function getAtlasSignPlacements(signName) {
  const natal = state.currentData?.carta_natal;
  if (!natal) return [];
  const matches = [];
  for (const p of natal.planets || []) {
    if (p.sign === signName) {
      matches.push(`${p.glyph || ""} ${p.name}`.trim());
    }
  }
  if (!natal.meta?.time_unknown && natal.angles?.ascendant?.sign === signName) {
    matches.push("↑ ASC");
  }
  if (!natal.meta?.time_unknown && natal.angles?.midheaven?.sign === signName) {
    matches.push("MC");
  }
  return matches;
}

function getAtlasHousePlacementInfo(houseNum) {
  const natal = state.currentData?.carta_natal;
  if (!natal || natal.meta?.time_unknown) return null;
  const planets = (natal.planets || [])
    .filter((p) => Number(p.house) === Number(houseNum))
    .map((p) => `${p.glyph || ""} ${p.name}`.trim());
  const houseObj = (natal.houses || []).find((h) => Number(h.house) === Number(houseNum));
  const signLabel = houseObj?.sign ? `${houseObj.sign_glyph || ""} ${houseObj.sign}`.trim() : "";
  if (!planets.length && !signLabel) return null;
  return { planets, signLabel };
}

function renderAtlasContent() {
  const wrap = document.getElementById("atlas-content");
  if (!wrap || !state.atlasData) return;

  const q = state.atlasQuery.trim().toLowerCase();
  const tab = state.atlasTab;

  if (tab === "signs") {
    const items = (state.atlasData.signs || []).filter((s) => {
      if (!q) return true;
      const hay = `${s.name} ${s.element} ${s.modality} ${s.traditional_ruler} ${s.modern_ruler} ${s.summary} ${s.editorial_note} ${s.classical_vs_modern} ${(s.keywords || []).join(" ")}`.toLowerCase();
      return hay.includes(q);
    });
    if (!items.length) {
      wrap.innerHTML = `<p class="muted-note">No hay signos que coincidan con "${escapeHtml(state.atlasQuery)}".</p>`;
      return;
    }
    wrap.innerHTML = `
      <div class="atlas-grid">
        ${items
          .map((s) => {
            const inChart = getAtlasSignPlacements(s.name);
            return `
          <article class="atlas-card">
            <div class="atlas-card-head">
              <div>
                <span class="pillar-kicker">${escapeHtml(s.element)} · ${escapeHtml(s.modality)} · ${escapeHtml(s.polarity)}</span>
                <h3>${escapeHtml(s.name)}</h3>
              </div>
              <div class="atlas-glyph-badge" aria-hidden="true">${s.glyph}</div>
            </div>
            ${
              inChart.length
                ? `<div class="atlas-in-chart-badge">En tu carta: ${escapeHtml(inChart.join(" · "))}</div>`
                : ""
            }
            <p class="muted-note" style="font-size:0.84rem">
              <strong>Regente clásico:</strong> ${escapeHtml(s.traditional_ruler)}
              ${s.modern_ruler !== s.traditional_ruler ? ` · <strong>Corregente moderno:</strong> ${escapeHtml(s.modern_ruler)}` : ""}
            </p>
            <p class="muted-note" style="font-size:0.83rem"><strong>Estación (Norte / Sur):</strong> ${escapeHtml(s.hemisphere_note || s.season_note)}</p>
            <div class="keyword-tags">
              ${(s.keywords || []).map((k) => `<span class="keyword-tag">${escapeHtml(k)}</span>`).join("")}
            </div>
            <p style="font-size:0.9rem">${escapeHtml(s.editorial_note || s.summary)}</p>
            ${
              state.extendedMode && s.extended_meaning
                ? `<div class="extended-box"><h4>Explicación ampliada</h4><p>${escapeHtml(s.extended_meaning)}</p></div>`
                : ""
            }
            ${
              s.classical_vs_modern
                ? `<div class="classical-modern-box"><h4>Clásico vs. Moderno</h4><p style="font-size:0.86rem">${escapeHtml(s.classical_vs_modern)}</p></div>`
                : ""
            }
            <p class="pillar-reflection"><strong>Pregunta reflexiva:</strong> ${escapeHtml(s.reflection)}</p>
            ${renderSourceChips(s.source_details)}
          </article>
        `;
          })
          .join("")}
      </div>
    `;
    return;
  }

  if (tab === "planets") {
    const items = (state.atlasData.planets || []).filter((p) => {
      if (!q) return true;
      const hay = `${p.name} ${p.category} ${p.question} ${p.astronomy} ${p.plain_meaning} ${p.extended_meaning || ""} ${p.retrograde_note} ${p.retrograde_natal_vs_transit || ""}`.toLowerCase();
      return hay.includes(q);
    });
    if (!items.length) {
      wrap.innerHTML = `<p class="muted-note">No hay planetas que coincidan con "${escapeHtml(state.atlasQuery)}".</p>`;
      return;
    }
    wrap.innerHTML = `
      <div class="atlas-grid">
        ${items
          .map(
            (p) => `
          <article class="atlas-card">
            <div class="atlas-card-head">
              <div>
                <span class="pillar-kicker">${escapeHtml(p.category)}</span>
                <h3>${escapeHtml(p.name)}</h3>
              </div>
              <div class="atlas-glyph-badge" aria-hidden="true">${p.glyph}</div>
            </div>
            <p><strong>¿Qué pregunta responde?</strong> ${escapeHtml(p.question)}</p>
            <p style="font-size:0.9rem">${escapeHtml(p.plain_meaning)}</p>
            ${
              state.extendedMode && p.extended_meaning
                ? `<div class="extended-box"><h4>Historia y enfoque psicológico</h4><p>${escapeHtml(p.extended_meaning)}</p></div>`
                : ""
            }
            <div class="inspector-block">
              <h4>Base astronómica</h4>
              <p class="muted-note" style="font-size:0.84rem">${escapeHtml(p.astronomy)}</p>
            </div>
            <div class="inspector-block">
              <h4>Retrogradación ${renderRetroPillButton("℞ Ver en Glosario")}</h4>
              <p class="muted-note" style="font-size:0.84rem">${escapeHtml(
                state.extendedMode && p.retrograde_natal_vs_transit ? p.retrograde_natal_vs_transit : p.retrograde_note
              )}</p>
            </div>
            ${renderSourceChips(p.source_details)}
          </article>
        `
          )
          .join("")}
      </div>
    `;
    return;
  }

  if (tab === "houses") {
    const items = (state.atlasData.houses || []).filter((h) => {
      if (!q) return true;
      const hay = `casa ${h.number} ${h.name} ${h.area} ${h.plain_meaning} ${h.extended_meaning || ""} ${h.reflection}`.toLowerCase();
      return hay.includes(q);
    });
    if (!items.length) {
      wrap.innerHTML = `<p class="muted-note">No hay casas que coincidan con "${escapeHtml(state.atlasQuery)}".</p>`;
      return;
    }
    wrap.innerHTML = `
      <div class="atlas-grid">
        ${items
          .map((h) => {
            const houseInfo = getAtlasHousePlacementInfo(h.number);
            let badgeHtml = "";
            if (houseInfo?.planets.length) {
              const prefix = houseInfo.signLabel ? `${houseInfo.signLabel} · ` : "";
              badgeHtml = `<div class="atlas-in-chart-badge">En tu carta: ${escapeHtml(prefix + houseInfo.planets.join(" · "))}</div>`;
            } else if (houseInfo?.signLabel) {
              badgeHtml = `<div class="atlas-in-chart-badge atlas-in-chart-subtle">En tu carta: ${escapeHtml(houseInfo.signLabel)}</div>`;
            }
            return `
          <article class="atlas-card">
            <div class="atlas-card-head">
              <div>
                <span class="pillar-kicker">Escenario #${h.number} de 12</span>
                <h3>${escapeHtml(h.name)}</h3>
              </div>
              <div class="atlas-glyph-badge mono" aria-hidden="true">${h.number}</div>
            </div>
            ${badgeHtml}
            <p class="muted-note"><strong>Áreas de vida:</strong> ${escapeHtml(h.area)}</p>
            <p style="font-size:0.9rem">${escapeHtml(h.plain_meaning)}</p>
            ${
              state.extendedMode && h.extended_meaning
                ? `<div class="extended-box"><h4>Tradición antigua y psicología</h4><p>${escapeHtml(h.extended_meaning)}</p></div>`
                : ""
            }
            <p class="pillar-reflection"><strong>Pregunta reflexiva:</strong> ${escapeHtml(h.reflection)}</p>
            ${renderSourceChips(h.source_details)}
          </article>
        `;
          })
          .join("")}
      </div>
    `;
    return;
  }

  // Aspects
  const items = (state.atlasData.aspects || []).filter((a) => {
    if (!q) return true;
    const hay = `${a.name} ${a.angle} ${a.nature} ${a.plain_meaning} ${a.extended_meaning || ""} ${a.example || ""} ${a.advice}`.toLowerCase();
    return hay.includes(q);
  });
  if (!items.length) {
    wrap.innerHTML = `<p class="muted-note">No hay aspectos que coincidan con "${escapeHtml(state.atlasQuery)}".</p>`;
    return;
  }
  wrap.innerHTML = `
    <div class="atlas-grid">
      ${items
        .map(
          (a) => `
        <article class="atlas-card">
          <div class="atlas-card-head">
            <div>
              <span class="pillar-kicker">Ángulo ${a.angle}° · Orbe estándar ±${a.orb}°</span>
              <h3>${escapeHtml(a.name)}</h3>
            </div>
            <div class="atlas-glyph-badge" aria-hidden="true">${a.glyph}</div>
          </div>
          <p class="muted-note"><strong>Dinámica:</strong> ${escapeHtml(a.nature)}</p>
          <p style="font-size:0.9rem">${escapeHtml(a.plain_meaning)}</p>
          ${
            state.extendedMode && a.extended_meaning
              ? `<div class="extended-box"><h4>Tradición clásica y psicología</h4><p>${escapeHtml(a.extended_meaning)}</p></div>`
              : ""
          }
          ${
            state.extendedMode && a.example
              ? `<div class="example-callout"><h4>Ejemplo concreto</h4><p>${escapeHtml(a.example)}</p></div>`
              : ""
          }
          <p class="pillar-reflection"><strong>Cómo trabajarlo:</strong> ${escapeHtml(a.advice)}</p>
          ${renderSourceChips(a.source_details)}
        </article>
      `
        )
        .join("")}
    </div>
  `;
}

function initAtlasControls() {
  const buttons = Array.from(document.querySelectorAll(".atlas-tab-btn"));
  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      state.atlasTab = btn.dataset.atlasTab;
      buttons.forEach((b) => b.setAttribute("aria-selected", String(b.dataset.atlasTab === state.atlasTab)));
      renderAtlasContent();
    });
  });

  const searchInput = document.getElementById("atlas-search");
  let timer = null;
  searchInput.addEventListener("input", (e) => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      state.atlasQuery = e.target.value;
      renderAtlasContent();
    }, 120);
  });
}

// =========================================================================
// View 4: Educational Synastry (POST /api/sinastria)
// =========================================================================
function syncSynastryProfileSelects() {
  const selects = document.querySelectorAll(".syn-profile-select");
  selects.forEach((sel) => {
    const prevVal = sel.value;
    const options = [
      `<option value="">— Introducir datos manualmente —</option>`,
      ...state.profiles.map(
        (p) =>
          `<option value="${escapeHtml(p.id)}">${escapeHtml(p.nombre)} (${escapeHtml(p.fecha)} · ${escapeHtml(p.ciudad)})</option>`
      ),
    ];
    sel.innerHTML = options.join("");
    if (prevVal && state.profiles.some((p) => String(p.id) === prevVal)) {
      sel.value = prevVal;
    }
  });
}

function fillSynastryPerson(side, prof) {
  document.getElementById(`syn-${side}-nombre`).value = prof.nombre || (side === "a" ? "Persona A" : "Persona B");
  document.getElementById(`syn-${side}-fecha`).value = prof.fecha || "";
  const unknown = Boolean(prof.hora_desconocida);
  const chk = document.getElementById(`syn-${side}-unknown`);
  const timeEl = document.getElementById(`syn-${side}-hora`);
  chk.checked = unknown;
  timeEl.disabled = unknown;
  timeEl.value = unknown ? "" : prof.hora || "12:00";
  document.getElementById(`syn-${side}-ciudad`).value = prof.ciudad || "Madrid, España";
  document.getElementById(`syn-${side}-lat`).value = prof.lat ?? "";
  document.getElementById(`syn-${side}-lon`).value = prof.lon ?? "";
  document.getElementById(`syn-${side}-tz`).value = prof.timezone || "";
}

function readSynastryPerson(side) {
  syncCityCoordinates(`syn-${side}-ciudad`, `syn-${side}-lat`, `syn-${side}-lon`, `syn-${side}-tz`);
  const unknown = document.getElementById(`syn-${side}-unknown`).checked;
  const latRaw = document.getElementById(`syn-${side}-lat`).value.trim();
  const lonRaw = document.getElementById(`syn-${side}-lon`).value.trim();
  const tzRaw = document.getElementById(`syn-${side}-tz`).value.trim();
  return {
    nombre: document.getElementById(`syn-${side}-nombre`).value.trim() || (side === "a" ? "Persona A" : "Persona B"),
    fecha: document.getElementById(`syn-${side}-fecha`).value.trim(),
    hora: unknown ? null : document.getElementById(`syn-${side}-hora`).value.trim() || "12:00",
    hora_desconocida: unknown,
    ciudad: document.getElementById(`syn-${side}-ciudad`).value.trim(),
    lat: latRaw !== "" ? Number(latRaw) : null,
    lon: lonRaw !== "" ? Number(lonRaw) : null,
    timezone: tzRaw || null,
  };
}

async function calculateSynastryFromForm() {
  showFormError("synastry-form-error", "");
  const persona_a = readSynastryPerson("a");
  const persona_b = readSynastryPerson("b");

  if (!persona_a.fecha || !persona_b.fecha) {
    showFormError("synastry-form-error", "Indica las fechas de nacimiento de ambas personas para comparar.");
    return;
  }

  const btn = document.getElementById("btn-calc-synastry");
  btn.disabled = true;
  btn.textContent = "Calculando sinastría…";

  try {
    const res = await api("/api/sinastria", {
      method: "POST",
      body: JSON.stringify({ persona_a, persona_b }),
    });
    renderSynastryResults(res);
    announce(`Sinastría calculada entre ${res.person_a.label} y ${res.person_b.label}.`);
  } catch (err) {
    showFormError("synastry-form-error", err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "Comparar cartas (Sinastría)";
  }
}

function renderSynastryResults(syn) {
  const wrap = document.getElementById("synastry-results");
  wrap.hidden = false;

  const es = syn.element_synthesis;
  const groupKeys = ["fluidez_apoyo", "fusion_intensidad", "dialogo_reto"];

  wrap.innerHTML = `
    <div class="synastry-pair-strip">
      ${[syn.person_a, syn.person_b]
        .map(
          (p) => `
        <article class="card">
          <span class="pillar-kicker">${escapeHtml(p.city)} · ${escapeHtml(p.date)}${p.time_unknown ? " (hora desconocida)" : ` · ${escapeHtml(p.time || "")}`}</span>
          <h3>${escapeHtml(p.label)}</h3>
          <p class="muted-note">
            <strong>Sol:</strong> <span class="mono">${escapeHtml(p.sun)}</span> ·
            <strong>Luna:</strong> <span class="mono">${escapeHtml(p.moon)}</span> ·
            <strong>Ascendente:</strong> <span class="mono">${escapeHtml(p.ascendant)}</span>
          </p>
          <p class="muted-note" style="margin-top:0.35rem">
            <strong>Elemento dominante:</strong> ${escapeHtml(p.dominant_element)} · <strong>Ritmo:</strong> ${escapeHtml(p.dominant_modality)}
          </p>
        </article>
      `
        )
        .join("")}
    </div>

    <article class="card season-hero-card">
      <span class="pillar-kicker">Síntesis elemental · ${escapeHtml(es.elements.join(" + "))}</span>
      <h3>${escapeHtml(es.title)}</h3>
      <p>${escapeHtml(es.summary)}</p>
      <div class="sky-hero-grid" style="margin-top:0.9rem">
        <div class="glossary-item">
          <h4>Borde de crecimiento</h4>
          <p style="font-size:0.88rem">${escapeHtml(es.growth_edge)}</p>
        </div>
        <div class="glossary-item">
          <h4>Cuidado práctico del vínculo</h4>
          <p style="font-size:0.88rem">${escapeHtml(es.care_tip)}</p>
        </div>
      </div>
      ${renderSourceChips(es.source_details)}
    </article>

    <div class="synastry-groups-grid">
      ${groupKeys
        .map((key) => {
          const grp = syn.groups[key];
          const items = grp.items || [];
          return `
            <article class="card">
              <div class="journal-item-head">
                <h3>${escapeHtml(grp.title)}</h3>
                <span class="dignity-pill">${items.length}</span>
              </div>
              <p class="muted-note" style="font-size:0.85rem">${escapeHtml(grp.subtitle)}</p>
              ${
                !items.length
                  ? `<p class="muted-note" style="margin-top:0.75rem">Sin aspectos cerrados en esta categoría dentro de los orbes estrictos.</p>`
                  : items
                      .map(
                        (a) => `
                      <div class="synastry-aspect-item">
                        <div class="journal-item-head">
                          <strong>${a.glyph_a} ${escapeHtml(a.planet_a)} ${a.glyph} ${a.glyph_b} ${escapeHtml(a.planet_b)}</strong>
                          <span class="mono">Orbe ${a.orb}°</span>
                        </div>
                        ${a.moon_approximate ? `<p style="margin-bottom:0.35rem"><span class="approx-badge">${escapeHtml(a.moon_note)}</span></p>` : ""}
                        <p style="font-size:0.88rem">${escapeHtml(a.summary)}</p>
                        <p class="pillar-reflection" style="margin-top:0.5rem"><strong>Para conversar:</strong> ${escapeHtml(a.conversation_prompt)}</p>
                      </div>
                    `
                      )
                      .join("")
              }
            </article>
          `;
        })
        .join("")}
    </div>

    <article class="card">
      <span class="pillar-kicker">Transparencia metodológica y pensamiento crítico</span>
      <p style="font-size:0.9rem">${escapeHtml(syn.epistemological_note)}</p>
      <p class="muted-note" style="margin-top:0.45rem">${escapeHtml(syn.generational_note)}</p>
      <p class="muted-note" style="margin-top:0.45rem">${escapeHtml(es.critical_note)}</p>
      ${renderSourceChips(syn.sources)}
    </article>
  `;

  wrap.scrollIntoView({ behavior: "smooth", block: "start" });
}

function initSynastryControls() {
  ["a", "b"].forEach((side) => {
    const chk = document.getElementById(`syn-${side}-unknown`);
    const timeEl = document.getElementById(`syn-${side}-hora`);
    chk.addEventListener("change", () => {
      timeEl.disabled = chk.checked;
    });
    const cityEl = document.getElementById(`syn-${side}-ciudad`);
    cityEl.addEventListener("input", () => {
      document.getElementById(`syn-${side}-lat`).value = "";
      document.getElementById(`syn-${side}-lon`).value = "";
      document.getElementById(`syn-${side}-tz`).value = "";
      const st = document.getElementById(`syn-${side}-geocode-status`);
      if (st) st.textContent = "";
    });
    cityEl.addEventListener("change", () =>
      syncCityCoordinates(`syn-${side}-ciudad`, `syn-${side}-lat`, `syn-${side}-lon`, `syn-${side}-tz`)
    );
    cityEl.addEventListener("blur", () =>
      syncCityCoordinates(`syn-${side}-ciudad`, `syn-${side}-lat`, `syn-${side}-lon`, `syn-${side}-tz`)
    );
    document.getElementById(`syn-${side}-profile`).addEventListener("change", (e) => {
      const prof = state.profiles.find((p) => String(p.id) === e.target.value);
      if (prof) fillSynastryPerson(side, prof);
    });
    document.getElementById(`btn-geocode-syn-${side}`)?.addEventListener("click", () =>
      geocodeCityIntoInputs({
        cityId: `syn-${side}-ciudad`,
        latId: `syn-${side}-lat`,
        lonId: `syn-${side}-lon`,
        tzId: `syn-${side}-tz`,
        statusId: `syn-${side}-geocode-status`,
        btnId: `btn-geocode-syn-${side}`,
      })
    );
  });

  document.getElementById("synastry-form").addEventListener("submit", (e) => {
    e.preventDefault();
    calculateSynastryFromForm();
  });

  document.getElementById("btn-synastry-example").addEventListener("click", () => {
    fillSynastryPerson("a", {
      nombre: "Elena (Ejemplo)",
      fecha: "1990-06-15",
      hora: "10:30",
      hora_desconocida: false,
      ciudad: "Madrid, España",
      lat: 40.4168,
      lon: -3.7038,
      timezone: "Europe/Madrid",
    });
    fillSynastryPerson("b", {
      nombre: "Mateo (Ejemplo)",
      fecha: "1992-11-08",
      hora: "18:45",
      hora_desconocida: false,
      ciudad: "Buenos Aires, Argentina",
      lat: -34.6037,
      lon: -58.3816,
      timezone: "America/Argentina/Buenos_Aires",
    });
    calculateSynastryFromForm();
  });
}

// =========================================================================
// View 5: Multi-School Comparison (Vedic Jyotish + Chinese BaZi)
// =========================================================================
function renderSchoolsComparison(data) {
  const container = document.getElementById("schools-content");
  if (!data || !data.escuelas) return;
  const { vedica, china_bazi } = data.escuelas;
  const natal = data.carta_natal;

  const wuxingBars = Object.entries(china_bazi.wuxing)
    .map(
      ([elName, info]) => `
      <div class="bar-row">
        <div class="bar-label"><strong>${escapeHtml(elName)}</strong><span class="mono">${info.count} (${info.pct}%)</span></div>
        <div class="bar-track"><div class="bar-fill" style="width:${info.pct}%"></div></div>
        <small class="muted-note">${escapeHtml(info.description)}</small>
      </div>
    `
    )
    .join("");

  const profileName = String(state.activeProfile?.nombre || data.tarot_personal?.person_name || "").trim();

  container.innerHTML = `
    <div class="meta-strip">
      <div class="meta-items">
        ${profileName ? `<span><strong>Comparación para:</strong> ${escapeHtml(profileName)}</span>` : ""}
        <span><strong>Mismo nacimiento comparado:</strong> ${escapeHtml(natal.meta.date)} ${natal.meta.time_unknown ? "(hora s/d)" : escapeHtml(natal.meta.time)} · ${escapeHtml(natal.meta.city)}</span>
        <span><strong>Sol Tropical Occidental:</strong> ${escapeHtml(natal.big_three.sun.position)}</span>
      </div>
    </div>

    <div class="schools-grid">
      <article class="card">
        <span class="pillar-kicker">Tradición India · Zodíaco Sidéreo</span>
        <h3>${escapeHtml(vedica.school)}</h3>
        <p class="muted-note">${escapeHtml(vedica.why_different)}</p>

        <div class="inspector-block">
          <h4>Posiciones Sidéreas (Ayanamsa ${escapeHtml(vedica.ayanamsa_name)}: ${vedica.ayanamsa_deg}°)</h4>
          <p><strong>Luna Sidérea (Chandra Rashi — central en Jyotish):</strong> <span class="mono">${escapeHtml(vedica.moon_rashi.formatted)}</span> · ${escapeHtml(vedica.moon_rashi.rashi_sanskrit)}</p>
          <p><strong>Sol Sidéreo (Surya Rashi):</strong> <span class="mono">${escapeHtml(vedica.sun_rashi.formatted)}</span> · ${escapeHtml(vedica.sun_rashi.rashi_sanskrit)}</p>
          <p><strong>Ascendente Sidéreo (Lagna):</strong> ${
            vedica.lagna_ascendant
              ? `<span class="mono">${escapeHtml(vedica.lagna_ascendant.formatted)}</span> · ${escapeHtml(vedica.lagna_ascendant.rashi_sanskrit)}`
              : "No calculado (requiere hora exacta)"
          }</p>
        </div>

        <div class="inspector-block">
          <h4>Tu Nakshatra Lunar (Mansión #${vedica.nakshatra.number} · Pada ${vedica.nakshatra.pada})</h4>
          <p><strong>${escapeHtml(vedica.nakshatra.name)}</strong> · Regente: ${escapeHtml(vedica.nakshatra.ruler)} · Símbolo: ${escapeHtml(vedica.nakshatra.symbol)}</p>
          <p>${escapeHtml(vedica.nakshatra.theme)}</p>
        </div>

        ${renderSourceChips(vedica.sources)}
      </article>

      <article class="card">
        <span class="pillar-kicker">Tradición China · Calendario Solar Jieqi</span>
        <h3>${escapeHtml(china_bazi.school)}</h3>
        <p class="muted-note">${escapeHtml(china_bazi.why_different)}</p>

        <div class="inspector-block">
          <h4>Tu Maestro del Día (Núcleo personal BaZi)</h4>
          <p>${escapeHtml(china_bazi.day_master.summary)}</p>
        </div>

        <div class="bazi-pillars">
          ${china_bazi.pillars
            .map(
              (p) => `
            <div class="bazi-pillar">
              <small class="muted-note">${escapeHtml(p.label)}</small>
              <div class="bazi-hanzi" lang="zh">${escapeHtml(p.chinese)}</div>
              <div class="mono" style="font-size:0.78rem">${escapeHtml(p.pinyin)}</div>
              <strong style="font-size:0.86rem;display:block;margin-top:0.2rem">${escapeHtml(p.title)}</strong>
            </div>
          `
            )
            .join("")}
        </div>
        ${china_bazi.hour_omitted ? `<p class="muted-note">El Pilar de la Hora se omitió porque no se indicó hora exacta de nacimiento.</p>` : ""}

        <details style="margin-top:0.85rem">
          <summary><strong>Equilibrio de los Cinco Movimientos (Wu Xing)</strong></summary>
          <div style="margin-top:0.75rem">${wuxingBars}</div>
        </details>

        ${renderSourceChips(china_bazi.sources)}
      </article>
    </div>
  `;
}

// =========================================================================
// View 6: Reflective Tarot & 22 Major Arcana Illustrated Gallery
// =========================================================================
function renderTarotArtwork(card, isReversed = false) {
  const alt = `${card.roman} ${card.name} — ${card.archetype}${isReversed ? " (Invertida)" : ""}`;
  return `
    <div class="tarot-art-frame">
      <img
        src="${escapeHtml(card.image_url)}"
        alt="${escapeHtml(alt)}"
        class="tarot-art-img ${isReversed ? "is-reversed" : ""}"
        loading="lazy"
        decoding="async"
        width="480"
        height="720"
      >
    </div>
    ${card.artwork_source ? `<p class="tarot-art-credit">Ilustración: ${escapeHtml(card.artwork_source)}</p>` : ""}
  `;
}

function renderTarotPersonalBanner() {
  const banner = document.getElementById("tarot-personal-banner");
  if (!banner) return;

  const tp = state.currentData?.tarot_personal;
  if (!tp) {
    banner.innerHTML = `
      <div class="tarot-personal-invite">
        <div>
          <span class="pillar-kicker">Tarot conectado a tu carta natal</span>
          <h3 id="tarot-personal-heading">Tu Mapa de Arcanos Personales</h3>
          <p class="muted-note" style="margin-bottom:0">
            Introduce tu nombre y fecha en <strong>Mi Carta</strong> para ver tus Arcanos Natales y cruzar tus tiradas con tus tránsitos de hoy.
          </p>
        </div>
        <button type="button" class="btn btn-primary btn-sm" data-jump-view="carta">Ir a Mi Carta</button>
      </div>
    `;
    return;
  }

  const personalItems = [];
  if (tp.birth_arcana?.card) {
    personalItems.push({
      role: tp.birth_arcana.role,
      formula: tp.birth_arcana.formula,
      note: tp.birth_arcana.card.archetype,
      card: tp.birth_arcana.card,
    });
  }
  if (tp.year_arcana?.card) {
    personalItems.push({
      role: tp.year_arcana.role,
      formula: tp.year_arcana.formula,
      note: tp.year_arcana.card.archetype,
      card: tp.year_arcana.card,
    });
  }
  for (const b3 of tp.big_three_arcana || []) {
    if (b3?.card) {
      personalItems.push({
        role: b3.role,
        formula: null,
        note: b3.basis || b3.card.archetype,
        card: b3.card,
      });
    }
  }

  const label = tp.person_name || getActiveProfileLabel();

  banner.innerHTML = `
    <div class="tarot-personal-head">
      <div>
        <span class="pillar-kicker">Tarot conectado a tu carta · ${escapeHtml(tp.birth_date)}</span>
        <h3 id="tarot-personal-heading">Tu Mapa de Arcanos Personales${label ? ` · ${escapeHtml(label)}` : ""}</h3>
      </div>
      <span class="dignity-pill">Año personal ${escapeHtml(tp.current_year)}</span>
    </div>
    <div class="tarot-personal-grid">
      ${personalItems
        .map(
          (item, idx) => `
        <article class="tarot-personal-card">
          <span class="pillar-kicker">${escapeHtml(item.role)}</span>
          <div class="tarot-personal-card-top">
            <img
              src="${escapeHtml(item.card.image_url)}"
              alt="${escapeHtml(`${item.card.roman} ${item.card.name}`)}"
              class="tarot-personal-thumb"
              loading="lazy"
              decoding="async"
              width="56"
              height="84"
            >
            <div class="tarot-personal-meta">
              <h4><span class="mono">${escapeHtml(item.card.roman)}</span> · ${escapeHtml(item.card.name)}</h4>
              <p class="muted-note" style="font-size:0.79rem;margin:0">${escapeHtml(item.note)}</p>
            </div>
          </div>
          ${item.formula ? `<div class="tarot-personal-formula mono">${escapeHtml(item.formula)}</div>` : ""}
          <div style="margin-top:auto">
            <button type="button" class="btn btn-ghost btn-sm" data-personal-arcana-idx="${idx}">Ver ficha</button>
          </div>
        </article>
      `
        )
        .join("")}
    </div>
    <p class="muted-note" style="font-size:0.8rem">${escapeHtml(tp.transparency_note)}</p>
    ${renderSourceChips(tp.sources)}
  `;

  banner.querySelectorAll("[data-personal-arcana-idx]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const entry = personalItems[Number(btn.dataset.personalArcanaIdx)];
      if (entry?.card) openTarotDetailDialog(entry.card);
    });
  });
}

async function drawTarotCards() {
  const count = document.querySelector('input[name="tarot-count"]:checked')?.value || "3";
  const invertidas = document.getElementById("tarot-reversed").checked;
  const useProfile = document.getElementById("tarot-use-profile")?.checked ?? true;
  const intencion = (document.getElementById("tarot-intention")?.value || "").trim();
  const wrap = document.getElementById("tarot-results");
  wrap.innerHTML = `<p class="muted-note" style="margin-top:1rem">Barajando los 22 Arcanos Mayores…</p>`;

  try {
    let res;
    if (state.activeProfile && useProfile) {
      res = await api("/api/tarot/personal", {
        method: "POST",
        body: JSON.stringify({
          cantidad: Number(count),
          invertidas,
          intencion,
          nombre: state.activeProfile.nombre || "",
          fecha: state.activeProfile.fecha,
          hora: state.activeProfile.hora_desconocida ? null : state.activeProfile.hora || "12:00",
          hora_desconocida: Boolean(state.activeProfile.hora_desconocida),
          ciudad: state.activeProfile.ciudad || "",
          lat: state.activeProfile.lat ?? null,
          lon: state.activeProfile.lon ?? null,
          timezone: state.activeProfile.timezone || null,
          sistema_casas: state.activeProfile.sistema_casas || "whole_sign",
        }),
      });
    } else {
      res = await api(`/api/tarot/${count}?invertidas=${invertidas}`);
      if (intencion) {
        res.intention = intencion;
      }
    }

    const headerHtml =
      res.greeting || res.intention || res.methodology_note
        ? `
      <div class="tarot-spread-header">
        ${res.greeting ? `<h3>${escapeHtml(res.greeting)}</h3>` : ""}
        ${res.intention ? `<p class="tarot-intention-quote"><strong>Tu pregunta / intención:</strong> «${escapeHtml(res.intention)}»</p>` : ""}
        ${res.methodology_note ? `<p class="muted-note" style="font-size:0.84rem;margin-bottom:0">${escapeHtml(res.methodology_note)}</p>` : ""}
      </div>
    `
        : "";

    wrap.innerHTML = `
      ${headerHtml}
      <p class="muted-note" style="margin-top:0.85rem">${escapeHtml(res.approach_note)}</p>
      <div class="tarot-cards-grid">
        ${res.cards
          .map(
            (c, idx) => `
          <article class="tarot-card">
            <div class="journal-item-head">
              <span class="pillar-kicker">${escapeHtml(c.position)}</span>
              <span class="${c.is_reversed ? "retro-pill" : "dignity-pill"}">${escapeHtml(c.orientation)}</span>
            </div>
            ${
              c.personal_badges && c.personal_badges.length
                ? `<div class="tarot-personal-badges">
                    ${c.personal_badges.map((b) => `<span class="personal-match-badge">${escapeHtml(b)}</span>`).join("")}
                  </div>`
                : ""
            }
            ${renderTarotArtwork(c, Boolean(c.is_reversed))}
            <div style="display:flex;align-items:baseline;gap:0.65rem;margin:0.2rem 0 0.45rem">
              <span class="tarot-roman">${escapeHtml(c.roman)}</span>
              <h3>${escapeHtml(c.name)}</h3>
            </div>
            <p class="muted-note"><strong>Arquetipo:</strong> ${escapeHtml(c.archetype)} · <em>Vínculo clásico: ${escapeHtml(c.astro_link)}</em></p>
            <p style="margin-top:0.55rem">${escapeHtml(c.reading)}</p>
            ${
              c.personal_connections && c.personal_connections.length
                ? `<div class="tarot-personal-connections">
                    <h4>Cómo dialoga con tu carta</h4>
                    <ul>
                      ${c.personal_connections.map((conn) => `<li>${escapeHtml(conn)}</li>`).join("")}
                    </ul>
                  </div>`
                : ""
            }
            ${
              c.extended_meaning
                ? `<div class="extended-box"><h4>Lectura ampliada</h4><p>${escapeHtml(c.extended_meaning)}</p></div>`
                : ""
            }
            ${
              c.light_and_shadow
                ? `<div class="light-shadow-grid">
                    <div class="ls-box ls-light"><strong>Luz:</strong> ${escapeHtml(c.light_and_shadow.light)}</div>
                    <div class="ls-box ls-shadow"><strong>Sombra:</strong> ${escapeHtml(c.light_and_shadow.shadow)}</div>
                  </div>`
                : ""
            }
            <p class="muted-note" style="font-size:0.84rem"><strong>Iconografía:</strong> ${escapeHtml(c.imagery)}</p>
            <p class="pillar-reflection"><strong>Pregunta reflexiva:</strong> ${escapeHtml(c.question)}</p>
            <div style="margin-top:0.75rem">
              <button type="button" class="btn btn-ghost btn-sm" data-log-tarot="${idx}">Guardar en mi Diario →</button>
            </div>
            ${renderSourceChips(c.source_details || res.sources)}
          </article>
        `
          )
          .join("")}
      </div>
      ${renderSourceChips(res.sources)}
    `;

    wrap.querySelectorAll("[data-log-tarot]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const c = res.cards[Number(btn.dataset.logTarot)];
        if (!c) return;
        const profLabel = getActiveProfileLabel();
        const whoPart = profLabel ? ` (${profLabel})` : "";
        const intentPart = res.intention ? `Intención: «${res.intention}». ` : "";
        prefillJournal({
          escuela: "tarot",
          evento: `Tarot${whoPart} · ${c.roman} ${c.name} (${c.orientation}) — ${c.position}`,
          enunciado: `${intentPart}Reflexión inspirada por ${c.name}: ${c.question}`,
        });
      });
    });
    announce(`Tirada de tarot lista: ${res.cards.map((c) => c.name).join(", ")}.`);
  } catch (err) {
    wrap.innerHTML = `<div class="alert-banner" role="alert">${escapeHtml(err.message)}</div>`;
  }
}

async function loadTarotGallery() {
  const wrap = document.getElementById("tarot-gallery-content");
  if (!wrap) return;
  try {
    const data = await api("/api/tarot/galeria");
    state.tarotGallery = data;
    renderTarotGallery(data);
  } catch (err) {
    wrap.innerHTML = `<div class="alert-banner" role="alert">No se pudo cargar la galería de Arcanos: ${escapeHtml(err.message)}</div>`;
  }
}

function renderTarotGallery(data) {
  const wrap = document.getElementById("tarot-gallery-content");
  if (!wrap) return;
  const cards = data.cartas || [];
  wrap.innerHTML = `
    <p class="muted-note">${escapeHtml(data.approach_note)} Pulsa cualquier arcano para abrir su ficha completa (al derecho, invertida, luz/sombra y citas).</p>
    <div class="tarot-gallery-grid">
      ${cards
        .map(
          (c, idx) => `
        <button type="button" class="tarot-gallery-tile" data-gallery-idx="${idx}">
          ${renderTarotArtwork(c, false)}
          <div style="display:flex;align-items:baseline;gap:0.45rem">
            <span class="tarot-roman" style="font-size:1.1rem">${escapeHtml(c.roman)}</span>
            <strong style="font-size:0.95rem">${escapeHtml(c.name)}</strong>
          </div>
          <span class="muted-note" style="font-size:0.78rem">${escapeHtml(c.archetype)}</span>
        </button>
      `
        )
        .join("")}
    </div>
    ${renderSourceChips(data.sources)}
  `;

  wrap.querySelectorAll("[data-gallery-idx]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = cards[Number(btn.dataset.galleryIdx)];
      if (card) openTarotDetailDialog(card);
    });
  });
}

function openTarotDetailDialog(card) {
  const dialog = document.getElementById("tarot-dialog");
  const body = document.getElementById("tarot-dialog-body");
  if (!dialog || !body) return;
  body.innerHTML = `
    <div class="dialog-head">
      <span class="pillar-kicker">Arcano Mayor ${escapeHtml(card.roman)} · Vínculo clásico: ${escapeHtml(card.astro_link)}</span>
      <button type="button" class="icon-btn" id="tarot-dialog-close" aria-label="Cerrar ficha de arcano">✕</button>
    </div>
    <h2 id="tarot-dialog-title">${escapeHtml(card.roman)} · ${escapeHtml(card.name)}</h2>
    <div class="tarot-dialog-layout" style="margin-top:0.85rem">
      <div>${renderTarotArtwork(card, false)}</div>
      <div>
        <p class="muted-note"><strong>Arquetipo:</strong> ${escapeHtml(card.archetype)}</p>
        <p style="margin-top:0.5rem"><strong>Al derecho:</strong> ${escapeHtml(card.upright)}</p>
        <p><strong>Invertida (matiz interior):</strong> ${escapeHtml(card.reversed)}</p>
        ${
          card.extended_meaning
            ? `<div class="extended-box"><h4>Lectura ampliada</h4><p>${escapeHtml(card.extended_meaning)}</p></div>`
            : ""
        }
        ${
          card.light_and_shadow
            ? `<div class="light-shadow-grid">
                <div class="ls-box ls-light"><strong>Luz:</strong> ${escapeHtml(card.light_and_shadow.light)}</div>
                <div class="ls-box ls-shadow"><strong>Sombra:</strong> ${escapeHtml(card.light_and_shadow.shadow)}</div>
              </div>`
            : ""
        }
        <p class="muted-note" style="font-size:0.84rem"><strong>Iconografía:</strong> ${escapeHtml(card.imagery)}</p>
        <p class="pillar-reflection"><strong>Pregunta reflexiva:</strong> ${escapeHtml(card.question)}</p>
        ${renderSourceChips(card.source_details)}
      </div>
    </div>
    <div class="dialog-footer">
      <button type="button" class="btn btn-secondary btn-sm" id="tarot-dialog-journal">Guardar reflexión en mi Diario →</button>
      <form method="dialog"><button type="submit" class="btn btn-primary btn-sm">Cerrar</button></form>
    </div>
  `;
  document.getElementById("tarot-dialog-close")?.addEventListener("click", () => dialog.close());
  document.getElementById("tarot-dialog-journal")?.addEventListener("click", () => {
    dialog.close();
    prefillJournal({
      escuela: "tarot",
      evento: `Tarot · ${card.roman} ${card.name} (Galería de Arcanos)`,
      enunciado: `Reflexión inspirada por ${card.name}: ${card.question}`,
    });
  });
  dialog.showModal();
}

function initTarotControls() {
  const buttons = Array.from(document.querySelectorAll(".tarot-tab-btn"));
  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      state.tarotTab = btn.dataset.tarotTab;
      buttons.forEach((b) => b.setAttribute("aria-selected", String(b.dataset.tarotTab === state.tarotTab)));
      document.getElementById("tarot-panel-draw").hidden = state.tarotTab !== "draw";
      document.getElementById("tarot-panel-gallery").hidden = state.tarotTab !== "gallery";
      if (state.tarotTab === "gallery" && !state.tarotGallery) {
        loadTarotGallery();
      }
    });
  });
}

// =========================================================================
// View 7: Private Browser Journal & Random-Control Auditor
// =========================================================================
function prefillJournal({ escuela, evento, enunciado }) {
  switchView("diario");
  document.getElementById("j-escuela").value = escuela || "occidental";
  document.getElementById("j-evento").value = evento || "";
  document.getElementById("j-enunciado").value = enunciado || "";
  document.getElementById("j-enunciado").focus();
}

function loadJournalFromStorage() {
  state.journal = readStorageArray(STORAGE_KEYS.journal);
}

function computeLocalAuditStats(records) {
  const buckets = {
    astrolab: { total: 0, verificadas: 0, aciertos: 0, scoreSum: 0, scoreCount: 0 },
    control_azar: { total: 0, verificadas: 0, aciertos: 0, scoreSum: 0, scoreCount: 0 },
  };
  for (const r of records) {
    const key = r.escuela === "control_azar" ? "control_azar" : "astrolab";
    const b = buckets[key];
    b.total += 1;
    if (r.resultado_verificado !== null && r.resultado_verificado !== undefined) {
      b.verificadas += 1;
      if (Number(r.resultado_verificado) === 1) b.aciertos += 1;
    }
    if (typeof r.puntaje_usuario === "number" && r.puntaje_usuario >= 1 && r.puntaje_usuario <= 5) {
      b.scoreSum += r.puntaje_usuario;
      b.scoreCount += 1;
    }
  }
  const formatBucket = (b) => ({
    total: b.total,
    verificadas: b.verificadas,
    aciertos: b.aciertos,
    tasa_acierto_pct: b.verificadas > 0 ? Math.round((b.aciertos / b.verificadas) * 1000) / 10 : null,
    puntaje_promedio: b.scoreCount > 0 ? Math.round((b.scoreSum / b.scoreCount) * 100) / 100 : null,
  });
  return {
    astrolab: formatBucket(buckets.astrolab),
    control_azar: formatBucket(buckets.control_azar),
  };
}

function renderJournalView() {
  const stats = computeLocalAuditStats(state.journal);
  renderAuditStats(stats);
  renderJournalList(state.journal);
}

function renderAuditStats(stats) {
  const a = stats.astrolab;
  const c = stats.control_azar;
  document.getElementById("audit-stats-grid").innerHTML = `
    <article class="stat-card">
      <span class="pillar-kicker">Tus registros astrológicos / tarot</span>
      <div class="stat-value">${a.tasa_acierto_pct !== null ? `${a.tasa_acierto_pct}%` : "Sin verificar"}</div>
      <p class="muted-note">${a.aciertos} ocurridos de ${a.verificadas} verificados (${a.total} totales)${a.puntaje_promedio ? ` · Promedio ${a.puntaje_promedio}/5` : ""}</p>
    </article>
    <article class="stat-card">
      <span class="pillar-kicker">Grupo de control aleatorio</span>
      <div class="stat-value">${c.tasa_acierto_pct !== null ? `${c.tasa_acierto_pct}%` : "Sin verificar"}</div>
      <p class="muted-note">${c.aciertos} ocurridos de ${c.verificadas} verificados (${c.total} totales)${c.puntaje_promedio ? ` · Promedio ${c.puntaje_promedio}/5` : ""}</p>
    </article>
    <article class="stat-card">
      <span class="pillar-kicker">Por qué incluimos un control</span>
      <p class="muted-note" style="margin-top:0.35rem">Si tus notas astrológicas y las frases aleatorias puntúan igual, el efecto Barnum/Forer podría estar influyendo. La honestidad hace la herramienta realmente útil.</p>
      <div class="sources-row"><button type="button" class="cite-chip" data-source-id="EPIST-FORER">Forer (1949) &amp; Carlson (1985)</button></div>
    </article>
  `;
}

function renderJournalList(rows) {
  const listEl = document.getElementById("journal-list");
  if (!rows.length) {
    listEl.innerHTML = `<p class="muted-note">Tu diario está vacío en este navegador. Puedes añadir una nota aquí o pulsar <strong>Anotar en mi Diario</strong> desde tus Tránsitos o Tarot.</p>`;
    return;
  }

  listEl.innerHTML = rows
    .map((r) => {
      const isControl = r.escuela === "control_azar";
      const statusBadge =
        r.resultado_verificado === null || r.resultado_verificado === undefined
          ? `<span class="dignity-pill">Pendiente de revisar</span>`
          : Number(r.resultado_verificado) === 1
          ? `<span class="epist-badge epist-tradicion_psicologica">✓ Sí ocurrió${r.puntaje_usuario ? ` (${r.puntaje_usuario}/5)` : ""}</span>`
          : `<span class="epist-badge epist-tradicion_vedica">✕ No ocurrió${r.puntaje_usuario ? ` (${r.puntaje_usuario}/5)` : ""}</span>`;
      const currentScore = r.puntaje_usuario || 4;
      const safeId = escapeHtml(r.id);

      return `
        <article class="journal-item ${isControl ? "is-control" : ""}" data-journal-item="${safeId}">
          <div class="journal-item-head">
            <span><strong>${isControl ? "Control aleatorio" : escapeHtml(r.escuela)}</strong> · ${escapeHtml(r.categoria)} · Ventana ${escapeHtml(r.ventana_inicio)} → ${escapeHtml(r.ventana_fin)}</span>
            ${statusBadge}
          </div>
          ${r.evento_astronomico ? `<p class="muted-note" style="font-size:0.82rem;margin-bottom:0.3rem">${escapeHtml(r.evento_astronomico)}</p>` : ""}
          <p>${escapeHtml(r.enunciado_es)}</p>
          ${r.notas_verificacion ? `<p class="muted-note" style="font-size:0.84rem"><strong>Tu observación:</strong> ${escapeHtml(r.notas_verificacion)}</p>` : ""}

          <div class="journal-verify-controls">
            <label class="visually-hidden" for="score-${safeId}">Puntaje de precisión (1 a 5)</label>
            <select id="score-${safeId}" class="j-score-select" aria-label="Puntaje de precisión de 1 a 5">
              <option value="5" ${currentScore === 5 ? "selected" : ""}>5/5 Muy preciso</option>
              <option value="4" ${currentScore === 4 ? "selected" : ""}>4/5 Bastante claro</option>
              <option value="3" ${currentScore === 3 ? "selected" : ""}>3/5 Parcial / ambiguo</option>
              <option value="2" ${currentScore === 2 ? "selected" : ""}>2/5 Poco preciso</option>
              <option value="1" ${currentScore === 1 ? "selected" : ""}>1/5 Nada preciso</option>
            </select>
            <label class="visually-hidden" for="note-${safeId}">Nota de verificación</label>
            <input
              type="text"
              id="note-${safeId}"
              class="j-note-input"
              maxlength="400"
              value="${escapeHtml(r.notas_verificacion || "")}"
              placeholder="Añade qué ocurrió en la realidad (opcional)…"
            >
          </div>

          <div class="journal-verify-row">
            <button type="button" class="btn btn-secondary btn-sm" data-verify-id="${safeId}" data-verify-val="1">✓ Sí ocurrió</button>
            <button type="button" class="btn btn-secondary btn-sm" data-verify-id="${safeId}" data-verify-val="0">✕ No ocurrió</button>
            <button type="button" class="btn btn-ghost btn-sm" data-del-journal="${safeId}" aria-label="Eliminar registro">Eliminar</button>
          </div>
        </article>
      `;
    })
    .join("");

  listEl.querySelectorAll("[data-verify-id]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.dataset.verifyId;
      const val = Number(btn.dataset.verifyVal);
      const itemEl = btn.closest("[data-journal-item]");
      const score = Number(itemEl?.querySelector(".j-score-select")?.value || (val === 1 ? 4 : 2));
      const note = itemEl?.querySelector(".j-note-input")?.value.trim() || null;

      const idx = state.journal.findIndex((r) => String(r.id) === String(id));
      if (idx === -1) return;
      state.journal[idx] = {
        ...state.journal[idx],
        resultado_verificado: val,
        puntaje_usuario: Math.max(1, Math.min(5, score)),
        notas_verificacion: note,
      };
      writeStorageArray(STORAGE_KEYS.journal, state.journal);
      announce("Registro verificado y estadísticas actualizadas.");
      renderJournalView();
    });
  });

  listEl.querySelectorAll("[data-del-journal]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.dataset.delJournal;
      state.journal = state.journal.filter((r) => String(r.id) !== String(id));
      writeStorageArray(STORAGE_KEYS.journal, state.journal);
      announce("Registro eliminado del diario.");
      renderJournalView();
    });
  });
}

// =========================================================================
// View 7: Retrograde Motion Orbital Simulator + Rich Glossary (22 entries)
// =========================================================================
const retroSim = {
  mode: "outer", // 'outer' (Marte/Júpiter) | 'inner' (Mercurio)
  playing: !window.matchMedia("(prefers-reduced-motion: reduce)").matches,
  visible: false,
  t: -2.15,
  tMin: -2.15,
  tMax: 2.15,
  lastTs: 0,
  rafId: null,
  prevAlpha: null,
  trail: [],
};

function resetRetroSimulator() {
  retroSim.t = retroSim.tMin;
  retroSim.prevAlpha = null;
  retroSim.trail = [];
  retroSim.lastTs = 0;
  const trailGroup = document.getElementById("sim-trail-group");
  if (trailGroup) trailGroup.innerHTML = "";
  updateRetroSimulatorFrame(0);
}

function setRetroSimulatorVisible(isVisible) {
  retroSim.visible = isVisible;
  if (isVisible) {
    if (!retroSim.trail.length) updateRetroSimulatorFrame(0);
    if (retroSim.playing && !retroSim.rafId) {
      retroSim.lastTs = 0;
      retroSim.rafId = requestAnimationFrame(stepRetroSimulator);
    }
  } else if (retroSim.rafId) {
    cancelAnimationFrame(retroSim.rafId);
    retroSim.rafId = null;
  }
}

function stepRetroSimulator(ts) {
  if (!retroSim.visible || !retroSim.playing) {
    retroSim.rafId = null;
    return;
  }
  if (!retroSim.lastTs) retroSim.lastTs = ts;
  const dt = Math.min(0.05, (ts - retroSim.lastTs) / 1000);
  retroSim.lastTs = ts;
  updateRetroSimulatorFrame(dt);
  retroSim.rafId = requestAnimationFrame(stepRetroSimulator);
}

function updateRetroSimulatorFrame(dt) {
  const svg = document.getElementById("retro-sim-svg");
  if (!svg) return;

  const cx = 205;
  const cy = 158;
  const speed = 0.58;
  retroSim.t += dt * speed;
  if (retroSim.t > retroSim.tMax) {
    retroSim.t = retroSim.tMin;
    retroSim.prevAlpha = null;
    retroSim.trail = [];
  }
  const t = retroSim.t;

  let rE;
  let rP;
  let xE;
  let yE;
  let xP;
  let yP;
  let planetName;

  if (retroSim.mode === "outer") {
    rE = 74;
    rP = 126;
    const thE = 0.95 * t;
    const thP = 0.44 * t;
    xE = cx + rE * Math.cos(thE);
    yE = cy - rE * Math.sin(thE);
    xP = cx + rP * Math.cos(thP);
    yP = cy - rP * Math.sin(thP);
    planetName = "Marte / Júpiter";
  } else {
    rE = 122;
    rP = 54;
    const thE = Math.PI + 0.42 * t;
    const thP = Math.PI + 1.48 * t;
    xE = cx + rE * Math.cos(thE);
    yE = cy - rE * Math.sin(thE);
    xP = cx + rP * Math.cos(thP);
    yP = cy - rP * Math.sin(thP);
    planetName = "Mercurio";
  }

  // Update orbit circles for visual clarity
  const orbitOuter = document.getElementById("sim-orbit-outer");
  const orbitInner = document.getElementById("sim-orbit-inner");
  if (orbitOuter && orbitInner) {
    orbitOuter.setAttribute("r", String(Math.max(rE, rP)));
    orbitInner.setAttribute("r", String(Math.min(rE, rP)));
  }

  // Geocentric apparent direction angle (math y-up)
  const dx = xP - xE;
  const dyMath = -(yP - yE);
  const alpha = Math.atan2(dyMath, dx);
  const isRetro = retroSim.prevAlpha !== null ? alpha < retroSim.prevAlpha - 1e-4 : false;
  retroSim.prevAlpha = alpha;

  // Map apparent longitude vertically onto the right zodiacal panel (x = 496..644, y = 76..266)
  const progress = (t - retroSim.tMin) / (retroSim.tMax - retroSim.tMin);
  const projX = 496 + progress * 144;
  const projY = Math.max(76, Math.min(266, 171 - alpha * 78));

  // Position Earth, Planet, labels, sightline & projected dot
  document.getElementById("sim-earth-dot")?.setAttribute("cx", xE.toFixed(1));
  document.getElementById("sim-earth-dot")?.setAttribute("cy", yE.toFixed(1));
  const eLbl = document.getElementById("sim-earth-label");
  if (eLbl) {
    eLbl.setAttribute("x", xE.toFixed(1));
    eLbl.setAttribute("y", (yE - 13).toFixed(1));
  }

  document.getElementById("sim-planet-dot")?.setAttribute("cx", xP.toFixed(1));
  document.getElementById("sim-planet-dot")?.setAttribute("cy", yP.toFixed(1));
  const pLbl = document.getElementById("sim-planet-label");
  if (pLbl) {
    pLbl.setAttribute("x", xP.toFixed(1));
    pLbl.setAttribute("y", (yP - 13).toFixed(1));
    pLbl.textContent = planetName;
  }

  const sight = document.getElementById("sim-sightline");
  if (sight) {
    sight.setAttribute("x1", xE.toFixed(1));
    sight.setAttribute("y1", yE.toFixed(1));
    sight.setAttribute("x2", "484");
    sight.setAttribute("y2", projY.toFixed(1));
    sight.setAttribute("stroke", isRetro ? "var(--accent-terracotta)" : "var(--accent-brass)");
  }

  const pDot = document.getElementById("sim-proj-dot");
  if (pDot) {
    pDot.setAttribute("cx", projX.toFixed(1));
    pDot.setAttribute("cy", projY.toFixed(1));
    pDot.setAttribute("fill", isRetro ? "var(--accent-terracotta)" : "var(--accent-sage)");
  }

  // Record & render apparent loop trail
  if (!retroSim.trail.length || Math.hypot(projX - retroSim.trail[retroSim.trail.length - 1].x, projY - retroSim.trail[retroSim.trail.length - 1].y) >= 2.2) {
    retroSim.trail.push({ x: projX, y: projY, retro: isRetro });
    const trailGroup = document.getElementById("sim-trail-group");
    if (trailGroup && retroSim.trail.length >= 2) {
      const prev = retroSim.trail[retroSim.trail.length - 2];
      const curr = retroSim.trail[retroSim.trail.length - 1];
      const seg = document.createElementNS("http://www.w3.org/2000/svg", "line");
      seg.setAttribute("x1", prev.x.toFixed(1));
      seg.setAttribute("y1", prev.y.toFixed(1));
      seg.setAttribute("x2", curr.x.toFixed(1));
      seg.setAttribute("y2", curr.y.toFixed(1));
      seg.setAttribute("stroke", curr.retro ? "var(--accent-terracotta)" : "var(--accent-sage)");
      seg.setAttribute("stroke-width", curr.retro ? "3.2" : "2.2");
      seg.setAttribute("stroke-linecap", "round");
      trailGroup.appendChild(seg);
    }
  }

  // Status badge & caption
  const badge = document.getElementById("sim-phase-badge");
  const cap = document.getElementById("sim-phase-caption");
  if (badge && cap) {
    if (isRetro) {
      badge.className = "retro-pill";
      badge.textContent = "℞ Retrogradación aparente ←";
      cap.textContent =
        retroSim.mode === "outer"
          ? "La Tierra está adelantando al planeta exterior por el carril interior: su proyección parece retroceder."
          : "Mercurio está adelantando a la Tierra por su órbita interior: visto desde aquí parece invertir el sentido.";
    } else {
      badge.className = "epist-badge epist-tradicion_psicologica";
      badge.textContent = "Movimiento directo →";
      cap.textContent = "Ambos planetas orbitan siempre hacia adelante alrededor del Sol; la proyección avanza con normalidad.";
    }
  }
}

function initRetrogradeSimulator() {
  const playBtn = document.getElementById("sim-play-toggle");
  const resetBtn = document.getElementById("sim-reset");
  const modeBtns = Array.from(document.querySelectorAll(".sim-mode-btn"));

  const syncPlayBtn = () => {
    if (!playBtn) return;
    playBtn.setAttribute("aria-pressed", String(retroSim.playing));
    playBtn.textContent = retroSim.playing ? "⏸ Pausar" : "▶ Reproducir";
  };
  syncPlayBtn();

  playBtn?.addEventListener("click", () => {
    retroSim.playing = !retroSim.playing;
    syncPlayBtn();
    if (retroSim.playing && retroSim.visible && !retroSim.rafId) {
      retroSim.lastTs = 0;
      retroSim.rafId = requestAnimationFrame(stepRetroSimulator);
    }
  });

  resetBtn?.addEventListener("click", () => {
    resetRetroSimulator();
  });

  modeBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      retroSim.mode = btn.dataset.simMode || "outer";
      modeBtns.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.simMode === retroSim.mode)));
      resetRetroSimulator();
    });
  });

  resetRetroSimulator();
}

async function loadGlossary() {
  try {
    const { terminos } = await api("/api/glosario");
    state.glossaryEntries = terminos;
    state.glossaryLoaded = true;
    renderGlossaryCategoryChips();
    renderGlossaryEntries();
  } catch (err) {
    console.error("Error cargando glosario:", err);
    const grid = document.getElementById("glossary-grid");
    if (grid) {
      grid.innerHTML = `<div class="alert-banner" role="alert">No se pudo cargar el glosario: ${escapeHtml(err.message)}</div>`;
    }
  }
}

function renderGlossaryCategoryChips() {
  const wrap = document.getElementById("glossary-category-chips");
  if (!wrap) return;
  const cats = Array.from(new Set(state.glossaryEntries.map((t) => t.category)));
  const items = [{ id: "all", label: `Todos (${state.glossaryEntries.length})` }, ...cats.map((c) => ({ id: c, label: c }))];
  wrap.innerHTML = items
    .map(
      (c) =>
        `<button type="button" class="filter-chip" aria-pressed="${state.glossaryCategory === c.id}" data-glossary-cat="${escapeHtml(c.id)}">${escapeHtml(c.label)}</button>`
    )
    .join("");
  wrap.querySelectorAll("[data-glossary-cat]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.glossaryCategory = btn.dataset.glossaryCat;
      renderGlossaryCategoryChips();
      renderGlossaryEntries();
    });
  });
}

function renderGlossaryVideoBlock(video, extraVideos = []) {
  if (!video || !video.youtube_id) return "";
  const extraHtml = Array.isArray(extraVideos) && extraVideos.length
    ? `<div style="margin-top:0.55rem;padding-top:0.55rem;border-top:1px dashed var(--border-subtle)">
        <span class="coords-mini-label">Video complementario</span>
        ${extraVideos
          .map(
            (ev) => `
          <div class="video-meta-row" style="margin-top:0.3rem">
            <span><strong>${escapeHtml(ev.title)}</strong>${ev.summary ? ` — <span class="muted-note">${escapeHtml(ev.summary)}</span>` : ""}</span>
            <a href="${escapeHtml(ev.url || `https://www.youtube.com/watch?v=${ev.youtube_id}`)}" target="_blank" rel="noopener noreferrer" class="cite-link">Ver en YouTube ↗</a>
          </div>
        `
          )
          .join("")}
      </div>`
    : "";

  return `
    <div class="glossary-video-box">
      <div class="video-embed-frame">
        <iframe
          src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(video.youtube_id)}"
          title="${escapeHtml(video.title || "Video educativo verificado")}"
          loading="lazy"
          referrerpolicy="strict-origin-when-cross-origin"
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
          allowfullscreen
        ></iframe>
      </div>
      <div class="video-meta-row">
        <strong>${escapeHtml(video.title)}</strong>
        <a href="${escapeHtml(video.url || `https://www.youtube.com/watch?v=${video.youtube_id}`)}" target="_blank" rel="noopener noreferrer" class="cite-link">Ver en YouTube ↗</a>
      </div>
      ${video.summary ? `<p class="muted-note" style="font-size:0.8rem;margin-top:0.25rem">${escapeHtml(video.summary)}</p>` : ""}
      ${extraHtml}
    </div>
  `;
}

function renderGlossaryEntries() {
  const grid = document.getElementById("glossary-grid");
  if (!grid) return;
  const q = state.glossaryQuery.trim().toLowerCase();
  const cat = state.glossaryCategory;

  const filtered = state.glossaryEntries.filter((t) => {
    if (cat !== "all" && t.category !== cat) return false;
    if (!q) return true;
    const hay = `${t.term} ${t.slug} ${t.category} ${t.definition} ${t.deep_explanation || ""} ${t.concrete_example || ""}`.toLowerCase();
    return hay.includes(q);
  });

  if (!filtered.length) {
    grid.innerHTML = `<p class="muted-note">No encontramos términos que coincidan con "${escapeHtml(state.glossaryQuery)}".</p>`;
    return;
  }

  grid.innerHTML = filtered
    .map(
      (t) => `
      <article class="glossary-item" id="glossary-entry-${escapeHtml(t.slug)}">
        <div class="journal-item-head" style="margin-bottom:0.15rem">
          <span class="pillar-kicker">${escapeHtml(t.category)}</span>
          ${t.video ? '<span class="epist-badge epist-hecho_astronomico">▶ Video educativo</span>' : ""}
        </div>
        <h4>${escapeHtml(t.term)}</h4>
        <p style="font-size:0.93rem"><strong>${escapeHtml(t.definition)}</strong></p>
        ${
          t.deep_explanation
            ? `<div class="glossary-deep">${formatParagraphs(t.deep_explanation)}</div>`
            : ""
        }
        ${
          t.concrete_example
            ? `<div class="example-callout"><h4>Ejemplo cotidiano</h4><p>${escapeHtml(t.concrete_example)}</p></div>`
            : ""
        }
        ${renderGlossaryVideoBlock(t.video, t.extra_videos)}
        ${renderSourceChips(t.source_details)}
      </article>
    `
    )
    .join("");
}

// =========================================================================
// View 9: Filterable 22 Sources Library
// =========================================================================
function matchesSourceFilter(source, filterKey) {
  if (filterKey === "all") return true;
  if (filterKey === "tradicion_clasica") {
    return source.epistemology === "tradicion_clasica" || source.epistemology === "investigacion_historica";
  }
  if (filterKey === "vedica_china") {
    return source.epistemology === "tradicion_vedica" || source.epistemology === "tradicion_china";
  }
  return source.epistemology === filterKey;
}

function renderSourcesLibrary() {
  const grid = document.getElementById("sources-grid");
  const countLabel = document.getElementById("sources-count-label");
  if (!grid) return;

  const q = state.sourceQuery.trim().toLowerCase();
  const filtered = state.sourcesList.filter((s) => {
    if (!matchesSourceFilter(s, state.sourceFilter)) return false;
    if (!q) return true;
    const hay = `${s.id} ${s.short} ${s.author} ${s.title} ${s.year} ${s.tradition} ${s.epistemology_label} ${s.summary}`.toLowerCase();
    return hay.includes(q);
  });

  if (countLabel) {
    countLabel.textContent = `Mostrando ${filtered.length} de ${state.sourcesList.length} fuentes primarias.`;
  }

  if (!filtered.length) {
    grid.innerHTML = `<p class="muted-note">No hay fuentes que coincidan con ese filtro o búsqueda.</p>`;
    return;
  }

  grid.innerHTML = filtered
    .map(
      (s) => `
      <article class="source-card">
        <div class="journal-item-head" style="margin-bottom:0.2rem">
          <span class="epist-badge epist-${escapeHtml(s.epistemology)}">${escapeHtml(s.epistemology_label)}</span>
          <span class="mono" style="font-size:0.75rem">${escapeHtml(s.id)}</span>
        </div>
        <h4>${escapeHtml(s.title)}</h4>
        <p class="muted-note" style="font-size:0.84rem"><strong>${escapeHtml(s.author)}</strong> · ${escapeHtml(s.year)} · ${escapeHtml(s.tradition)}</p>
        <p style="font-size:0.9rem">${escapeHtml(s.summary)}</p>
        ${
          s.url
            ? `<p style="margin-top:auto"><a href="${escapeHtml(s.url)}" target="_blank" rel="noopener noreferrer" class="cite-link">Abrir referencia externa ↗</a></p>`
            : ""
        }
      </article>
    `
    )
    .join("");
}

function initSourcesControls() {
  const chips = Array.from(document.querySelectorAll("[data-source-filter]"));
  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      state.sourceFilter = chip.dataset.sourceFilter || "all";
      chips.forEach((c) => c.setAttribute("aria-pressed", String(c.dataset.sourceFilter === state.sourceFilter)));
      renderSourcesLibrary();
    });
  });

  const searchInput = document.getElementById("sources-search");
  let timer = null;
  searchInput?.addEventListener("input", (e) => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      state.sourceQuery = e.target.value;
      renderSourcesLibrary();
    }, 120);
  });
}

// =========================================================================
// Mode Toggles (Bi-Wheel & Extended Reading Mode)
// =========================================================================
function initEnhancementToggles() {
  // Bi-Wheel toggle
  const biToggle = document.getElementById("toggle-biwheel");
  biToggle?.addEventListener("change", () => {
    state.biWheelEnabled = biToggle.checked;
    rerenderWheel();
    announce(
      state.biWheelEnabled
        ? "Modo Bi-Wheel activado: tránsitos de hoy superpuestos en el anillo exterior."
        : "Modo Bi-Wheel desactivado."
    );
  });

  // Extended reading toggles (synced between Mi Carta and Atlas)
  const extToggles = Array.from(document.querySelectorAll(".extended-mode-toggle"));
  extToggles.forEach((chk) => {
    chk.checked = state.extendedMode;
    chk.addEventListener("change", () => {
      state.extendedMode = chk.checked;
      extToggles.forEach((other) => {
        other.checked = state.extendedMode;
      });
      if (state.currentData) {
        renderBigThreeSection(state.currentData.carta_natal);
        renderSubpanelHouses(state.currentData.carta_natal);
        if (state.activeInspector?.type === "planet") renderPlanetInspector(state.activeInspector.data);
        if (state.activeInspector?.type === "aspect") renderAspectInspector(state.activeInspector.data);
        if (state.activeInspector?.type === "transit") renderTransitPlanetInspector(state.activeInspector.data);
      }
      if (state.lifeCyclesData) renderSubpanelLifeCycles(state.lifeCyclesData);
      if (state.atlasData) renderAtlasContent();
      announce(state.extendedMode ? "Explicaciones ampliadas activadas." : "Modo resumen claro activado.");
    });
  });
}

// =========================================================================
// Bootstrapping
// =========================================================================
function initForms() {
  const natalForm = document.getElementById("natal-form");
  const timeInput = document.getElementById("input-hora");
  const unknownChk = document.getElementById("input-hora-desconocida");

  unknownChk.addEventListener("change", () => {
    timeInput.disabled = unknownChk.checked;
  });

  const cityInput = document.getElementById("input-ciudad");
  cityInput.addEventListener("input", () => {
    document.getElementById("input-lat").value = "";
    document.getElementById("input-lon").value = "";
    document.getElementById("input-tz").value = "";
    const st = document.getElementById("ciudad-geocode-status");
    if (st) st.textContent = "";
  });
  cityInput.addEventListener("change", () => syncCityCoordinates());
  cityInput.addEventListener("blur", () => syncCityCoordinates());

  document.getElementById("btn-geocode-ciudad")?.addEventListener("click", () =>
    geocodeCityIntoInputs({
      cityId: "input-ciudad",
      latId: "input-lat",
      lonId: "input-lon",
      tzId: "input-tz",
      statusId: "ciudad-geocode-status",
      btnId: "btn-geocode-ciudad",
    })
  );

  natalForm.addEventListener("submit", (e) => {
    e.preventDefault();
    calculateFromForm();
  });

  document.getElementById("btn-save-profile").addEventListener("click", saveCurrentProfile);
  document.getElementById("btn-print-chart").addEventListener("click", () => window.print());
  document.getElementById("btn-copy-summary").addEventListener("click", copyChartSummaryMarkdown);

  document.getElementById("btn-example-chart").addEventListener("click", () => {
    fillBirthForm({
      nombre: "Ejemplo (1990 · Madrid)",
      fecha: "1990-06-15",
      hora: "10:30",
      hora_desconocida: false,
      ciudad: "Madrid, España",
      lat: 40.4168,
      lon: -3.7038,
      timezone: "Europe/Madrid",
      sistema_casas: "whole_sign",
    });
    calculateFromForm();
  });

  // Coherent "Usar este instante"
  document.getElementById("btn-now-chart").addEventListener("click", () => {
    const now = new Date();
    const browserTz = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
    const matchedCity = state.cities.find((c) => c.tz === browserTz);
    const chosen = matchedCity
      ? {
          ciudad: `${matchedCity.name}, ${matchedCity.country}`,
          lat: matchedCity.lat,
          lon: matchedCity.lon,
          timezone: matchedCity.tz,
        }
      : {
          ciudad: "Madrid, España",
          lat: 40.4168,
          lon: -3.7038,
          timezone: "Europe/Madrid",
        };
    const { fecha, hora } = formatDateInTimeZone(now, chosen.timezone);
    fillBirthForm({
      nombre: `Cielo actual (${chosen.ciudad.split(",")[0]})`,
      fecha,
      hora,
      hora_desconocida: false,
      ciudad: chosen.ciudad,
      lat: chosen.lat,
      lon: chosen.lon,
      timezone: chosen.timezone,
      sistema_casas: "whole_sign",
    });
    calculateFromForm();
  });

  // Tarot draw button
  document.getElementById("btn-draw-tarot").addEventListener("click", drawTarotCards);

  // Journal form defaults (today -> +7 days)
  const today = new Date();
  const nextWeek = new Date(Date.now() + 7 * 86400 * 1000);
  const iso = (d) => d.toISOString().slice(0, 10);
  document.getElementById("j-inicio").value = iso(today);
  document.getElementById("j-fin").value = iso(nextWeek);

  document.getElementById("journal-form").addEventListener("submit", (e) => {
    e.preventDefault();
    showFormError("journal-form-error", "");
    const enunciado = document.getElementById("j-enunciado").value.trim();
    if (enunciado.length < 4) {
      showFormError("journal-form-error", "Escribe una nota concreta de al menos 4 caracteres.");
      document.getElementById("j-enunciado").focus();
      return;
    }

    const todayIso = new Date().toISOString().slice(0, 10);
    const escuela = document.getElementById("j-escuela").value;
    const categoria = document.getElementById("j-categoria").value;
    const ventanaInicio = document.getElementById("j-inicio").value || todayIso;
    const ventanaFin = document.getElementById("j-fin").value || iso(new Date(Date.now() + 7 * 86400 * 1000));
    const crearControl = document.getElementById("j-control").checked && escuela !== "control_azar";

    const rawEvent = document.getElementById("j-evento").value.trim();
    const activeLabel = getActiveProfileLabel();
    const mainRecord = {
      id: generateLocalId("jrn"),
      fecha_emision: todayIso,
      escuela,
      evento_astronomico: rawEvent || (activeLabel ? `Perfil: ${activeLabel}` : null),
      categoria,
      enunciado_es: enunciado,
      ventana_inicio: ventanaInicio,
      ventana_fin: ventanaFin,
      resultado_verificado: null,
      puntaje_usuario: null,
      notas_verificacion: null,
    };

    if (crearControl) {
      const controlStmt =
        RANDOM_CONTROL_STATEMENTS[Math.floor(Math.random() * RANDOM_CONTROL_STATEMENTS.length)];
      state.journal.unshift({
        id: generateLocalId("ctl"),
        fecha_emision: todayIso,
        escuela: "control_azar",
        evento_astronomico: "Grupo de control aleatorio (sin base astrológica)",
        categoria,
        enunciado_es: controlStmt,
        ventana_inicio: ventanaInicio,
        ventana_fin: ventanaFin,
        resultado_verificado: null,
        puntaje_usuario: null,
        notas_verificacion: null,
      });
    }

    state.journal.unshift(mainRecord);
    writeStorageArray(STORAGE_KEYS.journal, state.journal);
    document.getElementById("j-enunciado").value = "";
    document.getElementById("j-evento").value = "";
    announce("Registro guardado en privado en tu diario de este navegador.");
    renderJournalView();
  });

  // Glossary search (debounced client-side filtering over all 22 entries)
  let searchTimer = null;
  document.getElementById("glossary-search")?.addEventListener("input", (e) => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      state.glossaryQuery = e.target.value;
      renderGlossaryEntries();
    }, 120);
  });
}

// =========================================================================
// Function 4: Interactive Quiz «Pon a prueba tu lectura» (6 questions)
// =========================================================================
function renderGlossaryQuiz() {
  const container = document.getElementById("quiz-container");
  const progressBadge = document.getElementById("quiz-progress-badge");
  const summaryEl = document.getElementById("quiz-summary");
  if (!container) return;

  const answeredCount = Object.keys(state.quizAnswers).length;
  const correctCount = QUIZ_QUESTIONS.filter(
    (q) => state.quizAnswers[q.id] === q.correctIndex
  ).length;

  if (progressBadge) {
    progressBadge.textContent = `${answeredCount} / ${QUIZ_QUESTIONS.length} respondidas`;
  }

  container.innerHTML = QUIZ_QUESTIONS.map((q, qIdx) => {
    const chosen = state.quizAnswers[q.id];
    const hasAnswered = chosen !== undefined;
    const isCorrect = hasAnswered && chosen === q.correctIndex;
    const resolvedSources = q.sources
      .map((sid) => state.sourcesMap.get(sid) || { id: sid, short: sid })
      .filter(Boolean);

    return `
      <article class="quiz-question-card ${hasAnswered ? (isCorrect ? "is-correct" : "is-wrong") : ""}">
        <div class="journal-item-head" style="margin-bottom:0.35rem">
          <span class="pillar-kicker">Pregunta ${qIdx + 1} de ${QUIZ_QUESTIONS.length} · ${escapeHtml(q.topic)}</span>
          ${
            hasAnswered
              ? `<span class="quiz-status-pill ${isCorrect ? "is-correct" : "is-wrong"}">${isCorrect ? "✓ Correcto" : "✕ No exactamente"}</span>`
              : ""
          }
        </div>
        <h4 class="quiz-question-title">${escapeHtml(q.question)}</h4>
        <div class="quiz-options" role="group" aria-label="Opciones para pregunta ${qIdx + 1}">
          ${q.options
            .map((opt, optIdx) => {
              let cls = "quiz-option-btn";
              let prefix = "";
              if (hasAnswered) {
                if (optIdx === q.correctIndex) {
                  cls += " is-right-choice";
                  prefix = "✓ ";
                } else if (optIdx === chosen) {
                  cls += " is-wrong-choice";
                  prefix = "✕ ";
                }
              }
              return `
                <button
                  type="button"
                  class="${cls}"
                  data-quiz-q="${q.id}"
                  data-quiz-opt="${optIdx}"
                  aria-pressed="${String(chosen === optIdx)}"
                >
                  <span class="quiz-opt-letter" aria-hidden="true">${String.fromCharCode(65 + optIdx)}</span>
                  <span>${prefix}${escapeHtml(opt)}</span>
                </button>
              `;
            })
            .join("")}
        </div>
        ${
          hasAnswered
            ? `
          <div class="quiz-feedback ${isCorrect ? "is-correct" : "is-wrong"}">
            <p><strong>${isCorrect ? "✓ ¡Exacto!" : "✕ Buena ocasión para aclararlo:"}</strong> ${escapeHtml(q.explanation)}</p>
            ${renderSourceChips(resolvedSources)}
          </div>
        `
            : ""
        }
      </article>
    `;
  }).join("");

  container.querySelectorAll("[data-quiz-q]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const qId = btn.dataset.quizQ;
      const optIdx = Number(btn.dataset.quizOpt);
      const qObj = QUIZ_QUESTIONS.find((q) => q.id === qId);
      if (!qObj) return;
      state.quizAnswers[qId] = optIdx;
      renderGlossaryQuiz();
      const ok = optIdx === qObj.correctIndex;
      announce(
        ok
          ? `Respuesta correcta en ${qObj.topic}. ${qObj.explanation}`
          : `Respuesta incorrecta en ${qObj.topic}. ${qObj.explanation}`
      );
    });
  });

  if (summaryEl) {
    if (answeredCount === QUIZ_QUESTIONS.length) {
      let verdict = "Buen comienzo: ya tienes el mapa esencial para leer tu carta con criterio propio.";
      if (correctCount === QUIZ_QUESTIONS.length) {
        verdict = "¡Pleno! Dominas los fundamentos astronómicos y el enfoque crítico de AstroLab Open.";
      } else if (correctCount >= 4) {
        verdict = "¡Muy sólido! Distingues muy bien la mecánica celeste de la interpretación simbólica.";
      }
      summaryEl.hidden = false;
      summaryEl.innerHTML = `
        <div class="quiz-summary-inner">
          <div>
            <strong>Resultado del taller: ${correctCount} / ${QUIZ_QUESTIONS.length} aciertos</strong>
            <p class="muted-note" style="margin:0.2rem 0 0">${escapeHtml(verdict)}</p>
          </div>
          <button type="button" id="btn-quiz-reset-bottom" class="btn btn-secondary btn-sm">Reiniciar taller</button>
        </div>
      `;
      document.getElementById("btn-quiz-reset-bottom")?.addEventListener("click", resetGlossaryQuiz);
    } else {
      summaryEl.hidden = true;
      summaryEl.innerHTML = "";
    }
  }
}

function resetGlossaryQuiz() {
  state.quizAnswers = {};
  renderGlossaryQuiz();
  announce("Taller interactivo reiniciado.");
}

function initGlossaryQuiz() {
  document.getElementById("btn-quiz-reset")?.addEventListener("click", resetGlossaryQuiz);
  renderGlossaryQuiz();
}

async function boot() {
  initTheme();
  initHeroCover();
  initNavigation();
  initActiveProfileControls();
  initSubtabs();
  initAtlasControls();
  initSynastryControls();
  initTarotControls();
  initSourcesControls();
  initEnhancementToggles();
  initRetrogradeSimulator();
  initGlossaryQuiz();
  initSourceDialogDelegation();
  initBackupControls();
  initForms();

  // Load private localStorage data synchronously
  loadProfiles();
  loadJournalFromStorage();
  renderJournalView();
  renderTarotPersonalBanner();
  syncJournalProfileIndicator();

  // Restore last active profile if present, otherwise seed friendly default values
  const savedActive = readActiveProfile();
  if (savedActive) {
    fillBirthForm(savedActive);
    fillSynastryPerson("a", {
      ...savedActive,
      nombre: savedActive.nombre || savedActive.fecha || "Persona A",
    });
  } else {
    document.getElementById("input-fecha").value = "1990-06-15";
    document.getElementById("input-hora").value = "10:30";
    document.getElementById("input-ciudad").value = "Madrid, España";
    document.getElementById("input-lat").value = "40.4168";
    document.getElementById("input-lon").value = "-3.7038";
    document.getElementById("input-tz").value = "Europe/Madrid";

    document.getElementById("syn-a-fecha").value = "1990-06-15";
    document.getElementById("syn-a-lat").value = "40.4168";
    document.getElementById("syn-a-lon").value = "-3.7038";
    document.getElementById("syn-a-tz").value = "Europe/Madrid";
  }

  document.getElementById("syn-b-fecha").value = "1992-11-08";
  document.getElementById("syn-b-lat").value = "-34.6037";
  document.getElementById("syn-b-lon").value = "-58.3816";
  document.getElementById("syn-b-tz").value = "America/Argentina/Buenos_Aires";

  await Promise.all([
    loadCities(),
    loadSourcesCatalog(),
    loadLivingAlmanac(),
    loadAtlasCatalog(),
  ]);

  if (savedActive) {
    await calculateFromForm({ silent: true });
  }
}

boot();
