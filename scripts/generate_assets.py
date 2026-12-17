"""Generate light and dark Sakura x Sky SVG assets for the xyuai GitHub profile."""
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES = {
    "light": {
        "bg_start": "#FFF7FB",
        "bg_mid": "#FAF7FF",
        "bg_end": "#EEF8FF",
        "border_start": "#F5B8D8",
        "border_mid": "#C8D0FA",
        "border_end": "#93DCFB",
        "orb_pink": "#FF8EC4",
        "orb_sky": "#67CEF8",
        "orb_lav": "#BFA8FA",
        "orb_opacity": "0.22",
        "dot_color": "#8E7AA8",
        "dot_opacity": "0.10",
        "petal_1": "#FFB3D6",
        "petal_2": "#FFE0EF",
        "petal_opacity": "0.65",
        "sparkle_pink": "#EC6BA8",
        "sparkle_sky": "#38BDF8",
        "title_start": "#E04F94",
        "title_mid": "#8B6CE8",
        "title_end": "#0EA5E9",
        "text_primary": "#261E36",
        "text_secondary": "#534868",
        "text_muted": "#7C7094",
        "pill_pink_bg": "#FCE7F3",
        "pill_pink_fg": "#C93D7E",
        "pill_pink_bd": "#F8BBD8",
        "pill_sky_bg": "#E0F4FE",
        "pill_sky_fg": "#0B7DB8",
        "pill_sky_bd": "#A5DCFA",
        "pill_lav_bg": "#EFEAFF",
        "pill_lav_fg": "#6D4FD1",
        "pill_lav_bd": "#D3C4FC",
        "term_bg": "#231B34",
        "term_bar": "#2D2342",
        "term_bd": "#D6B7E6",
        "term_title": "#B8A9D4",
        "term_key": "#C4B5FD",
        "term_eq": "#8B7FA8",
        "term_str1": "#FF99C8",
        "term_str2": "#7DD3FC",
        "term_prompt": "#FF85B8",
        "term_cmd": "#F4F0FA",
        "term_muted": "#A99CC6",
        "card_bg_start": "#FFFFFF",
        "card_bg_end": "#F9FAFF",
        "card_shadow": "rgba(116, 86, 152, 0.08)",
        "div_pink": "#F48FB8",
        "div_sky": "#56C2F6",
    },
    "dark": {
        "bg_start": "#131122",
        "bg_mid": "#18142C",
        "bg_end": "#0F1A2E",
        "border_start": "#753A66",
        "border_mid": "#4E4680",
        "border_end": "#27648A",
        "orb_pink": "#F472B6",
        "orb_sky": "#38BDF8",
        "orb_lav": "#A78BFA",
        "orb_opacity": "0.18",
        "dot_color": "#A5B4FC",
        "dot_opacity": "0.08",
        "petal_1": "#FF8DC7",
        "petal_2": "#FBCFE8",
        "petal_opacity": "0.28",
        "sparkle_pink": "#FF8DC7",
        "sparkle_sky": "#67E8F9",
        "title_start": "#FF90C8",
        "title_mid": "#C4A8FF",
        "title_end": "#67E8F9",
        "text_primary": "#F6F1FC",
        "text_secondary": "#C9C0DF",
        "text_muted": "#9289B0",
        "pill_pink_bg": "#371D35",
        "pill_pink_fg": "#FF98CE",
        "pill_pink_bd": "#6B3460",
        "pill_sky_bg": "#132E45",
        "pill_sky_fg": "#7CE7FC",
        "pill_sky_bd": "#24577A",
        "pill_lav_bg": "#271F45",
        "pill_lav_fg": "#C9B8FF",
        "pill_lav_bd": "#4E3F82",
        "term_bg": "#0D0C1B",
        "term_bar": "#161329",
        "term_bd": "#3B3361",
        "term_title": "#998EC0",
        "term_key": "#C4B5FD",
        "term_eq": "#6F6691",
        "term_str1": "#FF99CC",
        "term_str2": "#67E8F9",
        "term_prompt": "#FF85B8",
        "term_cmd": "#F6F1FC",
        "term_muted": "#8F85B0",
        "card_bg_start": "#1A1730",
        "card_bg_end": "#131C30",
        "card_shadow": "rgba(0, 0, 0, 0.35)",
        "div_pink": "#FF8DC7",
        "div_sky": "#67E8F9",
    },
}

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
MONO = "'Cascadia Code', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def pill(x: int, y: int, w: int, h: int, text: str, bg: str, fg: str, bd: str, font_size: int = 11) -> str:
    rx = h / 2
    cx = x + w / 2
    cy = y + h / 2 + font_size * 0.35
    return (
        f'<g>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx:.1f}" fill="{bg}" stroke="{bd}" stroke-width="1"/>'
        f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" font-family="{SANS}" '
        f'font-size="{font_size}" font-weight="600" fill="{fg}">{text}</text>'
        f'</g>'
    )


