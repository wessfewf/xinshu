#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《陆衡》新书正文统一合规硬检脚本（仓库唯一标准）

用法：
  python .agents/skills/xinshu-mystery-prose/scripts/lint_chapter.py 正文/第10章_一头就值一分？.md
  python .agents/skills/xinshu-mystery-prose/scripts/lint_chapter.py --all

检查项（任一 [ERROR] 命中即退出码 1，必须改至 0 ERROR 才准交稿或归档）：
  1. [ERROR] 标题与空行：首行须为 `# 第X章 章题`，全文禁出现连续两行及以上空行。
  2. [ERROR] 短段红线：纯叙事段严禁含 3 个及以上句末停顿（`。！？` 连续叠用计 1 次）。
  3. [ERROR] 对白分行红线：开口对白须单独成段（整段以 `“` 起、`”` 收）；段中引用铭牌或表盘词条（如 `印着“五层候诊区”`）除外，但严禁将人物开口台词与叙事混写同段，或同段塞入两句独立开口对白。
  4. [ERROR] 禁词红线：旧体系词（考试/死考/考生/考题/考场/候考/题面/考满/考过/交卷）、怪物旧称（异种）、已废止旧分值（八十分）、参考书与外部精读书串味人名、生造词与套话（怪嘴/怪颚/电光石火/说时迟那时快）。
  5. [ERROR] 刮定语红线：顿号并列双定语（`A、B的C`）及空泛评语废词（诡异/恐怖/莫名/令人窒息/重度畸变/极度扭曲/妖异/浑浊的）。
  6. [ERROR/WARN] 单分句多“的”字：同一分句内含 3 个及以上“的”字判 [ERROR]；含 2 个“的”字判 [WARN] 提示人工复核能否再刮（不阻断合法所属关系，如“把邵平的右臂顶进丧尸的……”）。
