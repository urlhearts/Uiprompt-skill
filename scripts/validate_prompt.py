#!/usr/bin/env python3
"""Validate an implementation-ready website build prompt.

This is a structural and honesty check, not a grammar or design review.
Exit code 0 means no ERRORs; warnings still allow delivery after judgment.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    ("mission", ["mission", "role and mission", "任务", "目标"]),
    ("brief", ["brief", "project brief", "简述", "项目简述"]),
    ("stack", ["stack", "technical stack", "技术栈", "依赖"]),
    ("art direction", ["art direction", "visual direction", "design", "美术指导", "视觉方向", "设计"]),
    ("content model", ["content model", "content", "内容模型", "内容"]),
    ("routes", ["routes", "route map", "information architecture", "page map", "信息架构", "页面结构"]),
    ("page contract", ["page contract", "pages and sections", "pages & sections", "页面契约", "页面与区块"]),
    ("visual system", ["visual system", "design system", "design", "视觉系统", "设计"]),
    ("interaction & states", ["interaction and states", "interaction & states", "interactions", "interaction", "交互与状态"]),
    ("responsive & accessibility", ["responsive and accessibility", "responsive & accessibility", "responsive", "响应式与无障碍", "响应式"]),
    ("technical contract", ["technical contract", "implementation contract", "技术契约", "实现契约"]),
    ("assets", ["assets", "asset plan", "asset manifest", "素材", "素材计划"]),
    ("don'ts", ["don'ts", "don’ts", "donts", "do nots", "禁止项", "不要做"]),
    ("acceptance", ["acceptance", "acceptance criteria", "验收标准", "验收"]),
]

SCAFFOLD_PATTERNS = [
    (re.compile(r"\bTODO\b", re.I), "unfinished TODO marker"),
    (re.compile(r"\bTBD\b", re.I), "unfinished TBD marker"),
    (re.compile(r"\bFIXME\b", re.I), "unfinished FIXME marker"),
    (re.compile(r"\blorem ipsum\b", re.I), "placeholder body copy"),
    (re.compile(r"\bFILL[ _-]?ME\b", re.I), "unfinished fill-me marker"),
]

PROHIBITION_CUES = [
    "do not",
    "don't",
    "don\u2019t",
    "must not",
    "never",
    "avoid",
    "不要",
    "禁止",
    "不得",
    "不能",
    "避免",
]


def _first_unprohibited_match(text: str, pattern: re.Pattern):
    """Return the first match that is not on a line forbidding the marker.

    A Don'ts section legitimately says "do not leave TODO/TBD/lorem ipsum".
    That sentence must not be treated as an unfinished marker, otherwise the
    validator rejects its own skeleton. Only lines without a prohibition cue
    are considered.
    """
    for line in text.splitlines():
        lower = line.lower()
        if any(cue in lower for cue in PROHIBITION_CUES):
            continue
        m = pattern.search(line)
        if m:
            return m
    return None


PLACEHOLDER_PATTERNS = [
    (re.compile(r"\[[A-Z][A-Z0-9_]{2,}\]"), "uppercase bracket placeholder"),
    (re.compile(r"\{\{[^{}\n]{2,}\}\}"), "curly-brace placeholder"),
    (re.compile(r"<[A-Z][A-Z0-9_ -]{2,}>"), "angle-bracket placeholder"),
]

OBJECT_DECL_RE = re.compile(
    r"(?im)^\s*(?:[-*+]\s+|\d+\.\s+)?(?:\*\*)?Object(?:\*\*)?\s*[:\-—]\s*(.+?)\s*$"
)

MOTION_SIGNAL_TERMS = {
    "signature": [
        "signature motion",
        "signature animation",
        "signature move",
        "motion signature",
        "签名动效",
    ],
    "entrance": [
        "entrance",
        "enter animation",
        "load choreography",
        "page load",
        "reveal sequence",
        "入场",
    ],
    "scroll": ["scroll-linked", "scroll linked", "scroll progress", "on scroll", "scroll", "滚动"],
    "micro": [
        "micro-interaction",
        "micro interaction",
        "hover",
        "press",
        "pointer down",
        "tap feedback",
        "微交互",
    ],
    "transition": [
        "state transition",
        "route transition",
        "view transition",
        "shared element",
        "layout animation",
        "morph",
        "状态过渡",
        "路由过渡",
    ],
    "timing": ["easing", "cubic-bezier", "spring", "ease-out", "ease-in-out", "缓动"],
    "property": ["transform", "opacity", "clip-path", "scale", "translate", "rotate", "filter"],
    "budget": [
        "motion budget",
        "performance budget",
        "concurrent",
        "60fps",
        "will-change",
        "gpu",
        "frame budget",
    ],
    "reduced": ["prefers-reduced-motion", "reduced motion", "reduce motion", "减少动态"],
}

VAGUE_MOTION_TERMS = [
    "beautiful",
    "smooth",
    "premium",
    "delightful",
    "stunning",
    "silky",
    "漂亮",
    "丝滑",
    "高级",
    "有质感",
]

CONTENT_INVENTORY_TERMS = ["content inventory", "content scale", "content volume", "内容清单", "内容规模"]

HEX_RE = re.compile(r"#[0-9a-fA-F]{6}\b")
FONT_ROLE_RE = re.compile(
    r"(?im)^\s*[-*+]?\s*(?:\*\*)?(Display|Body|Meta|Text|Mono|Sans|Serif)(?:\*\*)?\s*[:\-—]\s*(.+)$"
)
GENERIC_VISUAL_PHRASES = [
    "modern minimalist",
    "clean modern",
    "premium feel",
    "generic dashboard",
    "three feature cards",
]

SECTION_START_RE = re.compile(r"(?m)^\s*(\d+)\.\s+\*\*(.+?)\*\*")
SECTION_LAYOUT_RE = re.compile(r"(?im)^\s*(?:[-*+]\s+)?Layout\s*:\s*(.+)$")
SECTION_MOTION_RE = re.compile(r"(?im)^\s*(?:[-*+]\s+)?Motion\s*:\s*(.+)$")
DURATION_RE = re.compile(r"\b\d+(?:\.\d+)?\s*(?:ms|milliseconds?|s|seconds?)\b", re.I)


def normalize_heading(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"^\d+(?:\.\d+)*[.)]?\s+", "", value)
    value = value.replace("&", " and ").replace("’", "'")
    value = re.sub(r"[^a-z0-9\u4e00-\u9fff']+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def heading_matches(value: str, aliases: list[str]) -> bool:
    heading = normalize_heading(value)
    for alias in aliases:
        normalized = normalize_heading(alias)
        if heading == normalized or heading.startswith(normalized + " "):
            return True
    return False


def extract_h2(text: str) -> list[str]:
    return [m.group(1).strip() for m in re.finditer(r"^##\s+(.+?)\s*$", text, re.M)]


def section_present(normalized_headings: list[str], aliases: list[str]) -> bool:
    return any(heading_matches(heading, aliases) for heading in normalized_headings)


def extract_section(text: str, aliases: list[str], level: int = 2) -> str:
    """Extract one heading's body, stopping at the next heading of equal/higher rank."""
    headings = list(re.finditer(r"^(#{2,6})\s+(.+?)\s*$", text, re.M))
    for index, match in enumerate(headings):
        if len(match.group(1)) != level:
            continue
        if not heading_matches(match.group(2), aliases):
            continue
        start = match.end()
        end = len(text)
        for later in headings[index + 1 :]:
            if len(later.group(1)) <= level:
                end = later.start()
                break
        return text[start:end]
    return ""