def sparkle(cx: float, cy: float, r: float, color: str, cls: str = "") -> str:
    inner = r * 0.28
    d = (
        f"M {cx} {cy - r} "
        f"Q {cx + inner*0.4} {cy - inner*0.4} {cx + r} {cy} "
        f"Q {cx + inner*0.4} {cy + inner*0.4} {cx} {cy + r} "
        f"Q {cx - inner*0.4} {cy + inner*0.4} {cx - r} {cy} "
        f"Q {cx - inner*0.4} {cy - inner*0.4} {cx} {cy - r} Z"
    )
    attr = f' class="{cls}"' if cls else ""
    return f'<path d="{d}" fill="{color}"{attr}/>'


def petal(tx: float, ty: float, rot: float, scale: float, grad_id: str, opacity: str) -> str:
    return (
        f'<g transform="translate({tx},{ty}) rotate({rot}) scale({scale})" opacity="{opacity}">'
        f'<path d="M 0,-12 C 7,-9 10,-1 6,7 C 3,11 1,10 0,8 C -1,10 -3,11 -6,7 C -10,-1 -7,-9 0,-12 Z" '
        f'fill="url(#{grad_id})"/>'
        f'</g>'
    )


def render_hero(mode: str, t: dict) -> str:
    p1 = pill(36, 26, 250, 24, "✦  OPEN-SOURCE BUILDER  ·  开源开发者", t["pill_pink_bg"], t["pill_pink_fg"], t["pill_pink_bd"], 10.5)
    t1 = pill(36, 188, 96, 26, "Rust · TUI", t["pill_pink_bg"], t["pill_pink_fg"], t["pill_pink_bd"], 11)
    t2 = pill(140, 188, 128, 26, "AI Coding Agents", t["pill_sky_bg"], t["pill_sky_fg"], t["pill_sky_bd"], 11)
    t3 = pill(276, 188, 102, 26, "ESP32 · MCP", t["pill_lav_bg"], t["pill_lav_fg"], t["pill_lav_bd"], 11)
    t4 = pill(386, 188, 118, 26, "Anime &amp; Games", t["pill_pink_bg"], t["pill_pink_fg"], t["pill_pink_bd"], 11)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 248" width="880" height="248" role="img" aria-label="xyuai GitHub Profile Banner">
  <defs>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg_start"]}"/>
      <stop offset="52%" stop-color="{t["bg_mid"]}"/>
      <stop offset="100%" stop-color="{t["bg_end"]}"/>
    </linearGradient>
    <linearGradient id="bd-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["border_start"]}"/>
      <stop offset="50%" stop-color="{t["border_mid"]}"/>
      <stop offset="100%" stop-color="{t["border_end"]}"/>
    </linearGradient>
    <linearGradient id="title-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["title_start"]}"/>
      <stop offset="50%" stop-color="{t["title_mid"]}"/>
      <stop offset="100%" stop-color="{t["title_end"]}"/>
    </linearGradient>
    <linearGradient id="petal-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["petal_1"]}"/>
      <stop offset="100%" stop-color="{t["petal_2"]}"/>
    </linearGradient>
    <radialGradient id="orb1-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t["orb_pink"]}" stop-opacity="{t["orb_opacity"]}"/>
      <stop offset="100%" stop-color="{t["orb_pink"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orb2-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t["orb_sky"]}" stop-opacity="{t["orb_opacity"]}"/>
      <stop offset="100%" stop-color="{t["orb_sky"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orb3-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t["orb_lav"]}" stop-opacity="{t["orb_opacity"]}"/>
      <stop offset="100%" stop-color="{t["orb_lav"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots-{mode}" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{t["dot_color"]}" fill-opacity="{t["dot_opacity"]}"/>
    </pattern>
    <clipPath id="clip-hero-{mode}">
      <rect x="1" y="1" width="878" height="246" rx="20"/>
    </clipPath>
    <clipPath id="clip-term-{mode}">
      <rect x="554" y="30" width="290" height="188" rx="14"/>
    </clipPath>
    <style>
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.95; }}
        50% {{ opacity: 0.35; }}
      }}
      .tw1 {{ animation: twinkle 3.2s ease-in-out infinite; }}
      .tw2 {{ animation: twinkle 4.4s ease-in-out 1.1s infinite; }}
      .tw3 {{ animation: twinkle 3.8s ease-in-out 0.6s infinite; }}
    </style>
  </defs>

  <g clip-path="url(#clip-hero-{mode})">
    <rect x="1" y="1" width="878" height="246" rx="20" fill="url(#bg-{mode})"/>
    <circle cx="115" cy="40" r="190" fill="url(#orb1-{mode})"/>
    <circle cx="775" cy="215" r="215" fill="url(#orb2-{mode})"/>
    <circle cx="485" cy="18" r="155" fill="url(#orb3-{mode})"/>
    <rect x="1" y="1" width="878" height="246" fill="url(#dots-{mode})"/>

    <!-- Top delicate sakura-to-sky ribbon -->
    <rect x="0" y="0" width="880" height="3.5" fill="url(#title-{mode})"/>

    <!-- Subtle anime sakura petals -->
    {petal(492, 42, 28, 0.95, f"petal-{mode}", t["petal_opacity"])}
    {petal(522, 72, -36, 0.72, f"petal-{mode}", t["petal_opacity"])}
    {petal(856, 224, 48, 0.9, f"petal-{mode}", t["petal_opacity"])}
    {petal(530, 222, 16, 0.68, f"petal-{mode}", t["petal_opacity"])}

    <!-- Subtle anime starlight sparkles -->
    {sparkle(456, 56, 9, t["sparkle_pink"], "tw1")}
    {sparkle(474, 34, 5, t["sparkle_sky"], "tw2")}
    {sparkle(538, 174, 7.5, t["sparkle_sky"], "tw3")}
    {sparkle(855, 42, 6.5, t["sparkle_pink"], "tw2")}
  </g>

  <rect x="1" y="1" width="878" height="246" rx="20" fill="none" stroke="url(#bd-{mode})" stroke-width="1.5"/>

  <!-- Left Content -->
  {p1}
  <text x="36" y="104" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="-0.8" fill="url(#title-{mode})">xyuai</text>
  {sparkle(172, 76, 8, t["sparkle_pink"], "tw1")}
  {sparkle(186, 86, 4.5, t["sparkle_sky"], "tw2")}

  <text x="36" y="136" font-family="{SANS}" font-size="15.5" font-weight="600" fill="{t["text_primary"]}">Rust AI CLI / TUI Builder &amp; Open-Source Contributor</text>
  <text x="36" y="162" font-family="{SANS}" font-size="13" font-weight="400" fill="{t["text_secondary"]}">折腾 Rust 终端工具、AI 编程代理与开源生态 · 在代码与二次元之间漫游</text>

  {t1}
  {t2}
  {t3}
  {t4}

  <!-- Right Floating Terminal Card -->
  <g clip-path="url(#clip-term-{mode})">
    <rect x="554" y="30" width="290" height="188" rx="14" fill="{t["term_bg"]}"/>
    <rect x="554" y="30" width="290" height="30" fill="{t["term_bar"]}"/>
    <line x1="554" y1="60" x2="844" y2="60" stroke="{t["term_bd"]}" stroke-opacity="0.45" stroke-width="1"/>
  </g>
  <rect x="554" y="30" width="290" height="188" rx="14" fill="none" stroke="{t["term_bd"]}" stroke-width="1.2"/>

  <!-- Terminal Header Dots & Filename -->
  <circle cx="572" cy="45" r="4.5" fill="#FF85B3"/>
  <circle cx="587" cy="45" r="4.5" fill="#FCD34D"/>
  <circle cx="602" cy="45" r="4.5" fill="#67E8F9"/>
  <text x="706" y="49" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t["term_title"]}">xyuai.toml</text>

  <!-- Terminal Body -->
  <text x="570" y="84" font-family="{MONO}" font-size="11.5" font-weight="600">
    <tspan fill="{t["term_prompt"]}">❯</tspan>
    <tspan fill="{t["term_cmd"]}"> xyuai --profile</tspan>
  </text>

  <text x="570" y="109" font-family="{MONO}" font-size="11.5">
    <tspan fill="{t["term_key"]}">focus</tspan>
    <tspan x="622" fill="{t["term_eq"]}">= </tspan>
    <tspan fill="{t["term_str1"]}">"Rust CLI &amp; TUI"</tspan>
  </text>
  <text x="570" y="131" font-family="{MONO}" font-size="11.5">
    <tspan fill="{t["term_key"]}">oss</tspan>
    <tspan x="622" fill="{t["term_eq"]}">= </tspan>
    <tspan fill="{t["term_str2"]}">"CodeWhale (9 PRs)"</tspan>
  </text>
  <text x="570" y="153" font-family="{MONO}" font-size="11.5">
    <tspan fill="{t["term_key"]}">repo</tspan>
    <tspan x="622" fill="{t["term_eq"]}">= </tspan>
    <tspan fill="{t["term_str1"]}">"mimo-voice (MCP)"</tspan>
  </text>
  <text x="570" y="175" font-family="{MONO}" font-size="11.5">
    <tspan fill="{t["term_key"]}">style</tspan>
    <tspan x="622" fill="{t["term_eq"]}">= </tspan>
    <tspan fill="{t["term_str2"]}">"Sakura × Sky ✦"</tspan>
  </text>

  <circle cx="574" cy="199" r="3.5" fill="#4ADE80"/>
  <text x="585" y="203" font-family="{MONO}" font-size="10.5" fill="{t["term_muted"]}">Open for OSS collaboration</text>
