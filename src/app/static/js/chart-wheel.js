/**
 * Interactive SVG Natal Chart Wheel for AstroLab Open.
 *
 * Astronomical orientation:
 * - Ascendant (ASC) is placed at the 9 o'clock (180° SVG / left) horizon when known,
 *   or 0° Aries at 9 o'clock when birth time is unknown.
 * - Ecliptic longitude increases counter-clockwise (ASC -> IC -> DSC -> MC -> ASC),
 *   matching classical Western astronomical charts.
 */

const SVG_NS = "http://www.w3.org/2000/svg";

const ZODIAC_RING = [
  { name: "Aries", glyph: "♈\uFE0E", element: "Fuego" },
  { name: "Tauro", glyph: "♉\uFE0E", element: "Tierra" },
  { name: "Géminis", glyph: "♊\uFE0E", element: "Aire" },
  { name: "Cáncer", glyph: "♋\uFE0E", element: "Agua" },
  { name: "Leo", glyph: "♌\uFE0E", element: "Fuego" },
  { name: "Virgo", glyph: "♍\uFE0E", element: "Tierra" },
  { name: "Libra", glyph: "♎\uFE0E", element: "Aire" },
  { name: "Escorpio", glyph: "♏\uFE0E", element: "Agua" },
  { name: "Sagitario", glyph: "♐\uFE0E", element: "Fuego" },
  { name: "Capricornio", glyph: "♑\uFE0E", element: "Tierra" },
  { name: "Acuario", glyph: "♒\uFE0E", element: "Aire" },
  { name: "Piscis", glyph: "♓\uFE0E", element: "Agua" },
];

const ELEMENT_FILLS = {
  Fuego: "rgba(165, 70, 50, 0.08)",
  Tierra: "rgba(43, 98, 79, 0.08)",
  Aire: "rgba(36, 75, 110, 0.08)",
  Agua: "rgba(59, 107, 140, 0.10)",
};

const ASPECT_COLORS = {
  harmonic: "#2b624f",
  dynamic: "#a54632",
  neutral: "#946326",
};

function el(tag, attrs = {}, text = null) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    node.setAttribute(k, String(v));
  }
  if (text !== null) node.textContent = text;
  return node;
}

/**
 * Convert ecliptic longitude (deg) to SVG angle (rad) where referenceLon sits at 180° (left/9 o'clock)
 * and zodiac increases counter-clockwise (downward from 9 o'clock toward 6 o'clock).
 */
function lonToPoint(lon, refLon, cx, cy, r) {
  const deg = 180 - (lon - refLon);
  const rad = (deg * Math.PI) / 180;
  return {
    x: cx + r * Math.cos(rad),
    y: cy + r * Math.sin(rad),
  };
}

function describeArcSlice(cx, cy, rInner, rOuter, startLon, endLon, refLon) {
  const p1 = lonToPoint(startLon, refLon, cx, cy, rOuter);
  const p2 = lonToPoint(endLon, refLon, cx, cy, rOuter);
  const p3 = lonToPoint(endLon, refLon, cx, cy, rInner);
  const p4 = lonToPoint(startLon, refLon, cx, cy, rInner);
  // Counter-clockwise in SVG (since y grows downward, decreasing angle is counter-clockwise -> sweep=0)
  return [
    `M ${p1.x.toFixed(2)} ${p1.y.toFixed(2)}`,
    `A ${rOuter} ${rOuter} 0 0 0 ${p2.x.toFixed(2)} ${p2.y.toFixed(2)}`,
    `L ${p3.x.toFixed(2)} ${p3.y.toFixed(2)}`,
    `A ${rInner} ${rInner} 0 0 1 ${p4.x.toFixed(2)} ${p4.y.toFixed(2)}`,
    "Z",
  ].join(" ");
}

/**
 * Spread visually crowded planet glyphs apart along the circle while preserving true ticks.
 */
