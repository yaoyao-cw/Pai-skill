#!/usr/bin/env python3
"""Validate the ae-motion-to-ai-skill repository structure, numbering, ledger, wording, and safety rules."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

EXPECTED_SKILL_NAME = "ae-motion-to-ai-skill"

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "checklists/qa-checklist.md",
    "examples/benchmark-template.md",
    "scripts/validate_skill.py",
]

REQUIRED_TEMPLATES = [
    "templates/01-autocut-and-local-recolor.md",
    "templates/02-logo-stroke-glow-intro.md",
    "templates/03-shutter-split-transition.md",
    "templates/04-talking-head-data-card.md",
    "templates/05-liquid-chrome-title.md",
    "templates/06-dynamic-kinetic-typography.md",
    "templates/07-foreground-mask-text.md",
    "templates/08-smart-cut-from-raw-footage.md",
    "templates/09-sign-text-replace.md",
    "templates/10-neon-gibberish-removal.md",
]

# Dynamic strings so this script never triggers its own legacy-numbering or banned-word checks.
OBSOLETE_TEMPLATE_NAMES = [
    "08-" + "delivery-qa-and-export.md",
    "09-" + "smart-cut-from-raw-footage.md",
    "10-" + "frame-select-repair.md",
]

OBSOLETE_REFERENCES = [
    ("旧编号文件名 08 交付体检卡", "08-" + "delivery-qa-and-export"),
    ("旧编号文件名 09 重剪卡", "09-" + "smart-cut-from-raw-footage"),
    ("旧编号文件名 10 合并修复卡", "10-" + "frame-select-repair"),
    ("旧总账数字", "1," + "278"),
    ("旧版 10 项总账数字", "1," + "354"),
    ("12-22 旧前 7 项总账数字", "1," + "433"),
    ("12-22 旧试错账数字", "1," + "440"),
    ("12-22 旧入稿 10 项总账数字", "2," + "199"),
    ("12-22 旧全流程总账数字", "4," + "091"),
    ("旧本机总耗时", "32" + "分25秒"),
    ("旧本机总耗时", "32 分 " + "25 秒"),
    ("12-22 旧本机总耗时", "26" + "分11秒"),
    ("12-22 旧本机总耗时", "26 分 " + "11 秒"),
    ("旧版 #05 占位标题", "AGENT " + "EDIT"),
    ("内部素材编号", "#" + "99"),
    ("内部素材编号", "#" + "91"),
]

UNFINISHED_MARKERS = [
    "待" + "补",
    "收尾" + "中",
]

REQUIRED_TEMPLATE_HEADINGS = [
    "## 要准备什么素材与参考",
    "## 初版指令（中文）",
    "## 初版指令（English）",
    "## 常见毛病",
    "## 精修指令示例（中文）",
    "## 精修指令示例（English）",
    "## 实测成色与积分",
    "## 哪里还得人工",
]

REQUIRED_SKILL_MARKERS = [
    "第 1 步",
    "第 2 步",
    "第 3 步",
    "第 4 步",
    "第 5 步",
    "不能只归功于这 5 步",
    "## 模型选型速查表",
    "## 本机 Agent 精修指南",
    "AI 剪辑台",
    "没有 Koda",
    "订阅额度",
    "不是无限免费",
    "Lyria 4",
    "templates/08-smart-cut-from-raw-footage.md",
    "templates/09-sign-text-replace.md",
    "templates/10-neon-gibberish-removal.md",
    "2,437",
    "304",
    "104",
    "1,663",
    "4,508",
    "5,000",
    "3,000",
    "3,492",
    "7 次",
    "16 分 39 秒",
    "1.0.0-preview.41",
    "1.0.0-preview.45",
    "FLOVA KODA",
]

REQUIRED_README_MARKERS = [
    "FLOVA KODA",
    "视觉示意",
    "git clone",
    "benchmark-template.md",
    "qa-checklist.md",
]

REQUIRED_QA_MARKERS = [
    "字幕",
    "视频层",
    "闪帧",
    "白边",
    "周期",
    "响度",
    "角标",
    "账号名",
    "黑场",
    "好认",
    "声画三问",
    "发丝",
]

REQUIRED_BENCHMARK_MARKERS = [
    "1,671",
    "117",
    "300",
    "464",
    "148",
    "154",
    "2,437",
    "304",
    "104",
    "1,663",
    "4,508",
    "5,000",
    "3,000",
    "3,492",
    "452",
    "Lyria 4",
    "7 次",
    "16分39秒",
    "1.0.0-preview.41",
    "1.0.0-preview.45",
    "不代表固定价格",
    "[待实跑回填]",
]

REQUIRED_SPECIFIC_TEMPLATE_MARKERS: dict[str, list[str]] = {
    "templates/04-talking-head-data-card.md": [
        "GPU",
        "视觉示意",
        "117",
        "27 步",
        "2 分 35 秒",
        "509.3",
        "1,351.8",
        "2,208.5",
        "三种测试口径，不可直接比较",
        "1.0.0-preview.45",
    ],
    "templates/05-liquid-chrome-title.md": [
        "FLOVA KODA",
        "300",
        "50 步",
        "8 分 48 秒",
        "1.0.0-preview.45",
    ],
    "templates/07-foreground-mask-text.md": [
        "朱砂",
        "光影",
        "148",
        "Opus 5.6",
        "1.0.0-preview.41",
    ],
    "templates/09-sign-text-replace.md": [
        "框选",
        "第 9 帧",
        "发丝",
        "3 倍",
        "148",
        "304",
        "1.0.0-preview.41",
        "1.0.0-preview.45",
    ],
}

BAD_PROMPT_CUT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("已废弃的坏对白剪口示例（带进下一句）", re.compile("3\\.50" + r"\s*[–-]\s*" + "5\\.08")),
    ("已废弃的坏对白剪口示例（切掉尾字）", re.compile("0\\.00" + r"\s*[–-]\s*" + "2\\.66")),
]

FORBIDDEN_ASSET_EXTENSIONS = {
    ".aep",
    ".aepx",
    ".mogrt",
    ".prproj",
    ".drp",
    ".zip",
    ".rar",
    ".7z",
}

SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}

BANNED_WORD_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("禁用词（含一切「" + "真" + " + 汉字」写法）", re.compile("真" + r"[\u4e00-\u9fff]")),
    ("禁用词（" + "讲" + "透）", re.compile("讲" + "透")),
]

# Generic safety patterns only; personal terms are loaded from external env vars or CLI flags.
FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "本机用户目录或应用绝对路径（macOS/Linux/Windows）",
        re.compile(
            r"(?:/" + r"Users/|/" + r"home/|[A-Za-z]:\\" + r"Users\\|/" + r"Applications/)"
        ),
    ),
    (
        "飞" + "书 / Lark 内部文档链接",
        re.compile(
            r"(?i)(?:fei" + r"shu\.cn|lark" + r"suite\.com|lark" + r"office\.com)"
        ),
    ),
    (
        "内部品牌文档关键词（不可提及）",
        re.compile(r"(?i)\bbr" + r"ief\b"),
    ),
    (
        "本机环回服务地址",
        re.compile(r"(?i)(?:127\.0\.0\.1|local" + r"host:\d+)"),
    ),
    (
        "非公开预览的 Envato 下载链接",
        re.compile(
            r"(?i)https?://[^\s)]*enva" + r"to\.com[^\s)]*(?:download|checkout|license)"
        ),
    ),
    (
        "外部 X / Twitter 链接",
        re.compile(r"(?i)https?://(?:www\.)?(?:x|twit" + r"ter)\.com/[^\s)]+"),
    ),
    (
        "API 密钥 / 平台 Token",
        re.compile(
            r"(?:\bsk-(?:proj-|ant-|live-|test-)?[A-Za-z0-9_-]{16,}\b"
            r"|\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"
            r"|\bgithub_pat_[A-Za-z0-9_]{20,}\b"
            r"|\bxox[baprs]-[A-Za-z0-9-]{10,}\b"
            r"|\bAKIA[0-9A-Z]{16}\b"
            r"|\bBearer\s+[A-Za-z0-9._-]{16,}\b)"
        ),
    ),
    (
        "私钥 PEM 块",
        re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----"),
    ),
    (
        "硬编码密钥字段赋值",
        re.compile(
            r"(?i)\b(?:api[_-]?key|access[_-]?token|secret[_-]?key|client[_-]?secret)"
            r"\s*[:=]\s*['\"]?[A-Za-z0-9._-]{12,}['\"]?"
        ),
    ),
    (
        "邮箱地址",
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    ),
    (
        "内部平台 UID / 微信号标识",
        re.compile(r"(?:\b(?:ou|on)_[a-f0-9]{24,}\b|\bwxid_[A-Za-z0-9_-]{6,}\b)"),
    ),
]


def load_extra_forbidden_words(
    cli_words: list[str] | None = None,
    cli_file: Path | None = None,
) -> tuple[list[str], list[str]]:
    """Load optional personal/private blocklist terms from env vars or CLI flags outside the repo."""
    words: list[str] = []
    errors: list[str] = []

    raw_chunks: list[str] = []
    env_words = os.environ.get("SKILL_EXTRA_FORBIDDEN_WORDS", "")
    if env_words.strip():
        raw_chunks.append(env_words)
    if cli_words:
        raw_chunks.extend(cli_words)

    for chunk in raw_chunks:
        for item in re.split(r"[,;\n]+", chunk):
            term = item.strip()
            if term:
                words.append(term)

    file_candidates: list[Path] = []
    env_file = os.environ.get("SKILL_EXTRA_FORBIDDEN_WORDS_FILE", "").strip()
    if env_file:
        file_candidates.append(Path(env_file).expanduser())
    if cli_file is not None:
        file_candidates.append(cli_file.expanduser())

    for fp in file_candidates:
        if not fp.is_file():
            errors.append(f"外部敏感词表文件不存在：{fp}")
            continue
        for line in fp.read_text(encoding="utf-8").splitlines():
            term = line.strip()
            if term and not term.startswith("#"):
                words.append(term)

    deduped = list(dict.fromkeys(words))
    return deduped, errors


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str | None]:
    """Parse minimal top-level YAML frontmatter using standard library only."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "SKILL.md 首行缺少 YAML frontmatter 起始标记 `---`"

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break

    if end_idx is None:
        return None, "SKILL.md 缺少 YAML frontmatter 结束标记 `---`"

    data: dict[str, str] = {}
    fm_lines = lines[1:end_idx]
    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if raw.startswith((" ", "\t")):
            i += 1
            continue
        if ":" not in raw:
            return None, f"YAML frontmatter 第 {i + 2} 行格式非法：{raw}"
        key, val = raw.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val in {">", "|", ">-", "|-"}:
            block: list[str] = []
            i += 1
            while i < len(fm_lines) and (
                fm_lines[i].startswith((" ", "\t")) or not fm_lines[i].strip()
            ):
                block.append(fm_lines[i].strip())
                i += 1
            data[key] = " ".join(part for part in block if part).strip()
            continue
        if (val.startswith('"') and val.endswith('"')) or (
            val.startswith("'") and val.endswith("'")
        ):
            val = val[1:-1]
        data[key] = val
        i += 1

    return data, None