</svg>
'''


def render_card(
    mode: str,
    t: dict,
    card_id: str,
    eyebrow: str,
    eyebrow_w: int,
    eyebrow_style: str,
    badge_text: str,
    badge_w: int,
    badge_style: str,
    title: str,
    desc_en: str,
    desc_zh: str,
    chips: list[tuple[str, int, str]],
    ribbon_start: str,
    ribbon_end: str,
) -> str:
    def style_colors(s: str) -> tuple[str, str, str]:
        return t[f"pill_{s}_bg"], t[f"pill_{s}_fg"], t[f"pill_{s}_bd"]

    eb_bg, eb_fg, eb_bd = style_colors(eyebrow_style)
    bg_bg, bg_fg, bg_bd = style_colors(badge_style)
    eb_svg = pill(22, 22, eyebrow_w, 23, eyebrow, eb_bg, eb_fg, eb_bd, 10.5)
    bd_svg = pill(410 - badge_w, 22, badge_w, 23, badge_text, bg_bg, bg_fg, bg_bd, 10.5)

    chips_svg = []
    cx = 22
    for label, cw, st in chips:
        cbg, cfg, cbd = style_colors(st)
        chips_svg.append(pill(cx, 146, cw, 24, label, cbg, cfg, cbd, 10.5))
        cx += cw + 8
    chips_block = "\n  ".join(chips_svg)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 192" width="432" height="192" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="cbg-{card_id}-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["card_bg_start"]}"/>
      <stop offset="100%" stop-color="{t["card_bg_end"]}"/>
    </linearGradient>
    <linearGradient id="cbd-{card_id}-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["border_start"]}"/>
      <stop offset="100%" stop-color="{t["border_end"]}"/>
    </linearGradient>
    <linearGradient id="rib-{card_id}-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{ribbon_start}"/>
      <stop offset="100%" stop-color="{ribbon_end}"/>
    </linearGradient>
    <radialGradient id="cglow-{card_id}-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{ribbon_end}" stop-opacity="{t["orb_opacity"]}"/>
      <stop offset="100%" stop-color="{ribbon_end}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cclip-{card_id}-{mode}">
      <rect x="1" y="1" width="430" height="190" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cclip-{card_id}-{mode})">
    <rect x="1" y="1" width="430" height="190" rx="16" fill="url(#cbg-{card_id}-{mode})"/>
    <circle cx="388" cy="172" r="115" fill="url(#cglow-{card_id}-{mode})"/>
    <rect x="0" y="0" width="432" height="3.5" fill="url(#rib-{card_id}-{mode})"/>
    {sparkle(404, 158, 7, t["sparkle_pink"] if card_id == "cw" else t["sparkle_sky"])}
    {sparkle(389, 170, 4, t["sparkle_sky"] if card_id == "cw" else t["sparkle_pink"])}
  </g>
  <rect x="1" y="1" width="430" height="190" rx="16" fill="none" stroke="url(#cbd-{card_id}-{mode})" stroke-width="1.3"/>

  {eb_svg}
  {bd_svg}

  <text x="22" y="79" font-family="{SANS}" font-size="20" font-weight="700" fill="{t["text_primary"]}">{title}</text>
  <text x="22" y="104" font-family="{SANS}" font-size="12.5" font-weight="500" fill="{t["text_secondary"]}">{desc_en}</text>
  <text x="22" y="126" font-family="{SANS}" font-size="11.8" font-weight="400" fill="{t["text_muted"]}">{desc_zh}</text>

  {chips_block}
</svg>
'''