def has_any(text: str, terms: list[str]) -> bool:
    lower = text.lower()
    return any(term.lower() in lower for term in terms)


CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
TOKEN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9'\u2019._/-]*")


def count_units(text: str) -> int:
    """Count length units for mixed English/Chinese prompts.

    CJK characters are counted individually because they are not space
    separated; other text is counted as alphanumeric tokens. This keeps the
    length check meaningful for Chinese prompts, where ``\S+`` would treat a
    whole paragraph as one token.
    """
    cjk = len(CJK_RE.findall(text))
    stripped = CJK_RE.sub(" ", text)
    latin = len(TOKEN_RE.findall(stripped))
    return cjk + latin


def _property_line(block: str, names: str) -> str | None:
    pattern = re.compile(
        rf"(?im)^\s*[-*+]\s+(?:\*\*)?(?:{names})(?:\*\*)?\s*:\s*(.*)$"
    )
    match = pattern.search(block)
    return match.group(1).strip() if match else None


def _count_list_items(value: str | None) -> int:
    if not value:
        return 0
    parts = [item.strip() for item in re.split(r"\s*(?:,|;|\||，|；)\s*", value) if item.strip()]
    return len(parts)


def _count_samples(block: str) -> int:
    lines = block.splitlines()
    property_re = re.compile(
        r"^\s*[-*+]\s+(?:\*\*)?(?:samples?|examples?)(?:\*\*)?\s*:\s*(.*)$",
        re.I,
    )
    for index, line in enumerate(lines):
        match = property_re.match(line)
        if not match:
            continue
        inline = match.group(1).strip()
        if inline:
            return 1
        count = 0
        for later in lines[index + 1 :]:
            if re.match(r"^\s{4,}[-*+]\s+\S", later):
                count += 1
                continue
            if later.strip():
                break
        return count
    return 0


