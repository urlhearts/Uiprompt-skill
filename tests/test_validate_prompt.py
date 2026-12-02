"""Tests for scripts/validate_prompt.py.

Run directly to avoid importing unrelated site-packages `tests` modules:

    python3 tests/test_validate_prompt.py -v
"""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "validate_prompt.py"
EXAMPLE = HERE.parent / "examples" / "01-data-story-single-route.md"


def _load_validator():
    spec = importlib.util.spec_from_file_location("validate_prompt", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


validator = _load_validator()
VALID_PROMPT = EXAMPLE.read_text(encoding="utf-8")


def _replace_between(text: str, start: str, end: str | None, replacement: str) -> str:
    left = text.index(start)
    right = text.index(end, left) if end else len(text)
    return text[:left] + replacement + text[right:]


class ValidatePromptTests(unittest.TestCase):
    def test_valid_prompt_passes(self):
        result = validator.validate_prompt(VALID_PROMPT)
        self.assertEqual(result["errors"], [], msg=result["errors"])
        self.assertEqual(result["warnings"], [], msg=result["warnings"])
        self.assertEqual(result["status"], "pass")
        self.assertEqual(result["stats"]["sections_present"], result["stats"]["sections_required"])
        self.assertEqual(result["stats"]["content_objects"], 5)
        self.assertGreaterEqual(result["stats"]["total_page_sections"], 5)
        self.assertEqual(
            result["stats"]["sections_with_layout"], result["stats"]["total_page_sections"]
        )
        self.assertEqual(
            result["stats"]["sections_with_motion"], result["stats"]["total_page_sections"]
        )

    def test_missing_acceptance_reports_error(self):
        text = VALID_PROMPT.replace("## Acceptance", "## Wrap Up")
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("MISSING_SECTION", codes)
        self.assertEqual(result["status"], "fail")

    def test_todo_marker_fails(self):
        text = VALID_PROMPT.replace(
            "- Tone: precise curator wall text with a trace of physical wonder; short declaratives, exact materials, no luxury-brand posturing.",
            "- Tone: TODO pick a voice.",
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("SCAFFOLD_MARKER", codes)

    def test_uppercase_placeholder_rejected_by_default(self):
        text = VALID_PROMPT.replace(
            "Chromatic — A Museum Where Color Behaves Like Matter",
            "Chromatic — A Museum [BRAND]",
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("UNRESOLVED_PLACEHOLDER", codes)

    def test_allow_placeholders_permits_reusable_tokens(self):
        text = VALID_PROMPT.replace(
            "Chromatic — A Museum Where Color Behaves Like Matter",
            "Chromatic — A Museum [BRAND]",
        )
        result = validator.validate_prompt(text, allow_placeholders=True)
        codes = [e["code"] for e in result["errors"]]
        self.assertNotIn("UNRESOLVED_PLACEHOLDER", codes)

    def test_todo_still_fails_with_allow_placeholders(self):
        text = VALID_PROMPT.replace(
            "- Tone: precise curator wall text with a trace of physical wonder; short declaratives, exact materials, no luxury-brand posturing.",
            "- Tone: TODO pick a voice.",
        )
        result = validator.validate_prompt(text, allow_placeholders=True)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("SCAFFOLD_MARKER", codes)

    def test_missing_motion_section_reports_error(self):
        text = VALID_PROMPT.replace("### Motion & Animation", "### Motion Notes")
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("MOTION_SECTION_MISSING", codes)

    def test_vague_motion_is_rejected(self):
        text = re.sub(
            r"### Motion & Animation.*?(?=## Interaction & States)",
            "### Motion & Animation\n\nUse beautiful, smooth, premium animations everywhere.\n\n",
            VALID_PROMPT,
            flags=re.S,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("MOTION_UNDERSPECIFIED", codes)
        self.assertIn("MOTION_TOO_THIN", codes)

    def test_missing_art_direction_fails(self):
        text = re.sub(r"## Art Direction.*?(?=## Content Model)", "", VALID_PROMPT, flags=re.S)
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("MISSING_SECTION", codes)

    def test_palette_without_six_hexes_fails(self):
        text = re.sub(
            r"(### Palette\n).*?(?=### Typography)",
            r"\1\n- Paper `#F2EFE6` — surface.\n\n",
            VALID_PROMPT,
            flags=re.S,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("PALETTE_TOO_THIN", codes)

    def test_typography_without_three_roles_fails(self):
        text = re.sub(
            r"(### Typography\n).*?(?=### Material)",
            r"\1\n- Display: Archivo Black 400\n\n",
            VALID_PROMPT,
            flags=re.S,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("TYPOGRAPHY_TOO_THIN", codes)

    def test_art_direction_stats_present(self):
        result = validator.validate_prompt(VALID_PROMPT)
        self.assertGreaterEqual(result["stats"]["art_direction_hex_colors"], 6)
        self.assertGreaterEqual(result["stats"]["art_direction_font_roles"], 3)
        self.assertTrue(result["stats"]["hero_money_shot"])

    def test_fewer_than_four_objects_fails(self):
        text = re.sub(
            r"- Object: PaletteStudy.*?(?=- Object: VisitorNote)",
            "",
            VALID_PROMPT,
            flags=re.S,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("CONTENT_OBJECTS_THIN", codes)
        self.assertEqual(result["stats"]["content_objects"], 3)

    def test_route_with_fewer_than_five_sections_fails(self):
        text = re.sub(
            r"2\. \*\*Curatorial statement\*\*.*?(?=## Visual System)",
            "",
            VALID_PROMPT,
            flags=re.S,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("ROUTE_SECTIONS_THIN", codes)

    def test_missing_section_layout_fails(self):
        text = re.sub(
            r"(?m)^\s*-\s*Layout\s*:.*\n",
            "",
            VALID_PROMPT,
            count=1,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("SECTION_LAYOUT_MISSING", codes)

    def test_missing_section_motion_fails(self):
        text = re.sub(
            r"(?m)^\s*-\s*Motion\s*:.*\n",
            "",
            VALID_PROMPT,
            count=1,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("SECTION_MOTION_MISSING", codes)

    def test_short_section_layout_fails(self):
        text = re.sub(
            r"(?m)^\s*-\s*Layout\s*:.*$",
            "   - Layout: one column.",
            VALID_PROMPT,
            count=1,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("SECTION_LAYOUT_THIN", codes)

    def test_section_motion_without_duration_fails(self):
        text = re.sub(
            r"(?m)^\s*-\s*Motion\s*:.*$",
            "   - Motion: rings rotate on load with ease-out; reduced motion shows final rings.",
            VALID_PROMPT,
            count=1,
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("SECTION_MOTION_DURATION_MISSING", codes)

    def test_missing_file_map_fails(self):
        text = _replace_between(
            VALID_PROMPT,
            "## Technical Contract",
            "## Assets",
            """## Technical Contract

- Build: `npm run build` emits `dist/`.
- Runtime: no console errors.

""",
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("FILE_MAP_THIN", codes)

    def test_incomplete_asset_metadata_fails(self):
        text = _replace_between(
            VALID_PROMPT,
            "## Assets",
            "## Don'ts",
            """## Assets

- `public/art/aperture-field.svg` — original SVG aperture.
- `public/art/grain.svg` — original texture.

""",
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("ASSET_DIMENSIONS_MISSING", codes)
        self.assertIn("ASSET_PLAN_INCOMPLETE", codes)

    def test_missing_mobile_recomposition_fails(self):
        left = VALID_PROMPT.index("## Page Contract")
        right = VALID_PROMPT.index("## Visual System", left)
        page_contract = re.sub(r"mobile", "desktop", VALID_PROMPT[left:right], flags=re.I)
        page_contract = page_contract.replace("390×844", "1440×900")
        text = VALID_PROMPT[:left] + page_contract + VALID_PROMPT[right:]
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("ROUTE_MOBILE_RECOMPOSITION_MISSING", codes)

    def test_missing_screenshot_viewports_fails(self):
        text = _replace_between(
            VALID_PROMPT,
            "## Acceptance",
            None,
            """## Acceptance

- Visual evidence: inspect every route manually.
""",
        )
        result = validator.validate_prompt(text)
        codes = [e["code"] for e in result["errors"]]
        self.assertIn("DESKTOP_VIEWPORT_MISSING", codes)
        self.assertIn("MOBILE_VIEWPORT_MISSING", codes)
        self.assertIn("SCREENSHOT_ACCEPTANCE_MISSING", codes)

    def test_missing_content_inventory_warns(self):
        text = VALID_PROMPT.replace(
            "- Content inventory: 4 rooms, 8 artworks, 6 palette studies, 4 events, and 3 seeded visitor notes.",
            "- Coverage: seeded demo data.",
        )
        result = validator.validate_prompt(text)
        codes = [w["code"] for w in result["warnings"]]
        self.assertIn("CONTENT_INVENTORY_MISSING", codes)

    def test_object_relation_warning(self):
        text = VALID_PROMPT.replace(
            "  - relations: owns two Artwork records; referenced by Event",
            "  - note: referenced by Event",
            1,
        )
        result = validator.validate_prompt(text)
        codes = [w["code"] for w in result["warnings"]]
        self.assertIn("OBJECT_RELATIONS_MISSING", codes)

    def test_cjk_characters_counted_individually(self):
        zh = "山" * 50
        self.assertEqual(validator.count_units(zh), 50)
        mixed = "React " + "山" * 10
        self.assertEqual(validator.count_units(mixed), 11)

    def test_chinese_h2_headings_recognized(self):
        chinese = """# 构建提示词：山径笔记

## 任务
单页山径记录应用。

## 简述
受众是周末徒步者。主任务是记录一次徒步。

## 美术指导
### 视觉命题
页面像一本摊开的野外记录册，等高线与手写标记共同组织信息。
### 首屏主视觉
首屏右侧是大幅等高线图，左侧标题压过地图边缘。
### 构图系统
- 全幅等高线开场。
- 非对称 7/5 分栏。
- 横向刻度条带。
### 色板
- 纸色 `#F2EFE6` — 表面
- 墨色 `#15201A` — 正文
- 苔绿 `#426B4F` — 主行动
- 陶土 `#B85C38` — 警告
- 雾灰 `#D8DDD3` — 次级表面
- 白色 `#FFFFFF` — 输入框
### 字体
- Display: Barlow Condensed，weights 700
- Body: Source Sans 3，weights 400
- Meta: IBM Plex Mono，weights 500
### 材质与光照
- 半径 0px，1px 描边，硬阴影，低透明纸纹。
### 素材计划
- 原创 SVG 等高线与 CSS 纸纹；自托管 Fontsource 字体；ASSETS.md 记录授权与替代文本。

## 技术栈
React 18 + Vite，样式由 CSS 管理，依赖与构建输出明确。

## 内容模型
TripEntry 对象包含名称、日期、距离。

## 页面结构
1. 记录页 — 新增与查看。

## 页面契约
### 记录页
1. **表单** — 输入并保存。
   - Action: 保存
   - Proof: 新行出现
   - Layout: 单列

## 视觉系统
纸张色、墨色、苔绿，衬线标题、无衬线正文。
### 动效
签名动效是等高线绘制，时长 900ms，使用 cubic-bezier(0.22,1,0.36,1)，只改变 stroke-dashoffset 和 transform。入场错开 80ms；滚动时标记沿路径移动；悬停 160ms；状态过渡 220ms。性能预算最多 8 个并发动画，60fps；减少动态效果时直接显示最终线条。

## 交互与状态
default、empty、error、success；键盘可完成；focus 可见。

## 响应式与无障碍
移动端单列；prefers-reduced-motion 去掉动画；对比度 4.5:1。

## 技术契约
React 18 + Vite + Tailwind；npm run build 输出 dist。

## 素材
原创 SVG 等高线与 CSS 纸纹；自托管字体；记录授权、裁切和替代文本。

## 禁止项
无后端；不伪造服务器成功；不复制来源模板。

## 验收标准
构建通过；主任务可完成；桌面与移动截图存在。
"""
        result = validator.validate_prompt(chinese)
        codes = [e["code"] for e in result["errors"]]
        self.assertNotIn("MISSING_SECTION", codes)
        self.assertEqual(result["stats"]["sections_present"], result["stats"]["sections_required"])


class CliTests(unittest.TestCase):
    def _run(self, args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
        )

    def test_cli_success_exit_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "prompt.md"
            path.write_text(VALID_PROMPT, encoding="utf-8")
            proc = self._run([str(path)])
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_cli_failure_exit_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "prompt.md"
            path.write_text("# Broken\n\nNo sections here.\n", encoding="utf-8")
            proc = self._run([str(path)])
            self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)

    def test_cli_json_is_parseable(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "prompt.md"
            path.write_text(VALID_PROMPT, encoding="utf-8")
            proc = self._run([str(path), "--json"])
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["status"], "pass")
            self.assertIn("stats", payload)
            self.assertEqual(payload["stats"]["content_objects"], 5)

    def test_cli_missing_file_exit_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "does-not-exist.md"
            proc = self._run([str(path)])
            self.assertEqual(proc.returncode, 1, msg=proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