def render_divider(mode: str, t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 22" width="880" height="22" role="img" aria-label="Section Divider">
  <defs>
    <linearGradient id="dl-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["div_pink"]}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{t["div_pink"]}" stop-opacity="0.7"/>
    </linearGradient>
    <linearGradient id="dr-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["div_sky"]}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{t["div_sky"]}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="ds-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["div_pink"]}"/>
      <stop offset="100%" stop-color="{t["div_sky"]}"/>
    </linearGradient>
  </defs>
  <rect x="20" y="10.4" width="392" height="1.2" rx="0.6" fill="url(#dl-{mode})"/>
  <circle cx="424" cy="11" r="2" fill="{t["div_pink"]}" opacity="0.8"/>
  {sparkle(440, 11, 7.5, f"url(#ds-{mode})")}
  <circle cx="456" cy="11" r="2" fill="{t["div_sky"]}" opacity="0.8"/>
  <rect x="468" y="10.4" width="392" height="1.2" rx="0.6" fill="url(#dr-{mode})"/>
</svg>
'''


def main() -> None:
    for mode, t in THEMES.items():
        (OUT_DIR / f"hero-{mode}.svg").write_text(render_hero(mode, t), encoding="utf-8")

        cw_svg = render_card(
            mode=mode,
            t=t,
            card_id="cw",
            eyebrow="✦ OSS CONTRIBUTION · 开源贡献",
            eyebrow_w=194,
            eyebrow_style="pink",
            badge_text="★ 41k+",
            badge_w=68,
            badge_style="sky",
            title="codewhale-hq / Codewhale",
            desc_en="9 PRs landed in v0.8.50–v0.9.0 (harvested &amp; co-authored)",
            desc_zh="多模态 /attach · MiMo Token Plan &amp; 语音 · 配置迁移与 TUI 修复",
            chips=[
                ("README Credited v0.8.53", 156, "pink"),
                ("Co-authored PRs", 118, "lav"),
                ("Rust", 52, "sky"),
            ],
            ribbon_start=t["title_start"],
            ribbon_end=t["title_end"],
        )
        (OUT_DIR / f"card-codewhale-{mode}.svg").write_text(cw_svg, encoding="utf-8")

        voice_svg = render_card(
            mode=mode,
            t=t,
            card_id="voice",
            eyebrow="✦ ACTIVE PROJECT · 最新原创",
            eyebrow_w=186,
            eyebrow_style="sky",
            badge_text="CLI + MCP",
            badge_w=82,
            badge_style="lav",
            title="xyuai / mimo-voice",
            desc_en="Rust single-binary CLI &amp; stdio MCP server for MiMo-V2.5 Audio",
            desc_zh="TTS 合成 · 声音设计 &amp; 克隆 · ASR 识别 · 批量 SRT 字幕配音",
            chips=[
                ("Rust", 54, "sky"),
                ("MCP Server", 94, "pink"),
                ("v0.1.0", 62, "lav"),
                ("Win/Mac/Linux", 112, "sky"),
            ],
            ribbon_start=t["title_end"],
            ribbon_end=t["title_mid"],
        )
        (OUT_DIR / f"card-mimo-voice-{mode}.svg").write_text(voice_svg, encoding="utf-8")

        mimo_svg = render_card(
            mode=mode,
            t=t,
            card_id="mimo",
            eyebrow="✦ ORIGINAL PROJECT · 原创开源",
            eyebrow_w=186,
            eyebrow_style="sky",
            badge_text="17 Releases",
            badge_w=86,
            badge_style="lav",
            title="xyuai / XiaomiMiMo-TUI",
            desc_en="Chinese-first Xiaomi MiMo terminal TUI &amp; CLI client",
            desc_zh="Token Plan 专属 API · 会话管理 · MiMo-V2.5-TTS 语音合成",
            chips=[
                ("Rust", 54, "sky"),
                ("v0.7.0", 60, "pink"),
                ("Windows x64 Build", 132, "lav"),
            ],
            ribbon_start=t["title_end"],
            ribbon_end=t["title_mid"],
        )
        (OUT_DIR / f"card-mimo-{mode}.svg").write_text(mimo_svg, encoding="utf-8")

        (OUT_DIR / f"divider-{mode}.svg").write_text(render_divider(mode, t), encoding="utf-8")

    print("Generated 8 SVGs in", OUT_DIR)


if __name__ == "__main__":
    main()
