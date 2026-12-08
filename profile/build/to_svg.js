// Turns each laid-out .shot element into SVG shapes and text. Chrome does the layout;
// the result needs no CSS support from the page that shows it.
const probe = document.createElement("canvas").getContext("2d", { willReadFrequently: true });
const round = (value) => Math.round(value * 100) / 100;
const escapeXml = (text) =>
  text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const firstFamily = (style) => style.fontFamily.split(",")[0].replace(/["']/g, "").trim();

function paint(color) {
  probe.clearRect(0, 0, 1, 1);
  probe.fillStyle = color;
  probe.fillRect(0, 0, 1, 1);
  const [r, g, b, a] = probe.getImageData(0, 0, 1, 1).data;
  if (!a) return null;
  return { hex: "#" + [r, g, b].map((v) => v.toString(16).padStart(2, "0")).join(""), alpha: round(a / 255) };
}

const fill = (c) => `fill="${c.hex}"` + (c.alpha < 1 ? ` fill-opacity="${c.alpha}"` : "");

function rect(x, y, w, h, rx, extra) {
  return `<rect x="${round(x)}" y="${round(y)}" width="${round(w)}" height="${round(h)}" rx="${round(rx)}" ${extra}/>`;
}

function convert(root) {
  const origin = root.getBoundingClientRect();
  const out = [];
  const fonts = new Set();

  function drawBox(style, x, y, w, h) {
    const radius = Math.min(parseFloat(style.borderTopLeftRadius) || 0, w / 2, h / 2);
    const back = paint(style.backgroundColor);
    if (back) out.push(rect(x, y, w, h, radius, fill(back)));
    const sides = ["Top", "Right", "Bottom", "Left"].map((side) => ({
      side,
      size: style[`border${side}Style`] === "none" ? 0 : parseFloat(style[`border${side}Width`]),
      color: paint(style[`border${side}Color`]),
    }));
    const size = sides[0].size;
    if (size && sides.every((s) => s.size === size) && sides[0].color) {
      out.push(rect(x + size / 2, y + size / 2, w - size, h - size, Math.max(radius - size / 2, 0),
        `fill="none" stroke="${sides[0].color.hex}" stroke-width="${size}"`));
      return;
    }
    for (const s of sides) {
      if (!s.size || !s.color) continue;
      const area = {
        Top: [x, y, w, s.size],
        Bottom: [x, y + h - s.size, w, s.size],
        Left: [x, y, s.size, h],
        Right: [x + w - s.size, y, s.size, h],
      }[s.side];
      out.push(rect(...area, 0, fill(s.color)));
    }
  }

  function drawText(node, style) {
    const range = document.createRange();
    const raw = node.textContent;
    const lines = [];
    let line = null;
    for (let i = 0; i < raw.length; i++) {
      if (/\s/.test(raw[i])) {
        if (line) line.chars += " ";
        continue;
      }
      range.setStart(node, i);
      range.setEnd(node, i + 1);
      const r = range.getBoundingClientRect();
      if (!line || Math.abs(r.top - line.top) > 3) {
        line = { top: r.top, left: r.left, right: r.right, chars: "" };
        lines.push(line);
      }
      line.chars += raw[i];
      line.left = Math.min(line.left, r.left);
      line.right = Math.max(line.right, r.right);
    }
    probe.font = `${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
    const ascent = probe.measureText("Hg").fontBoundingBoxAscent;
    const family = firstFamily(style);
    const spacing = style.letterSpacing === "normal" ? "" : ` letter-spacing="${parseFloat(style.letterSpacing)}"`;
    const color = paint(style.color);
    fonts.add(family);
    for (const l of lines) {
      out.push(
        `<text x="${round(l.left - origin.left)}" y="${round(l.top - origin.top + ascent)}" ` +
        `font-family="${family}, sans-serif" font-size="${parseFloat(style.fontSize)}" ` +
        `font-weight="${style.fontWeight}"${spacing} textLength="${round(l.right - l.left)}" ` +
        `lengthAdjust="spacingAndGlyphs" ${fill(color)}>${escapeXml(l.chars.trim())}</text>`);
    }
  }

  function inlineSvg(svg, x, y, w, h) {
    const copy = svg.cloneNode(true);
    const targets = [...copy.querySelectorAll("*")];
    [...svg.querySelectorAll("*")].forEach((source, i) => {
      const style = getComputedStyle(source);
      const target = targets[i];
      target.removeAttribute("class");
      target.removeAttribute("style");
      for (const property of ["fill", "stroke"]) {
        const color = style[property] === "none" ? null : paint(style[property]);
        target.setAttribute(property, color ? color.hex : "none");
      }
      if (style.stroke !== "none") {
        target.setAttribute("stroke-width", parseFloat(style.strokeWidth));
        target.setAttribute("stroke-linecap", style.strokeLinecap);
        target.setAttribute("stroke-linejoin", style.strokeLinejoin);
      }
      if (style.opacity !== "1") target.setAttribute("opacity", style.opacity);
      if (source.tagName === "text") {
        const family = firstFamily(style);
        fonts.add(family);
        target.setAttribute("font-family", `${family}, sans-serif`);
        target.setAttribute("font-size", parseFloat(style.fontSize));
        target.setAttribute("font-weight", style.fontWeight);
      }
    });
    copy.removeAttribute("class");
    copy.setAttribute("x", round(x));
    copy.setAttribute("y", round(y));
    copy.setAttribute("width", round(w));
    copy.setAttribute("height", round(h));
    return new XMLSerializer().serializeToString(copy);
  }

  (function walk(element) {
    const style = getComputedStyle(element);
    if (style.display === "none") return;
    const box = element.getBoundingClientRect();
    const x = box.left - origin.left;
    const y = box.top - origin.top;
    if (element.tagName === "svg") {
      out.push(inlineSvg(element, x, y, box.width, box.height));
      return;
    }
    drawBox(style, x, y, box.width, box.height);
    for (const child of element.childNodes) {
      if (child.nodeType === Node.ELEMENT_NODE) walk(child);
      else if (child.nodeType === Node.TEXT_NODE && child.textContent.trim()) drawText(child, style);
    }
  })(root);

  return { width: Math.ceil(origin.width), height: Math.ceil(origin.height), body: out.join(""), fonts: [...fonts] };
}

(async () => {
  await Promise.all([...document.fonts].map((face) => face.load()));
  await document.fonts.ready;
  const result = {};
  for (const shot of document.querySelectorAll(".shot")) {
    result[shot.dataset.file] = convert(shot.firstElementChild);
  }
  const bytes = new TextEncoder().encode(JSON.stringify(result));
  let binary = "";
  for (let i = 0; i < bytes.length; i += 0x8000) binary += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  document.documentElement.dataset.svg = btoa(binary);
})();