def iter_repo_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        files.append(path)
    return files


def validate_repo(root: Path, extra_forbidden_words: list[str] | None = None) -> list[str]:
    errors: list[str] = []
    extra_terms = [w for w in (extra_forbidden_words or []) if w]

    if not root.exists() or not root.is_dir():
        return [f"目标目录不存在：{root}"]

    # 1. Required files and 10 templates
    for rel in REQUIRED_FILES + REQUIRED_TEMPLATES:
        target = root / rel
        if not target.is_file():
            errors.append(f"缺少必需文件：{rel}")
        elif target.stat().st_size == 0:
            errors.append(f"必需文件为空：{rel}")

    # 1b. No obsolete or unexpected template files
    templates_dir = root / "templates"
    if templates_dir.is_dir():
        expected_names = {Path(p).name for p in REQUIRED_TEMPLATES}
        for md_file in sorted(templates_dir.glob("*.md")):
            if md_file.name in OBSOLETE_TEMPLATE_NAMES:
                errors.append(f"[旧编号残留] templates/{md_file.name} 应删除")
            elif md_file.name not in expected_names:
                errors.append(f"[意外模板文件] templates/{md_file.name} 不在新编号 01–10 清单内")

    # 2. SKILL.md YAML frontmatter & core contract
    skill_path = root / "SKILL.md"
    if skill_path.is_file():
        skill_text = skill_path.read_text(encoding="utf-8")
        fm, fm_err = parse_frontmatter(skill_text)
        if fm_err:
            errors.append(fm_err)
        elif fm is not None:
            if fm.get("name") != EXPECTED_SKILL_NAME:
                errors.append(
                    f"SKILL.md frontmatter `name` 必须为 `{EXPECTED_SKILL_NAME}`，当前为 `{fm.get('name', '')}`"
                )
            if not fm.get("description", "").strip():
                errors.append("SKILL.md frontmatter 缺少非空 `description`")
            if fm.get("license") != "MIT":
                errors.append(f"SKILL.md frontmatter `license` 必须为 `MIT`，当前为 `{fm.get('license', '')}`")
        for marker in REQUIRED_SKILL_MARKERS:
            if marker not in skill_text:
                errors.append(f"SKILL.md 缺少必需内容要点：{marker}")

    readme_path = root / "README.md"
    if readme_path.is_file():
        readme_text = readme_path.read_text(encoding="utf-8")
        for marker in REQUIRED_README_MARKERS:
            if marker not in readme_text:
                errors.append(f"README.md 缺少必需内容要点：{marker}")

    # 3. Validate 10 templates structure, translation notice & specific content assertions
    for rel in REQUIRED_TEMPLATES:
        tpl = root / rel
        if not tpl.is_file():
            continue
        content = tpl.read_text(encoding="utf-8")
        for heading in REQUIRED_TEMPLATE_HEADINGS:
            if heading not in content:
                errors.append(f"{rel} 缺少必需章节：{heading}")
        if "译文" not in content and "翻译" not in content:
            errors.append(f"{rel} 缺少英文版为中文译文的明确标注")
        for marker in REQUIRED_SPECIFIC_TEMPLATE_MARKERS.get(rel, []):
            if marker not in content:
                errors.append(f"{rel} 缺少必需内容要点：{marker}")

    # 4. Validate LICENSE, QA checklist, and benchmark ledger
    license_path = root / "LICENSE"
    if license_path.is_file():
        lic_text = license_path.read_text(encoding="utf-8")
        if "MIT License" not in lic_text:
            errors.append("LICENSE 缺少 `MIT License` 声明")
        if "2026" not in lic_text:
            errors.append("LICENSE 缺少年份 `2026`")

    qa_path = root / "checklists/qa-checklist.md"
    if qa_path.is_file():
        qa_text = qa_path.read_text(encoding="utf-8")
        for marker in REQUIRED_QA_MARKERS:
            if marker not in qa_text:
                errors.append(f"checklists/qa-checklist.md 缺少必需核对要点：{marker}")

    bench_path = root / "examples/benchmark-template.md"
    if bench_path.is_file():
        bench_text = bench_path.read_text(encoding="utf-8")
        for marker in REQUIRED_BENCHMARK_MARKERS:
            if marker not in bench_text:
                errors.append(f"examples/benchmark-template.md 缺少必需内容要点：{marker}")

    # 5. Full repository safety, paid-asset, obsolete-ref, unfinished-marker, & banned-word scan
    extra_regexes = [re.compile(re.escape(term), re.IGNORECASE) for term in extra_terms]

    for path in iter_repo_files(root):
        rel = path.relative_to(root).as_posix()
        if path.suffix.lower() in FORBIDDEN_ASSET_EXTENSIONS:
            errors.append(f"[红线命中] {rel} 包含禁止打包的付费素材/压缩包后缀 `{path.suffix}`")
            continue

        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        in_code_block = False
        for line_no, line in enumerate(text.splitlines(), start=1):
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
            for label, pattern in FORBIDDEN_PATTERNS:
                if pattern.search(line):
                    errors.append(f"[红线命中] {rel}:{line_no} 命中「{label}」")
            for label, pattern in BANNED_WORD_PATTERNS:
                m = pattern.search(line)
                if m:
                    errors.append(f"[禁用词命中] {rel}:{line_no} 命中「{label}」：{m.group(0)}")
            for label, token in OBSOLETE_REFERENCES:
                if token in line:
                    errors.append(f"[旧编号残留] {rel}:{line_no} 包含{label} `{token}`")
            for token in UNFINISHED_MARKERS:
                if token in line:
                    errors.append(f"[未完占位残留] {rel}:{line_no} 包含 `{token}`")
            if in_code_block and rel.startswith("templates/"):
                for label, pattern in BAD_PROMPT_CUT_PATTERNS:
                    m = pattern.search(line)
                    if m:
                        errors.append(f"[坏剪口示例命中] {rel}:{line_no} 命中「{label}」：{m.group(0)}")
            for pattern in extra_regexes:
                if pattern.search(line):
                    errors.append(f"[外部词表命中] {rel}:{line_no} 命中自定义过滤词")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="校验 ae-motion-to-ai-skill 目录结构、新编号 01–10、账目、用词规范与合规红线。"
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="待校验的 Skill 根目录（默认为脚本所在仓库根目录）",
    )
    parser.add_argument(
        "--extra-forbidden-words",
        action="append",
        default=[],
        help="额外的个人敏感词（可逗号分隔或重复传入；也可通过环境变量 SKILL_EXTRA_FORBIDDEN_WORDS 传入）",
    )
    parser.add_argument(
        "--extra-forbidden-words-file",
        type=Path,
        default=None,
        help="仓库外的敏感词表文件路径，每行一词（也可通过环境变量 SKILL_EXTRA_FORBIDDEN_WORDS_FILE 指定）",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()

    extra_words, load_errors = load_extra_forbidden_words(
        cli_words=args.extra_forbidden_words,
        cli_file=args.extra_forbidden_words_file,
    )
    errors = load_errors + validate_repo(root, extra_forbidden_words=extra_words)
    if errors:
        print(f"[FAIL] 校验未通过（共 {len(errors)} 项问题）：")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("[PASS] 全部校验通过：")
    print("  - YAML frontmatter（name / description / license）与 5 步工作流、本机精修规范校验通过")
    print(f"  - 必需文件（{len(REQUIRED_FILES)} 个）与新编号动效/救片指令卡（{len(REQUIRED_TEMPLATES)} 套 × 8 章节 + 译文标注）齐全")
    print("  - 交片体检清单、全流程实跑账单（入稿 2,437 + #09 加测 304 + #07 基线 104 + 试错旧版 1,663 = 4,508 分；初始 5,000 + 补充 3,000，结余 3,492 分；本机 7 次 / 16 分 39 秒）及 MIT LICENSE（2026）校验通过")
    print("  - 版本号标注（#04/#05/#09 框选复现 1.0.0-preview.45，其余 1.0.0-preview.41）与全仓合规红线、禁用词检查通过")
    if extra_words:
        print(f"  - 外部自定义敏感词表检查通过（共加载 {len(extra_words)} 条）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