"""

import argparse
import glob
import io
import os
import re
import sys

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HEADER_RE = re.compile(r"^#\s+第[0-9一二三四五六七八九十百千零两]+章\s+\S+")

BANNED_TERMS_RE = re.compile(
    r"考试|死考|考生|考题|考场|候考|题面|考满|考过|交卷|异种|八十分"
    r"|夜林|贺铮|(?<![平心欠难不稍])安可|胡嘉"
    r"|(?<![一两二三四五六七八九十百千万半几那这每整])张铁(?![床桌椅门板皮管片架盒箱桶网丝钉链锤棍棒])"
    r"|林雅|黄粱|王远洋|赵成|阿莱西|莫瑞干"
    r"|齐夏|乔家劲|陈俊南|许流年|燕知春|王雨凝|牧云生"
    r"|怪嘴|怪颚|电光石火|说时迟那时快"
)

VAGUE_ADJ_RE = re.compile(
    r"诡异|恐怖|莫名|令人窒息|重度畸变|极度扭曲|妖异|浑浊的|可怕的|惊人的"
)

# 匹配同一分句内“A、B的C”并列双定语（排除“、再/、或者/、又”递进或选择分句）
PARALLEL_ATTR_RE = re.compile(
    r"[^，。！？；：“”‘’【】\s、]{1,8}、(?!(?:再|或者|又|以及))[^，。！？；：“”‘’【】\s、]{1,8}的[^，。！？；：“”‘’【】\s、]{1,6}"
)

SENT_END_RE = re.compile(r"[。！？]+")
CLAUSE_SPLIT_RE = re.compile(r"[，。！？；：——…]+")

# 允许在叙事句中夹带引号的非开口引语前缀（如：印着“五层候诊区”、盯着“丧尸袭击”四个字、被“几千万”震得）
INLINE_QUOTE_CONTEXT_RE = re.compile(
    r"(印着|写着|标着|盯着|看见|听见|说起|提起|提过|喊出|报出|被|叫|称|指|点明|写明|刷出|跳出|弹出|代表|意思是|字样|四个字|三个字|两个字)"
)


def check_dialogue_paragraph(line: str):
    """检查含中文双引号的段落是否违反‘开口对白单独起行’。"""
    if "\u201c" not in line and "\u201d" not in line:
        return None
    if line.count("\u201c") != line.count("\u201d"):
        return "中文双引号未成对闭合"

    # 标准独立对白段：以 “ 开头、以 ” 结尾
    if line.startswith("\u201c") and line.endswith("\u201d"):
        # 检查是否在两段引号中间夹了叙事（如：“……”他冷笑一声，“……”）
        stripped_quotes = re.sub(r"\u201c[^\u201c\u201d]*\u201d", "", line).strip()
        if stripped_quotes:
            return f"两句对白中间夹杂叙事或同段多句对白（须拆行）：{stripped_quotes}"
        return None

    # 非 “ 起 ” 收：检查是否为段内短词引述（引号内不含句末标点且长度较短，或带引述语境）
    quoted_spans = re.findall(r"\u201c([^\u201c\u201d]*)\u201d", line)
    for q in quoted_spans:
        # 若引号内自带完整句号/问号/叹号，几乎必为人物开口台词或广播整句播报与叙事混段
        if re.search(r"[。！？]", q):
            return "开口台词（或广播整句）与叙事混在同一段，对白须单独起行"
        if len(q) > 14 and not INLINE_QUOTE_CONTEXT_RE.search(line):
            return "疑似长句对白未单独成段"
    return None


def lint_file(path: str):
    errors = []
    warnings = []

    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()

    if "\r\n" in raw:
        warnings.append((1, "文件含 CRLF (\\r\\n) 换行，归档入库前建议统一转为 LF (\\n)"))

    text = raw.replace("\r\n", "\n")
    lines = text.split("\n")

    if not lines or not HEADER_RE.match(lines[0].strip()):
        errors.append((1, f"首行章题格式不合规（须为 `# 第X章 章题`）：{lines[0][:40] if lines else '<空文件>'}"))

    if "\n\n\n" in text:
        for idx in range(len(lines) - 2):
            if lines[idx].strip() == "" and lines[idx + 1].strip() == "":
                errors.append((idx + 1, "存在连续两行及以上多余空行（段间仅留单空行）"))
                break

    for idx, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line or idx == 1:
            continue

        # 1. 禁词扫描
        for m in BANNED_TERMS_RE.finditer(line):
            errors.append((idx, f"命中禁词 `{m.group(0)}`：{line}"))

        # 2. 废修饰词扫描
        for m in VAGUE_ADJ_RE.finditer(line):
            errors.append((idx, f"命中空泛评语/废修饰词 `{m.group(0)}`：{line}"))

        is_dialogue = line.startswith("\u201c") and line.endswith("\u201d")
        is_sys = line.startswith("【") and line.endswith("】")

        # 3. 顿号并列双定语扫描（叙事段硬阻断，对白段仅作复核提示）
        for m in PARALLEL_ATTR_RE.finditer(line):
            span = m.group(0)
            left_part = span.split("、", 1)[0]
            if "的" not in left_part:
                if is_dialogue:
                    warnings.append((idx, f"对白内含并列修饰 `{span}`（核对口语是否顺畅）：{line}"))
                else:
                    errors.append((idx, f"顿号并列双定语 `A、B的C`（`{span}`）：{line}"))

        # 4. 对白单独成段检查
        dlg_err = check_dialogue_paragraph(line)
        if dlg_err:
            errors.append((idx, f"{dlg_err}：{line}"))

        # 5. 纯叙事段三句及以上检查（系统方括号提示行与独立对白段除外）
        if not is_dialogue and not is_sys:
            clean_narr = re.sub(r"\u201c[^\u201c\u201d]*\u201d", "", line)
            clean_narr = re.sub(r"【[^【】]*】", "", clean_narr)
            sent_ends = SENT_END_RE.findall(clean_narr)
            if len(sent_ends) >= 3:
                errors.append((idx, f"纯叙事单段含 {len(sent_ends)} 句（上限 2 句，默认一句一段）：{line}"))

        # 6. 单分句多“的”字扫描
        if not is_sys:
            for clause in CLAUSE_SPLIT_RE.split(line):
                c = clause.strip("“”‘’ ")
                if not c:
                    continue
                de_cnt = c.count("的")
                if not is_dialogue and de_cnt >= 3:
                    errors.append((idx, f"叙事单分句含 {de_cnt} 个“的”字（须拆句刮定语）：{c}"))
                elif not is_dialogue and de_cnt == 2:
                    warnings.append((idx, f"叙事单分句含 2 个“的”字（请复核能否刮去其一）：{c}"))

    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description="《陆衡》新书正文统一合规硬检脚本")
    parser.add_argument("paths", nargs="*", help="待检章节 Markdown 文件路径")
    parser.add_argument("--all", action="store_true", help="扫描仓库 正文/第*.md 全部正式章节")
    parser.add_argument("--quiet-warn", action="store_true", help="仅显示 ERROR，隐藏双‘的’字复核提示")
    args = parser.parse_args()

    targets = list(args.paths)
    if args.all:
        repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
        targets.extend(sorted(glob.glob(os.path.join(repo_root, "正文", "第*.md"))))

    if not targets:
        parser.print_help()
        sys.exit(2)

    total_errors = 0
    total_warnings = 0

    for p in targets:
        errs, warns = lint_file(p)
        total_errors += len(errs)
        total_warnings += len(warns)
        rel = os.path.basename(p)
        if not errs and (not warns or args.quiet_warn):
            print(f"[PASS] {rel}: 0 违规")
        else:
            status = "FAIL" if errs else "PASS (含复核提示)"
            print(f"[{status}] {rel}: {len(errs)} 处违规, {len(warns)} 处提示")
            for ln, msg in errs:
                print(f"  [ERROR] L{ln}: {msg}")
            if not args.quiet_warn:
                for ln, msg in warns:
                    print(f"  [WARN]  L{ln}: {msg}")

    if total_errors > 0:
        print(f"\n汇总：共检出 {total_errors} 处硬性违规（ERROR），请逐处修正后重跑直至 0 违规。")
        sys.exit(1)
    print(f"\n汇总：全部通过（0 违规，{total_warnings} 处双‘的’字人工复核提示）。")
    sys.exit(0)


if __name__ == "__main__":
    main()