function computeDisplayLongitudes(planets, minGapDeg = 12.5) {
  const sorted = planets
    .map((p, idx) => ({ idx, lon: p.longitude, displayLon: p.longitude }))
    .sort((a, b) => a.lon - b.lon);

  for (let pass = 0; pass < 12; pass += 1) {
    for (let i = 0; i < sorted.length; i += 1) {
      const curr = sorted[i];
      const next = sorted[(i + 1) % sorted.length];
      let diff = (next.displayLon - curr.displayLon + 360) % 360;
      if (diff < minGapDeg) {
        const push = (minGapDeg - diff) / 2;
        curr.displayLon = (curr.displayLon - push + 360) % 360;
        next.displayLon = (next.displayLon + push) % 360;
      }
    }
  }

  const out = new Map();
  for (const item of sorted) {
    out.set(item.idx, item.displayLon);
  }
  return out;
}

export function renderNatalWheel(container, natalChart, callbacks = {}, options = {}) {
  container.innerHTML = "";

  const transitPlanets = Array.isArray(options?.transitPlanets)
    ? options.transitPlanets.filter((p) => p && p.name !== "Nodo Norte")
    : [];
  const isBiWheel = transitPlanets.length > 0;

  const size = isBiWheel ? 620 : 540;
  const cx = size / 2;
  const cy = size / 2;
  const rTransitOuter = isBiWheel ? 286 : 0;
  const rTransitRing = isBiWheel ? 264 : 0;
  const rOuter = isBiWheel ? 236 : 246;
  const rSignInner = isBiWheel ? 198 : 204;
  const rHouseInner = isBiWheel ? 168 : 172;
  const rPlanetRing = isBiWheel ? 144 : 148;
  const rAspectRing = isBiWheel ? 108 : 114;

  const hasAsc = Boolean(natalChart.angles && natalChart.angles.ascendant);
  const refLon = hasAsc ? natalChart.angles.ascendant.longitude : 0;

  const svg = el("svg", {
    viewBox: `0 0 ${size} ${size}`,
    role: "img",
    "aria-label": isBiWheel
      ? `Rueda Bi-Wheel: carta natal de ${natalChart.meta.city} (${natalChart.meta.date}) con tránsitos de hoy superpuestos`
      : `Rueda de carta natal para ${natalChart.meta.city}, ${natalChart.meta.date}`,
  });

  svg.appendChild(
    el(
      "title",
      {},
      isBiWheel
        ? `Carta natal tropical Bi-Wheel con tránsitos de hoy — ${natalChart.big_three.sun.title}, ${natalChart.big_three.moon.title}`
        : `Carta natal tropical — Sol en ${natalChart.big_three.sun.title}, Luna en ${natalChart.big_three.moon.title}`
    )
  );

  // Outer Bi-Wheel transit track (when active)
  if (isBiWheel) {
    svg.appendChild(
      el("circle", {
        cx,
        cy,
        r: rTransitOuter,
        fill: "var(--accent-sage-soft)",
        "fill-opacity": 0.35,
        stroke: "var(--accent-sage)",
        "stroke-width": 1.2,
        "stroke-dasharray": "4 4",
      })
    );
  }

  // Subtle backdrop circle
  svg.appendChild(
    el("circle", {
      cx,
      cy,
      r: rOuter,
      fill: "var(--bg-elevated)",
      stroke: "var(--border-strong)",
      "stroke-width": 1.4,
    })
  );

  // 12 Zodiac segments
  for (let i = 0; i < 12; i += 1) {
    const sign = ZODIAC_RING[i];
    const startLon = i * 30;
    const endLon = (i + 1) * 30;
    const midLon = startLon + 15;

    svg.appendChild(
      el("path", {
        d: describeArcSlice(cx, cy, rSignInner, rOuter, startLon, endLon, refLon),
        fill: ELEMENT_FILLS[sign.element],
        stroke: "var(--border-subtle)",
        "stroke-width": 1,
      })
    );

    // 5-degree tick marks inside zodiac band
    for (let deg = 5; deg < 30; deg += 5) {
      const tickInner = deg === 15 ? rSignInner + 8 : rSignInner + 4;
      const t1 = lonToPoint(startLon + deg, refLon, cx, cy, rSignInner);
      const t2 = lonToPoint(startLon + deg, refLon, cx, cy, tickInner);
      svg.appendChild(
        el("line", {
          x1: t1.x.toFixed(1),
          y1: t1.y.toFixed(1),
          x2: t2.x.toFixed(1),
          y2: t2.y.toFixed(1),
          stroke: "var(--border-subtle)",
          "stroke-width": deg === 15 ? 1.1 : 0.7,
        })
      );
    }

    const glyphPt = lonToPoint(midLon, refLon, cx, cy, (rOuter + rSignInner) / 2);
    svg.appendChild(
      el(
        "text",
        {
          x: glyphPt.x.toFixed(1),
          y: glyphPt.y.toFixed(1),
          "text-anchor": "middle",
          "dominant-baseline": "central",
          "font-size": isBiWheel ? 16.5 : 18,
          "font-family": '"DejaVu Sans", "Segoe UI Symbol", "Apple Symbols", serif',
          fill: "var(--ink-primary)",
          "aria-hidden": "true",
        },
        sign.glyph
      )
    );
  }

  // Inner rings
  svg.appendChild(
    el("circle", {
      cx,
      cy,
      r: rSignInner,
      fill: "none",
      stroke: "var(--border-strong)",
      "stroke-width": 1.2,
    })
  );
  svg.appendChild(
    el("circle", {
      cx,
      cy,
      r: rHouseInner,
      fill: "none",
      stroke: "var(--border-subtle)",
      "stroke-width": 1,
    })
  );
  svg.appendChild(
    el("circle", {
      cx,
      cy,
      r: rAspectRing,
      fill: "var(--bg-surface)",
      stroke: "var(--border-subtle)",
      "stroke-width": 1,
    })
  );

  // Houses & Axes (when birth time is known)
  if (hasAsc && natalChart.houses && natalChart.houses.length === 12) {
    natalChart.houses.forEach((h, idx) => {
      const nextH = natalChart.houses[(idx + 1) % 12];
      const cuspLon = h.cusp_longitude;
      const isCardinal = idx % 3 === 0;
      const pOuter = lonToPoint(cuspLon, refLon, cx, cy, rSignInner);
      const pInner = lonToPoint(cuspLon, refLon, cx, cy, rAspectRing);

      svg.appendChild(
        el("line", {
          x1: pOuter.x.toFixed(1),
          y1: pOuter.y.toFixed(1),
          x2: pInner.x.toFixed(1),
          y2: pInner.y.toFixed(1),
          stroke: isCardinal ? "var(--accent-brass)" : "var(--border-subtle)",
          "stroke-width": isCardinal ? 1.5 : 0.9,
          "stroke-dasharray": isCardinal ? "none" : "3 3",
        })
      );

      const span = (nextH.cusp_longitude - cuspLon + 360) % 360;
      const midHouse = (cuspLon + span / 2) % 360;
      const numPt = lonToPoint(midHouse, refLon, cx, cy, (rSignInner + rHouseInner) / 2);
      svg.appendChild(
        el(
          "text",
          {
            x: numPt.x.toFixed(1),
            y: numPt.y.toFixed(1),
            "text-anchor": "middle",
            "dominant-baseline": "central",
            "font-size": 10.5,
            "font-family": "var(--font-mono)",
            fill: "var(--ink-muted)",
          },
          String(h.number)
        )
      );
    });

    // ASC / DSC / MC / IC axis tags
    const axisSpecs = [
      { label: "ASC", lon: natalChart.angles.ascendant.longitude },
      { label: "DSC", lon: natalChart.angles.descendant.longitude },
      { label: "MC", lon: natalChart.angles.midheaven.longitude },
      { label: "IC", lon: natalChart.angles.imum_coeli.longitude },
    ];
    const axisTagRadius = isBiWheel ? rTransitOuter + 13 : rOuter + 14;
    for (const ax of axisSpecs) {
      const a1 = lonToPoint(ax.lon, refLon, cx, cy, rOuter + 2);
      const a2 = lonToPoint(ax.lon, refLon, cx, cy, rAspectRing);
      svg.appendChild(
        el("line", {
          x1: a1.x.toFixed(1),
          y1: a1.y.toFixed(1),
          x2: a2.x.toFixed(1),
          y2: a2.y.toFixed(1),
          stroke: "var(--accent-brass)",
          "stroke-width": ax.label === "ASC" || ax.label === "MC" ? 2 : 1.1,
          "stroke-opacity": 0.75,
        })
      );
      const tagPt = lonToPoint(ax.lon, refLon, cx, cy, axisTagRadius);
      svg.appendChild(
        el(
          "text",
          {
            x: tagPt.x.toFixed(1),
            y: tagPt.y.toFixed(1),
            "text-anchor": "middle",
            "dominant-baseline": "central",
            "font-size": 9.5,
            "font-weight": "700",
            "font-family": "var(--font-mono)",
            fill: "var(--accent-brass)",
          },
          ax.label
        )
      );
    }
  }

  // Aspect lines inside inner circle
  const planetByName = new Map(natalChart.planets.map((p) => [p.name, p]));
  const aspectGroup = el("g", { class: "wheel-aspects" });
  const topAspects = (natalChart.aspects || []).slice(0, 18);

  topAspects.forEach((asp, idx) => {
    const pA = planetByName.get(asp.planet_a);
    const pB = planetByName.get(asp.planet_b);
    if (!pA || !pB) return;
    const ptA = lonToPoint(pA.longitude, refLon, cx, cy, rAspectRing - 2);
    const ptB = lonToPoint(pB.longitude, refLon, cx, cy, rAspectRing - 2);
    const color = ASPECT_COLORS[asp.tone] || "#946326";

    const line = el("line", {
      x1: ptA.x.toFixed(1),
      y1: ptA.y.toFixed(1),
      x2: ptB.x.toFixed(1),
      y2: ptB.y.toFixed(1),
      stroke: color,
      "stroke-width": asp.orb <= 2.5 ? 1.7 : 1.1,
      "stroke-opacity": asp.orb <= 2.5 ? 0.78 : 0.42,
      "stroke-dasharray": asp.aspect === "Sextil" ? "4 3" : "none",
      class: "wheel-aspect-line",
      tabindex: "0",
      role: "button",
      "aria-label": `${asp.planet_a} ${asp.aspect} ${asp.planet_b} (orbe ${asp.orb}°)`,
      "data-aspect-index": String(idx),
    });

    const selectAspect = () => {
      svg.querySelectorAll(".is-selected").forEach((n) => n.classList.remove("is-selected"));
      line.classList.add("is-selected");
      callbacks.onSelectAspect?.(asp);
    };
    line.addEventListener("click", selectAspect);
    line.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        selectAspect();
      }
    });
    aspectGroup.appendChild(line);
  });
  svg.appendChild(aspectGroup);

  // Natal planets with anti-collision spreading and exact radial tick
  const displayLons = computeDisplayLongitudes(natalChart.planets);
  const planetGroup = el("g", { class: "wheel-planets" });

  natalChart.planets.forEach((planet, idx) => {
    const dispLon = displayLons.get(idx) ?? planet.longitude;
    const trueOuter = lonToPoint(planet.longitude, refLon, cx, cy, rSignInner);
    const trueTick = lonToPoint(planet.longitude, refLon, cx, cy, rHouseInner + 2);
    const nodePt = lonToPoint(dispLon, refLon, cx, cy, rPlanetRing);

    // Connector from exact ecliptic degree to glyph node
    planetGroup.appendChild(
      el("line", {
        x1: trueOuter.x.toFixed(1),
        y1: trueOuter.y.toFixed(1),
        x2: nodePt.x.toFixed(1),
        y2: nodePt.y.toFixed(1),
        stroke: "var(--border-strong)",
        "stroke-width": 0.8,
        "stroke-opacity": 0.55,
      })
    );
    planetGroup.appendChild(
      el("circle", {
        cx: trueTick.x.toFixed(1),
        cy: trueTick.y.toFixed(1),
        r: 2.2,
        fill: "var(--accent-brass)",
      })
    );

    const g = el("g", {
      class: "wheel-planet-node",
      tabindex: "0",
      role: "button",
      "aria-label": `${planet.name} natal en ${planet.formatted}${planet.retrograde ? ", retrógrado" : ""}`,
      "data-planet-name": planet.name,
    });

    g.appendChild(
      el("circle", {
        cx: nodePt.x.toFixed(1),
        cy: nodePt.y.toFixed(1),
        r: 13.5,
        fill: "var(--bg-surface)",
        stroke: planet.name === "Sol" || planet.name === "Luna" ? "var(--accent-brass)" : "var(--accent-slate)",
        "stroke-width": 1.5,
        class: "planet-dot",
      })
    );

    g.appendChild(
      el(
        "text",
        {
          x: nodePt.x.toFixed(1),
          y: nodePt.y.toFixed(1),
          "text-anchor": "middle",
          "dominant-baseline": "central",
          "font-size": 14,
          fill: "var(--ink-primary)",
          "aria-hidden": "true",
        },
        planet.glyph
      )
    );

    if (planet.retrograde) {
      g.appendChild(
        el(
          "text",
          {
            x: (nodePt.x + 11).toFixed(1),
            y: (nodePt.y - 9).toFixed(1),
            "font-size": 8.5,
            "font-weight": "700",
            fill: "var(--accent-terracotta)",
            "aria-hidden": "true",
          },
          "R"
        )
      );
    }

    const selectPlanet = () => {
      svg.querySelectorAll(".is-selected").forEach((n) => n.classList.remove("is-selected"));
      g.classList.add("is-selected");
      callbacks.onSelectPlanet?.(planet);
    };
    g.addEventListener("click", selectPlanet);
    g.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        selectPlanet();
      }
    });

    planetGroup.appendChild(g);
  });

  svg.appendChild(planetGroup);

  // Outer Bi-Wheel Transit Planets (Today's Sky)
  if (isBiWheel) {
    const transitDisplayLons = computeDisplayLongitudes(transitPlanets, 12.0);
    const transitGroup = el("g", { class: "wheel-transits" });

    transitPlanets.forEach((tp, idx) => {
      const dispLon = transitDisplayLons.get(idx) ?? tp.longitude;
      const tickBase = lonToPoint(tp.longitude, refLon, cx, cy, rOuter);
      const tickTip = lonToPoint(tp.longitude, refLon, cx, cy, rOuter + 6);
      const nodePt = lonToPoint(dispLon, refLon, cx, cy, rTransitRing);

      transitGroup.appendChild(
        el("line", {
          x1: tickBase.x.toFixed(1),
          y1: tickBase.y.toFixed(1),
          x2: nodePt.x.toFixed(1),
          y2: nodePt.y.toFixed(1),
          stroke: "var(--accent-sage)",
          "stroke-width": 0.9,
          "stroke-opacity": 0.6,
          "stroke-dasharray": "2 2",
        })
      );
      transitGroup.appendChild(
        el("circle", {
          cx: tickTip.x.toFixed(1),
          cy: tickTip.y.toFixed(1),
          r: 2.3,
          fill: "var(--accent-sage)",
        })
      );

      const tg = el("g", {
        class: "wheel-planet-node wheel-transit-node",
        tabindex: "0",
        role: "button",
        "aria-label": `${tp.name} en tránsito hoy en ${tp.formatted}${tp.retrograde ? ", retrógrado" : ""}`,
        "data-transit-planet": tp.name,
      });

      tg.appendChild(
        el("circle", {
          cx: nodePt.x.toFixed(1),
          cy: nodePt.y.toFixed(1),
          r: 12.5,
          fill: "var(--bg-surface)",
          stroke: "var(--accent-sage)",
          "stroke-width": 1.6,
          "stroke-dasharray": "3 2",
          class: "planet-dot",
        })
      );

      tg.appendChild(
        el(
          "text",
          {
            x: nodePt.x.toFixed(1),
            y: nodePt.y.toFixed(1),
            "text-anchor": "middle",
            "dominant-baseline": "central",
            "font-size": 12.5,
            fill: "var(--accent-sage)",
            "aria-hidden": "true",
          },
          tp.glyph
        )
      );

      // Tiny 'T' (or 'T℞') tag
      tg.appendChild(
        el(
          "text",
          {
            x: (nodePt.x + 10.5).toFixed(1),
            y: (nodePt.y - 9).toFixed(1),
            "font-size": 7.5,
            "font-weight": "700",
            "font-family": "var(--font-mono)",
            fill: tp.retrograde ? "var(--accent-terracotta)" : "var(--accent-slate)",
            "aria-hidden": "true",
          },
          tp.retrograde ? "T℞" : "T"
        )
      );

      const selectTransit = () => {
        svg.querySelectorAll(".is-selected").forEach((n) => n.classList.remove("is-selected"));
        tg.classList.add("is-selected");
        callbacks.onSelectTransitPlanet?.(tp);
      };
      tg.addEventListener("click", selectTransit);
      tg.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          selectTransit();
        }
      });

      transitGroup.appendChild(tg);
    });

    svg.appendChild(transitGroup);
  }

  container.appendChild(svg);
}