def extract_objects(content_section: str) -> list[tuple[str, str]]:
    matches = list(OBJECT_DECL_RE.finditer(content_section))
    objects: list[tuple[str, str]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(content_section)
        name = match.group(1).strip().strip("*` ")
        block = content_section[match.end() : end]
        objects.append((name, block))
    return objects


def _check_content_model(content_section: str, errors: list[dict], warnings: list[dict]) -> dict:
    objects = extract_objects(content_section)
    object_count = len(objects)

    if object_count < 4:
        errors.append(
            {
                "code": "CONTENT_OBJECTS_THIN",
                "message": f"Content Model defines {object_count} object(s); define at least 4 distinct content objects.",
            }
        )
    elif object_count > 7:
        warnings.append(
            {
                "code": "CONTENT_OBJECTS_BLOATED",
                "message": f"Content Model defines {object_count} objects; 4-7 well-used objects are usually enough.",
            }
        )

    for name, block in objects:
        fields = _property_line(block, "fields?")
        states = _property_line(block, "states?")
        relations = _property_line(block, "relations?|related to|links to")
        sample_count = _count_samples(block)

        if not fields or _count_list_items(fields) < 4:
            warnings.append(
                {
                    "code": "OBJECT_FIELDS_THIN",
                    "message": f"Object {name!r} should define 4-8 meaningful fields.",
                }
            )
        if not states or _count_list_items(states) < 2:
            warnings.append(
                {
                    "code": "OBJECT_STATES_THIN",
                    "message": f"Object {name!r} should define 2-3 real states.",
                }
            )
        if not relations:
            warnings.append(
                {
                    "code": "OBJECT_RELATIONS_MISSING",
                    "message": f"Object {name!r} should state how it relates to another object.",
                }
            )
        if sample_count < 2:
            warnings.append(
                {
                    "code": "OBJECT_SAMPLES_THIN",
                    "message": f"Object {name!r} should include 2-3 usable sample records.",
                }
            )

    inventory_line = None
    for line in content_section.splitlines():
        normalized = line.lower()
        if any(term in normalized for term in CONTENT_INVENTORY_TERMS):
            inventory_line = line
            break
    if not inventory_line:
        warnings.append(
            {
                "code": "CONTENT_INVENTORY_MISSING",
                "message": "Add a quantified content inventory (for example: 12 books, 4 lists, 6 events).",
            }
        )
    elif not re.search(r"\d", inventory_line):
        warnings.append(
            {
                "code": "CONTENT_INVENTORY_UNQUANTIFIED",
                "message": "Content inventory should give actual counts for each object.",
            }
        )

    return {"objects": object_count, "names": [name for name, _ in objects]}


def _check_art_direction(section: str, errors: list[dict], warnings: list[dict]) -> dict:
    if not section.strip():
        errors.append(
            {
                "code": "ART_DIRECTION_MISSING",
                "message": "Add an Art Direction section before the Content Model.",
            }
        )
        return {"hex_colors": 0, "font_roles": 0, "has_money_shot": False}

    thesis = extract_section(section, ["visual thesis", "thesis", "视觉命题"], level=3)
    money = extract_section(
        section,
        ["hero money shot", "money shot", "hero composition", "主视觉", "首屏主视觉"],
        level=3,
    )
    composition = extract_section(
        section,
        ["composition system", "composition", "layout signature", "构图系统", "构图"],
        level=3,
    )
    palette = extract_section(section, ["palette", "colors", "color tokens", "色板", "色彩"], level=3)
    typography = extract_section(section, ["typography", "type system", "字体", "字体系统"], level=3)
    material = extract_section(
        section,
        ["material & lighting", "material and lighting", "material rules", "materials", "材质", "材质与光照"],
        level=3,
    )
    art_plan = extract_section(
        section,
        ["image & art plan", "image and art plan", "imagery", "asset plan", "素材计划", "图像计划"],
        level=3,
    )

    hexes = sorted({m.group(0).upper() for m in HEX_RE.finditer(palette)})
    if len(hexes) < 6:
        errors.append(
            {
                "code": "PALETTE_TOO_THIN",
                "message": f"Palette defines {len(hexes)} exact hex token(s); name at least 6 with roles.",
            }
        )

    font_roles = []
    for match in FONT_ROLE_RE.finditer(typography):
        role = match.group(1).lower()
        value = match.group(2)
        if role not in font_roles and re.search(r"[A-Za-z]", value):
            font_roles.append(role)
    if len(font_roles) < 3:
        errors.append(
            {
                "code": "TYPOGRAPHY_TOO_THIN",
                "message": "Typography must name at least three roles (Display, Body, Meta) with families and weights.",
            }
        )
    elif not re.search(r"\b(?:[1-9]00)\b", typography):
        warnings.append(
            {
                "code": "TYPOGRAPHY_WEIGHTS_MISSING",
                "message": "Name concrete font weights for the typography roles.",
            }
        )

    money_words = count_units(money)
    if money_words < 35:
        errors.append(
            {
                "code": "HERO_MONEY_SHOT_MISSING",
                "message": "Hero Money Shot needs a shot list: scale, foreground/midground/background, type interaction, crop, and motion.",
            }
        )

    composition_lower = composition.lower()
    full_bleed = bool(re.search(r"full[ -]?bleed|edge[ -]?to[ -]?edge|全幅|满幅", composition_lower + " " + section.lower()))
    composition_modes = sum(
        1
        for term in ["asymmetric", "overlap", "bleed", "split", "strip", "stack", "diagonal", "sticky", "非对称", "叠压", "分栏"]
        if term in composition_lower
    )
    if not full_bleed or composition_modes < 2:
        errors.append(
            {
                "code": "COMPOSITION_UNDERSPECIFIED",
                "message": "Composition System must include a full-bleed/edge-breaking move and at least two named composition modes.",
            }
        )

    if not thesis.strip() or count_units(thesis) < 10:
        errors.append(
            {
                "code": "VISUAL_THESIS_MISSING",
                "message": "Visual Thesis must state a concrete visual mechanism, not just a mood.",
            }
        )

    material_lower = material.lower()
    material_terms = sum(
        1 for term in ["radius", "border", "shadow", "opacity", "texture", "filter", "圆角", "描边", "阴影", "透明度", "纹理"] if term in material_lower
    )
    if material_terms < 3:
        errors.append(
            {
                "code": "MATERIAL_RULES_MISSING",
                "message": "Material & Lighting must define at least three concrete rules such as radius, border, shadow, opacity, or texture.",
            }
        )

    art_lower = art_plan.lower()
    art_terms = sum(
        1
        for term in ["svg", "canvas", "css", "fontsource", "generated", "photograph", "self-host", "assets.md", "原创", "自托管", "生成"]
        if term in art_lower
    )
    if not art_plan.strip() or art_terms < 2:
        errors.append(
            {
                "code": "ART_PLAN_MISSING",
                "message": "Image & Art Plan must name the asset source, visual treatment, and implementation method.",
            }
        )
    if art_plan and "assets.md" not in art_lower:
        warnings.append(
            {
                "code": "ASSET_MANIFEST_MISSING",
                "message": "Ask the implementer to record fonts, generated artwork, sources, licenses, and alt text in ASSETS.md.",
            }
        )

    if not any(term in section.lower() for term in ["full-bleed", "full bleed", "money shot", "anchor object", "锚点", "主视觉"]):
        warnings.append(
            {
                "code": "ANTI_GENERIC_VISUAL_MISSING",
                "message": "Add explicit anti-generic visual constraints and a memorable anchor object.",
            }
        )

    if any(phrase in section.lower() for phrase in GENERIC_VISUAL_PHRASES):
        warnings.append(
            {
                "code": "GENERIC_VISUAL_LANGUAGE",
                "message": "Generic visual language appears in Art Direction; replace it with exact tokens and compositions.",
            }
        )

    return {
        "hex_colors": len(hexes),
        "font_roles": len(font_roles),
        "has_money_shot": money_words >= 35,
        "money_shot_words": money_words,
    }


def _check_page_contract(page_section: str, errors: list[dict], warnings: list[dict]) -> dict:
    headings = list(re.finditer(r"^###\s+(.+?)\s*$", page_section, re.M))
    if not headings:
        errors.append(
            {
                "code": "PAGE_CONTRACT_NO_ROUTES",
                "message": "Page Contract must contain one H3 subsection per route.",
            }
        )
        return {"routes": 0, "sections": {}, "sections_with_layout": 0, "sections_with_motion": 0, "total_sections": 0}

    route_sections: dict[str, int] = {}
    sections_with_layout = 0
    sections_with_motion = 0
    total_sections = 0

    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(page_section)
        route_name = heading.group(1).strip()
        block = page_section[heading.end() : end]
        starts = list(SECTION_START_RE.finditer(block))
        count = len(starts)
        route_sections[route_name] = count
        total_sections += count

        if count < 5:
            errors.append(
                {
                    "code": "ROUTE_SECTIONS_THIN",
                    "message": f"Route {route_name!r} has {count} substantive section(s); write at least 5.",
                }
            )
        elif count > 7:
            warnings.append(
                {
                    "code": "ROUTE_SECTIONS_BLOATED",
                    "message": f"Route {route_name!r} has {count} sections; 5-7 well-used sections are usually enough.",
                }
            )

        route_lower = block.lower()
        has_mobile = bool(re.search(r"\b(?:mobile|390\s*[x×]\s*844)\b", route_lower))
        has_recompose = bool(
            re.search(
                r"\b(?:reorder|recompose|stack|collapse|bottom|sheet|horizontal|scroll|drawer|rail)\b",
                route_lower,
            )
        )
        if not has_mobile or not has_recompose:
            errors.append(
                {
                    "code": "ROUTE_MOBILE_RECOMPOSITION_MISSING",
                    "message": f"Route {route_name!r} must describe an explicit 390×844 recomposition, not desktop shrinking.",
                }
            )

        if not starts:
            continue

        for section_index, start_match in enumerate(starts):
            section_end = starts[section_index + 1].start() if section_index + 1 < len(starts) else len(block)
            section_block = block[start_match.start() : section_end]
            title = start_match.group(2).strip()
            layout_match = SECTION_LAYOUT_RE.search(section_block)
            motion_match = SECTION_MOTION_RE.search(section_block)
            body_units = count_units(section_block)

            if body_units < 24:
                errors.append(
                    {
                        "code": "SECTION_TOO_THIN",
                        "message": f"Route {route_name!r}, section {title!r} has only {body_units} units; add concrete layout, motion, and visible copy.",
                    }
                )

            if not layout_match:
                errors.append(
                    {
                        "code": "SECTION_LAYOUT_MISSING",
                        "message": f"Route {route_name!r}, section {title!r} is missing a Layout: line.",
                    }
                )
            else:
                sections_with_layout += 1
                layout = layout_match.group(1).strip()
                layout_units = count_units(layout)
                minimum = 30 if section_index == 0 else 18
                if layout_units < minimum:
                    errors.append(
                        {
                            "code": "SECTION_LAYOUT_THIN",
                            "message": f"Route {route_name!r}, section {title!r} Layout has {layout_units} units; specify columns, widths, spacing, height/crop, type scale, and mobile order ({minimum}+).",
                        }
                    )

            if not motion_match:
                errors.append(
                    {
                        "code": "SECTION_MOTION_MISSING",
                        "message": f"Route {route_name!r}, section {title!r} is missing a Motion: line; use Motion: none only when intentionally static.",
                    }
                )
            else:
                sections_with_motion += 1
                motion = motion_match.group(1).strip()
                motion_lower = motion.lower()
                is_none = bool(re.match(r"none\b", motion_lower))
                if is_none:
                    if len(count_units(motion)) < 3:
                        warnings.append(
                            {
                                "code": "SECTION_MOTION_NONE_UNEXPLAINED",
                                "message": f"Route {route_name!r}, section {title!r} says Motion: none without a short reason.",
                            }
                        )
                else:
                    if count_units(motion) < 8:
                        errors.append(
                            {
                                "code": "SECTION_MOTION_THIN",
                                "message": f"Route {route_name!r}, section {title!r} Motion is too short; name trigger, target, property, duration, and easing.",
                            }
                        )
                    if not DURATION_RE.search(motion):
                        errors.append(
                            {
                                "code": "SECTION_MOTION_DURATION_MISSING",
                                "message": f"Route {route_name!r}, section {title!r} Motion has no numeric duration.",
                            }
                        )

    if total_sections and sections_with_layout < total_sections:
        warnings.append(
            {
                "code": "SECTION_LAYOUT_COVERAGE",
                "message": f"{sections_with_layout}/{total_sections} numbered sections have Layout: lines.",
            }
        )
    if total_sections and sections_with_motion < total_sections:
        warnings.append(
            {
                "code": "SECTION_MOTION_COVERAGE",
                "message": f"{sections_with_motion}/{total_sections} numbered sections have Motion: lines.",
            }
        )

    return {
        "routes": len(headings),
        "sections": route_sections,
        "sections_with_layout": sections_with_layout,
        "sections_with_motion": sections_with_motion,
        "total_sections": total_sections,
    }

def _check_motion(visual_section: str, errors: list[dict], warnings: list[dict]) -> dict:
    motion = extract_section(
        visual_section,
        ["motion & animation", "motion and animation", "animation", "动效"],
        level=3,
    )
    if not motion.strip():
        errors.append(
            {
                "code": "MOTION_SECTION_MISSING",
                "message": "Visual System must contain an H3 subsection: ### Motion & Animation.",
            }
        )
        return {"words": 0, "signals": []}

    motion_words = count_units(motion)
    if motion_words < 60:
        errors.append(
            {
                "code": "MOTION_TOO_THIN",
                "message": f"Motion & Animation has only {motion_words} words; specify triggers, properties, timing, and fallbacks.",
            }
        )

    signals = [name for name, terms in MOTION_SIGNAL_TERMS.items() if has_any(motion, terms)]
    has_duration = bool(
        re.search(r"\b\d+\s?(?:ms|milliseconds)\b|\b\d+(?:\.\d+)?\s?s\b", motion, re.I)
    )
    has_easing = has_any(motion, MOTION_SIGNAL_TERMS["timing"])
    has_property = has_any(motion, MOTION_SIGNAL_TERMS["property"])

    if not all([has_any(motion, MOTION_SIGNAL_TERMS["signature"]), has_duration, has_easing, has_property]):
        errors.append(
            {
                "code": "MOTION_UNDERSPECIFIED",
                "message": "Motion must name a signature motion and specify an animated property, a numeric duration, and an easing model.",
            }
        )

    missing_labels = {
        "signature": "MOTION_SIGNATURE_MISSING",
        "entrance": "MOTION_ENTRANCE_MISSING",
        "scroll": "MOTION_SCROLL_MISSING",
        "micro": "MOTION_MICRO_MISSING",
        "transition": "MOTION_TRANSITION_MISSING",
        "budget": "MOTION_BUDGET_MISSING",
        "reduced": "MOTION_REDUCED_MISSING",
    }
    messages = {
        "signature": "Name one memorable signature motion tied to the product object.",
        "entrance": "Describe the initial entrance or load choreography.",
        "scroll": "Describe scroll-linked behavior, or explicitly state there is none.",
        "micro": "Describe hover, press, and other micro-interactions.",
        "transition": "Describe state and route transitions.",
        "budget": "State a motion budget: concurrent elements, transform/opacity limits, and device fallback.",
        "reduced": "Describe what changes under prefers-reduced-motion.",
    }
    for signal, code in missing_labels.items():
        if signal not in signals:
            warnings.append({"code": code, "message": messages[signal]})

    if has_any(motion, VAGUE_MOTION_TERMS) and not (
        has_any(motion, MOTION_SIGNAL_TERMS["signature"]) and has_duration and has_easing
    ):
        warnings.append(
            {
                "code": "MOTION_VAGUE",
                "message": "Motion uses atmosphere words without enough trigger, property, duration, easing, and fallback detail.",
            }
        )

    if not has_duration:
        warnings.append(
            {
                "code": "MOTION_DURATION_MISSING",
                "message": "Add numeric durations such as 180ms, 520ms, or 1.2s.",
            }
        )

    return {
        "words": motion_words,
        "signals": signals,
        "duration_tokens": has_duration,
        "easing_token": has_easing,
    }


def _check_stack(section: str, errors: list[dict], warnings: list[dict]) -> dict:
    lower = section.lower()
    required = {
        "framework": ["framework", "react", "vite", "next", "astro", "vanilla"],
        "styling": ["styling", "tailwind", "css", "sass", "styled"],
        "dependencies": ["librar", "dependenc", "package", "fontsource"],
        "license": ["license", "mit", "ofl", "apache", "isc"],
        "build": ["build", "npm run", "dist/"],
    }
    missing = [name for name, terms in required.items() if not has_any(lower, terms)]
    for name in missing:
        errors.append(
            {
                "code": "STACK_INCOMPLETE",
                "message": f"Stack is missing {name} details; lock exact versions, styling, dependencies, licenses, and build output.",
            }
        )
    if not re.search(r"\b(?:vite|react|tailwind|next|astro)[^\n]{0,40}\d+(?:\.\d+)+\b", lower):
        warnings.append(
            {
                "code": "STACK_VERSION_VAGUE",
                "message": "Name concrete framework/styling versions in Stack.",
            }
        )
    return {"words": count_units(section), "missing": missing}


def _check_technical_map(section: str, errors: list[dict], warnings: list[dict]) -> dict:
    lower = section.lower()
    map_terms = {
        "bootstrap": [r"src/main\.(?:jsx?|tsx?)", r"src/index\.(?:jsx?|tsx?)", r"src/app\.(?:jsx?|tsx?)"],
        "routes": [r"src/app\.(?:jsx?|tsx?)", r"routes?/", r"src/pages/"],
        "components": [r"src/components/", r"components?/"],
        "data": [r"src/data/", r"content\.(?:js|ts)", r"data/"],
        "state": [r"src/lib/", r"hooks?/", r"store", r"persistence", r"localstorage"],
        "styles": [r"src/styles/", r"\.css\b", r"styles?/"],
        "assets": [r"public/", r"assets?/"],
    }
    found = []
    for name, patterns in map_terms.items():
        if any(re.search(pattern, lower) for pattern in patterns):
            found.append(name)
    if len(found) < 5:
        errors.append(
            {
                "code": "FILE_MAP_THIN",
                "message": f"Technical Contract names only {len(found)}/7 implementation areas; add a file-level bootstrap/route/component/data/state/styles/assets map.",
            }
        )
    if not has_any(lower, ["build command", "npm run build", "output"]):
        errors.append(
            {
                "code": "BUILD_CONTRACT_MISSING",
                "message": "Technical Contract must name the build command and output folder.",
            }
        )
    if not has_any(lower, ["motion implementation", "css transition", "web animations", "motion", "requestanimationframe", "rAF".lower()]):
        warnings.append(
            {
                "code": "MOTION_IMPLEMENTATION_VAGUE",
                "message": "Name how motion is implemented: CSS, WAAPI, Motion, GSAP, Canvas, or rAF.",
            }
        )
    return {"areas": found}


def _check_assets(section: str, errors: list[dict]) -> dict:
    lines = [line.strip() for line in section.splitlines() if re.match(r"^\s*[-*+]\s+", line)]
    lower = section.lower()
    if len(lines) < 2:
        errors.append(
            {
                "code": "ASSETS_TOO_THIN",
                "message": "Assets needs one line per image, generated artwork, font, icon, or texture.",
            }
        )
    if not re.search(r"\b\d+\s*[x×]\s*\d+\b|\b\d+\s*:\s*\d+\b|aspect ratio|ratio", lower):
        errors.append(
            {
                "code": "ASSET_DIMENSIONS_MISSING",
                "message": "Assets must state dimensions or aspect ratios.",
            }
        )
    checks = [
        ("crop", ["crop", "object-position", "object position"]),
        ("alt text", ["alt", "alternative text"]),
        ("license", ["license", "public domain", "ofL", "mit", "isc", "apache", "cc0"]),
        ("placement", ["used in", "placement", "appears", "hero", "section"]),
    ]
    for name, terms in checks:
        if not has_any(lower, terms):
            errors.append(
                {
                    "code": "ASSET_PLAN_INCOMPLETE",
                    "message": f"Assets is missing {name}; specify crop, alt, license, and placement.",
                }
            )
    return {"lines": len(lines)}


def _check_acceptance(section: str, errors: list[dict], warnings: list[dict]) -> dict:
    lower = section.lower()
    desktop = bool(re.search(r"1440\s*[x×]\s*900", lower))
    mobile = bool(re.search(r"390\s*[x×]\s*844", lower))
    if not desktop:
        errors.append(
            {
                "code": "DESKTOP_VIEWPORT_MISSING",
                "message": "Acceptance must require a 1440×900 screenshot for every route.",
            }
        )
    if not mobile:
        errors.append(
            {
                "code": "MOBILE_VIEWPORT_MISSING",
                "message": "Acceptance must require a 390×844 screenshot for every route.",
            }
        )
    if not has_any(lower, ["screenshot", "capture"]):
        errors.append(
            {
                "code": "SCREENSHOT_ACCEPTANCE_MISSING",
                "message": "Acceptance must require screenshots as visual evidence.",
            }
        )
    if not has_any(lower, ["every route", "all routes", "each route", "每个路由"]):
        warnings.append(
            {
                "code": "ROUTE_SCREENSHOT_SCOPE_VAGUE",
                "message": "State that screenshots cover every route, not only the home page.",
            }
        )
    overflow_terms = ["overflow", "clip", "wrapp", "one-word", "sticky", "fixed nav", "fixed navigation"]
    if sum(1 for term in overflow_terms if term in lower) < 3:
        warnings.append(
            {
                "code": "VISUAL_CHECKS_THIN",
                "message": "Add clipping, overflow, wrapping, sticky/fixed nav, and touch-target checks.",
            }
        )
    if not has_any(lower, ["motion", "screen capture", "record", "recording"]):
        warnings.append(
            {
                "code": "MOTION_PROOF_MISSING",
                "message": "Acceptance should require a motion recording.",
            }
        )
    return {"desktop": desktop, "mobile": mobile}


def validate_prompt(text: str, allow_placeholders: bool = False) -> dict:
    errors: list[dict] = []
    warnings: list[dict] = []

    title_match = re.search(r"^#\s+(.+?)\s*$", text, re.M)
    if not title_match:
        errors.append({"code": "MISSING_TITLE", "message": "Add one H1 title at the top of the prompt."})

    headings = extract_h2(text)
    normalized = [normalize_heading(h) for h in headings]
    present = 0
    for key, aliases in REQUIRED_SECTIONS:
        if section_present(normalized, aliases):
            present += 1
        else:
            errors.append(
                {
                    "code": "MISSING_SECTION",
                    "message": f"Missing required H2 section: {key}.",
                }
            )

    for pattern, label in SCAFFOLD_PATTERNS:
        match = _first_unprohibited_match(text, pattern)
        if match:
            errors.append(
                {
                    "code": "SCAFFOLD_MARKER",
                    "message": f"Found {label}: {match.group(0)!r}.",
                }
            )

    if not allow_placeholders:
        for pattern, label in PLACEHOLDER_PATTERNS:
            matches = list(pattern.finditer(text))
            if matches:
                errors.append(
                    {
                        "code": "UNRESOLVED_PLACEHOLDER",
                        "message": f"Found {label}: {matches[0].group(0)!r}. Fill it or rerun with --allow-placeholders for a reusable template.",
                    }
                )

    stack_section = extract_section(
        text,
        ["stack", "technical stack", "技术栈", "依赖"],
        level=2,
    )
    stack_stats = _check_stack(stack_section, errors, warnings)

    content_section = extract_section(
        text,
        ["content model", "content", "内容模型", "内容"],
        level=2,
    )
    content_stats = _check_content_model(content_section, errors, warnings)

    art_section = extract_section(
        text,
        ["art direction", "visual direction", "美术指导", "视觉方向"],
        level=2,
    )
    art_stats = _check_art_direction(art_section, errors, warnings)

    visual_section = extract_section(
        text,
        ["visual system", "design system", "design", "视觉系统", "设计"],
        level=2,
    )
    motion_stats = _check_motion(visual_section, errors, warnings)

    page_section = extract_section(
        text,
        ["page contract", "pages and sections", "pages & sections", "页面契约", "页面与区块"],
        level=2,
    )
    page_stats = _check_page_contract(page_section, errors, warnings)

    technical_section = extract_section(
        text,
        ["technical contract", "implementation contract", "技术契约", "实现契约"],
        level=2,
    )
    technical_stats = _check_technical_map(technical_section, errors, warnings)

    assets_section = extract_section(
        text,
        ["assets", "asset plan", "asset manifest", "素材", "素材计划"],
        level=2,
    )
    asset_stats = _check_assets(assets_section, errors)

    acceptance_section = extract_section(
        text,
        ["acceptance", "acceptance criteria", "验收标准", "验收"],
        level=2,
    )
    acceptance_stats = _check_acceptance(acceptance_section, errors, warnings)

    words = count_units(text)
    minimum_words = 1800 if page_stats["routes"] <= 1 else 2600
    if words < minimum_words:
        errors.append(
            {
                "code": "PROMPT_TOO_THIN",
                "message": f"Prompt is only {words} units; target at least {minimum_words} for {page_stats['routes']} route(s).",
            }
        )
    if words > 6000:
        warnings.append({"code": "VERBOSE_PROMPT", "message": f"Prompt is {words} units; remove details an implementer can infer."})

    checks = [
        (["audience", "受众"], "AUDIENCE_MISSING", "No audience evidence found."),
        (["primary job", "primary action", "primary task", "主任务"], "PRIMARY_JOB_MISSING", "No primary job found."),
        (["demo", "local-only", "local only", "演示"], "DEMO_BOUNDARY_MISSING", "No demo boundary found."),
        (["empty", "空状态"], "EMPTY_STATE_MISSING", "No empty state found."),
        (["error", "错误"], "ERROR_STATE_MISSING", "No error state found."),
        (["keyboard", "键盘"], "KEYBOARD_MISSING", "No keyboard path found."),
        (["focus", "焦点"], "FOCUS_MISSING", "No focus handling found."),
        (["prefers-reduced-motion", "reduced motion", "减少动态"], "REDUCED_MOTION_MISSING", "No reduced-motion behavior found."),
        (["mobile", "移动端"], "MOBILE_MISSING", "No mobile behavior found."),
    ]
    for terms, code, message in checks:
        if not has_any(text, terms):
            warnings.append({"code": code, "message": message})

    has_persistence = has_any(
        text,
        ["localstorage", "local storage", "sessionstorage", "session storage", "no backend", "无后端"],
    )
    if not has_persistence:
        warnings.append({"code": "PERSISTENCE_MISSING", "message": "No local persistence or no-backend boundary found."})

    if words >= 700 and present == len(REQUIRED_SECTIONS):
        status = "pass" if not errors else "fail"
    else:
        status = "fail" if errors else "warn"
    if warnings and status == "pass":
        status = "warn"

    return {
        "status": status,
        "title": title_match.group(1).strip() if title_match else None,
        "stats": {
            "words": words,
            "sections_present": present,
            "sections_required": len(REQUIRED_SECTIONS),
            "stack_areas": stack_stats["missing"],
            "file_map_areas": technical_stats["areas"],
            "asset_lines": asset_stats["lines"],
            "content_objects": content_stats["objects"],
            "content_object_names": content_stats["names"],
            "art_direction_hex_colors": art_stats["hex_colors"],
            "art_direction_font_roles": art_stats["font_roles"],
            "hero_money_shot": art_stats["has_money_shot"],
            "routes": page_stats["routes"],
            "route_sections": page_stats["sections"],
            "sections_with_layout": page_stats["sections_with_layout"],
            "sections_with_motion": page_stats["sections_with_motion"],
            "total_page_sections": page_stats["total_sections"],
            "desktop_viewport": acceptance_stats["desktop"],
            "mobile_viewport": acceptance_stats["mobile"],
            "motion_words": motion_stats["words"],
            "motion_signals": motion_stats["signals"],
            "headings": headings,
        },
        "errors": errors,
        "warnings": warnings,
    }


def print_human(path: Path, result: dict) -> None:
    print(f"{result['status'].upper()} {path}")
    stats = result["stats"]
    print(f"  words: {stats['words']}")
    print(f"  sections: {stats['sections_present']}/{stats['sections_required']}")
    print(f"  content objects: {stats['content_objects']}")
    print(f"  art direction: {stats['art_direction_hex_colors']} colors, {stats['art_direction_font_roles']} font roles, money shot={stats['hero_money_shot']}")
    print(f"  routes: {stats['routes']}  section counts: {stats['route_sections']}")
    print(f"  motion: {stats['motion_words']} words, {len(stats['motion_signals'])} signal groups")
    for item in result["errors"]:
        print(f"  ERROR [{item['code']}] {item['message']}")
    for item in result["warnings"]:
        print(f"  WARN  [{item['code']}] {item['message']}")
    if not result["errors"] and not result["warnings"]:
        print("  No issues found.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a website build prompt.")
    parser.add_argument("prompt", type=Path, help="Path to the prompt Markdown file.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    parser.add_argument(
        "--allow-placeholders",
        action="store_true",
        help="Allow reusable [VARIABLES] and template placeholders; TODO/TBD/lorem still fail.",
    )
    args = parser.parse_args()

    try:
        text = args.prompt.read_text(encoding="utf-8")
    except OSError as exc:
        result = {
            "status": "fail",
            "errors": [{"code": "READ_ERROR", "message": str(exc)}],
            "warnings": [],
        }
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(f"ERROR Unable to read {args.prompt}: {exc}")
        return 1

    result = validate_prompt(text, allow_placeholders=args.allow_placeholders)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_human(args.prompt, result)
    return 0 if not result["errors"] else 1


if __name__ == "__main__":
    sys.exit(main())
