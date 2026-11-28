// Minimal Markdown renderer for the build writeups: headings, paragraphs,
// blockquotes, tables, lists, rules, code, bold, italic and links.
// Relic ids (R + 5 digits) become clickable spans with class "rid".
"use strict";

const Markdown = (() => {
  const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  function inline(text) {
    const codes = [];
    let s = esc(text).replace(/`([^`]+)`/g, (_, c) => {
      codes.push(c);
      return `\u0000${codes.length - 1}\u0000`;
    });
    s = s
      .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, t, href) => {
        const local = !/^[a-z]+:/i.test(href);
        const m = href.match(/^(?:\.\.\/)?builds\/([a-z0-9-]+)\.md$|^([a-z0-9-]+)\.md$/);
        if (m) return `<a href="#/writeup/${m[1] || m[2]}">${t}</a>`;
        return `<a href="${href}"${local ? "" : ' target="_blank" rel="noopener"'}>${t}</a>`;
      })
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/(^|[^*\w])\*([^*\s][^*]*?)\*(?![*\w])/g, "$1<em>$2</em>")
      .replace(/\b(R\d{5})\b/g, '<span class="rid" data-rid="$1">$1</span>');
    return s.replace(/\u0000(\d+)\u0000/g, (_, i) => `<code>${codes[+i]}</code>`);
  }

  function table(lines) {
    const cells = (l) => l.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
    const head = cells(lines[0]);
    const body = lines.slice(2).map(cells);
    return (
      "<table><thead><tr>" + head.map((h) => `<th>${inline(h)}</th>`).join("") + "</tr></thead><tbody>" +
      body.map((r) => "<tr>" + r.map((c) => `<td>${inline(c)}</td>`).join("") + "</tr>").join("") +
      "</tbody></table>"
    );
  }

  function list(lines) {
    // Nested lists by indentation.
    let html = "";
    const stack = [];
    for (const line of lines) {
      const m = line.match(/^(\s*)([-*]|\d+\.)\s+(.*)$/);
      if (!m) {
        html += " " + inline(line.trim());
        continue;
      }
      const depth = Math.floor(m[1].length / 2);
      const tag = /\d/.test(m[2]) ? "ol" : "ul";
      while (stack.length > depth + 1) html += `</li></${stack.pop()}>`;
      if (stack.length === depth + 1) html += "</li>";
      while (stack.length < depth + 1) {
        stack.push(tag);
        html += `<${tag}>`;
      }
      html += "<li>" + inline(m[3]);
    }
    while (stack.length) html += `</li></${stack.pop()}>`;
    return html;
  }

  function render(src) {
    const lines = src.split("\n");
    let html = "";
    let i = 0;
    while (i < lines.length) {
      const line = lines[i];
      if (!line.trim()) {
        i++;
        continue;
      }
      let m;
      if ((m = line.match(/^(#{1,6})\s+(.*)$/))) {
        const n = m[1].length;
        html += `<h${n}>${inline(m[2])}</h${n}>`;
        i++;
      } else if (/^(-{3,}|\*{3,})\s*$/.test(line)) {
        html += "<hr>";
        i++;
      } else if (line.startsWith("```")) {
        const block = [];
        i++;
        while (i < lines.length && !lines[i].startsWith("```")) block.push(lines[i++]);
        i++;
        html += `<pre><code>${esc(block.join("\n"))}</code></pre>`;
      } else if (line.startsWith(">")) {
        const block = [];
        while (i < lines.length && lines[i].startsWith(">")) block.push(lines[i++].replace(/^>\s?/, ""));
        html += `<blockquote>${render(block.join("\n"))}</blockquote>`;
      } else if (line.trim().startsWith("|") && i + 1 < lines.length && /^\s*\|[\s|:-]+\|\s*$/.test(lines[i + 1])) {
        const block = [];
        while (i < lines.length && lines[i].trim().startsWith("|")) block.push(lines[i++]);
        html += table(block);
      } else if (/^\s*([-*]|\d+\.)\s+/.test(line)) {
        const block = [];
        while (i < lines.length && lines[i].trim() && (/^\s*([-*]|\d+\.)\s+/.test(lines[i]) || /^\s+\S/.test(lines[i]))) {
          block.push(lines[i++]);
        }
        html += list(block);
      } else {
        const block = [];
        while (
          i < lines.length && lines[i].trim() &&
          !/^(#{1,6}\s|>|```|\s*\||\s*([-*]|\d+\.)\s+)/.test(lines[i])
        ) {
          block.push(lines[i++]);
        }
        if (!block.length) block.push(lines[i++]);
        html += `<p>${inline(block.join(" "))}</p>`;
      }
    }
    return html;
  }

  return { render, inline, esc };
})();
