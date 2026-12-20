#!/usr/bin/env python3
"""
Glyph Oracle (一字触机) — Bilingual Handwritten Character Divination Production Backend (v3).
Zero external dependencies (Python 3 stdlib only: http.server, sqlite3, urllib, hmac, hashlib).

Production v3 capabilities:
  - 5-second Stage-1 response via MiniMax-M4-Highspeed (reasoning_effort="low") + multi-pool failover
  - SQLite WAL persistence (restorable ?r=<reading_id> short links + pure golden brush artwork)
  - Server-side paywall protection (Stage-2 deep_guidance stays locked on server until paid/pass/redeemed)
  - Anti-abuse rate limiting (per-client/IP daily free quota + hourly global wallet circuit-breaker)
  - Dual-market payment gateway adapter (Stripe / Creem / Lemon Squeezy for Global $; Xunhupay WeChat / Code Shop for CN ¥; + Built-in Redeem Codes)
  - ISO QR Code matrix generator for Black-Gold Talisman Card viral referral attribution (?ref=<id>)
  - Conversion funnel analytics + Founder Admin Dashboard (/admin)
"""

import json
import mimetypes
import os
import random
import re
import secrets
import socket
import sys
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from knowledge_base import (
    CLASSICAL_AND_SCIENTIFIC_DOCTRINE_EN,
    CLASSICAL_AND_SCIENTIFIC_DOCTRINE_ZH,
    analyze_cognitive_telemetry,
    classify_question_intent,
    get_classical_glyph_cues,
)
from payments import (
    PLAN_CATALOG,
    create_creem_checkout,
    create_lemonsqueezy_checkout,
    create_stripe_checkout,
    create_xunhupay_checkout,
    get_payment_capabilities,
    query_xunhupay_order,
    verify_stripe_session,
    verify_stripe_webhook,
    verify_xunhupay_webhook,
)
from qr_mini import generate_qr_matrix
from storage import OracleStore

ROOT_DIR = Path(__file__).resolve().parent
STATIC_DIR = ROOT_DIR / "static"
LOCAL_ENV = ROOT_DIR / ".env"
FALLBACK_MINIMAX_ENV = Path("/Users/may/.gemini/antigravity/scratch/voice-clone-profile/config.env")


def parse_env_file(path: Path) -> dict:
    data = {}
    if path.exists():
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def load_app_env() -> dict:
    env = {}
    env.update(parse_env_file(FALLBACK_MINIMAX_ENV))
    env.update(parse_env_file(LOCAL_ENV))
    for k, v in os.environ.items():
        if v:
            env[k] = v
    return env


def ensure_admin_token() -> str:
    env = load_app_env()
    tok = (env.get("ADMIN_TOKEN") or "").strip()
    if tok:
        return tok
    tok = "agy_" + secrets.token_urlsafe(16)
    try:
        existing = LOCAL_ENV.read_text(encoding="utf-8") if LOCAL_ENV.exists() else ""
        if "ADMIN_TOKEN=" not in existing:
            with LOCAL_ENV.open("a", encoding="utf-8") as f:
                if existing and not existing.endswith("\n"):
                    f.write("\n")
                f.write(f"ADMIN_TOKEN={tok}\n")
    except OSError:
        pass
    os.environ["ADMIN_TOKEN"] = tok
    return tok


ADMIN_TOKEN = ensure_admin_token()
_INIT_ENV = load_app_env()
DATA_DIR = Path(_INIT_ENV.get("DATA_DIR") or (ROOT_DIR / "data"))
STORE = OracleStore(
    DATA_DIR / "glyph_oracle.db",
    salt=_INIT_ENV.get("IP_HASH_SALT", "glyph-oracle-salt-v3"),
)


def load_llm_config() -> dict:
    env = load_app_env()
    api_key = env.get("LLM_API_KEY") or env.get("MINIMAX_API_KEY") or ""
    base_url = env.get("LLM_BASE_URL") or "https://api.minimaxi.com/v1"
    model = env.get("LLM_MODEL") or "MiniMax-M4-Highspeed"
    return {
        "api_key": api_key,
        "base_url": base_url.rstrip("/"),
        "model": model,
        "fallback_models": ["MiniMax-M4", "MiniMax-M3"],
    }


def sanitize_json_string(s: str) -> str:
    """Escape raw newlines/tabs AND unescaped inner ASCII double-quotes inside JSON strings."""
    out = []
    in_str = False
    esc = False
    n = len(s)
    for i, ch in enumerate(s):
        if esc:
            out.append(ch)
            esc = False
            continue
        if ch == "\\":
            out.append(ch)
            esc = True
            continue
        if ch == '"':
            if not in_str:
                in_str = True
                out.append(ch)
            else:
                j = i + 1
                while j < n and s[j] in (" ", "\t", "\r", "\n"):
                    j += 1
                next_ch = s[j] if j < n else ""
                if next_ch in (",", "}", "]", ":", ""):
                    in_str = False
                    out.append(ch)
                else:
                    out.append('\\"')
            continue
        if in_str and ch == "\n":
            out.append("\\n")
            continue
        if in_str and ch == "\r":
            continue
        if in_str and ch == "\t":
            out.append(" ")
            continue
        out.append(ch)
    return "".join(out)


def strip_think_and_extract_json(raw_text: str) -> dict:
    """Strip <think>...</think> blocks and extract JSON object reliably."""
    if not raw_text or not raw_text.strip():
        raise ValueError("Model returned empty content")

    cleaned = re.sub(r"<think>[\s\S]*?</think>", "", raw_text, flags=re.IGNORECASE).strip()
    if "<think>" in cleaned.lower():
        idx = cleaned.find("{")
        if idx != -1:
            cleaned = cleaned[idx:]

    fence_match = re.search(r"```(?:json)?\s*(\{[\s\S]*\})\s*```", cleaned)
    if fence_match:
        cleaned = fence_match.group(1).strip()
    else:
        brace_start = cleaned.find("{")
        brace_end = cleaned.rfind("}")
        if brace_start != -1 and brace_end != -1 and brace_end > brace_start:
            cleaned = cleaned[brace_start : brace_end + 1]

    try:
        return json.loads(cleaned, strict=False)
    except json.JSONDecodeError:
        repaired = sanitize_json_string(cleaned)
        repaired = re.sub(r",\s*([}\]])", r"\1", repaired)
        return json.loads(repaired, strict=False)


def call_llm_chat(
    messages: list,
    temperature: float = 0.6,
    max_tokens: int = 8192,
    reasoning_effort: str = "low",
) -> str:
    """
    Resilient LLM caller with automatic multi-pool failover (MiniMax-M4 <-> MiniMax-M4-Highspeed)
    and exponential backoff on HTTP 529 (Overloaded), 429 (Rate Limit), and 5xx transient errors.
    """
    cfg = load_llm_config()
    if not cfg["api_key"]:
        raise RuntimeError("Missing LLM API key. Set LLM_API_KEY in .env or MINIMAX_API_KEY.")

    url = f"{cfg['base_url']}/chat/completions"
    has_image = any(isinstance(m.get("content"), list) for m in messages)
    primary = cfg["model"]
    alt = "MiniMax-M4-Highspeed" if primary == "MiniMax-M4" else "MiniMax-M4"
    attempt_models = (
        [primary, alt, primary, alt, primary]
        if has_image
        else [primary, alt, "MiniMax-M3", primary, alt]
    )
    retryable_codes = {408, 429, 500, 502, 503, 504, 520, 522, 524, 529}
    last_err = None

    for attempt_idx, model_name in enumerate(attempt_models):
        payload = {
            "model": model_name,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "reasoning_effort": reasoning_effort,
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            method="POST",
            headers={
                "Authorization": f"Bearer {cfg['api_key']}",
                "Content-Type": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=55) as resp:
                body = json.loads(resp.read().decode("utf-8"))

            choices = body.get("choices") or []
            if not choices:
                raise RuntimeError(f"Unexpected LLM response: {json.dumps(body, ensure_ascii=False)[:300]}")
            msg = choices[0].get("message") or {}
            content = (msg.get("content") or "").strip()
            if not content:
                raise RuntimeError(f"Empty content (finish_reason={choices[0].get('finish_reason')})")
            return content
        except urllib.error.HTTPError as http_exc:
            last_err = http_exc
            if http_exc.code in retryable_codes and attempt_idx < len(attempt_models) - 1:
                delay = (0.55 * (1.7 ** attempt_idx)) + random.uniform(0.05, 0.35)
                sys.stdout.write(
                    f"[GlyphOracle] Upstream HTTP {http_exc.code} on {model_name} "
                    f"(attempt {attempt_idx + 1}/{len(attempt_models)}), failing over to {attempt_models[attempt_idx + 1]} in {delay:.2f}s...\n"
                )
                sys.stdout.flush()
                time.sleep(delay)
                continue
            raise RuntimeError(f"Upstream service busy (HTTP {http_exc.code}), please retry in a moment") from http_exc
        except (urllib.error.URLError, socket.timeout, TimeoutError) as net_exc:
            last_err = net_exc
            if attempt_idx < len(attempt_models) - 1:
                delay = 0.7 * (attempt_idx + 1)
                sys.stdout.write(f"[GlyphOracle] Network timeout on {model_name}, retrying {attempt_models[attempt_idx + 1]}...\n")
                sys.stdout.flush()
                time.sleep(delay)
                continue
            raise

    raise RuntimeError(f"All LLM attempts exhausted: {last_err}")


def build_fast_free_prompt(lang: str, category: str, question: str, telemetry: dict, hint_char: str = "", options_note: str = "") -> tuple:
    full_question = f"{question}（备选/背景补充：{options_note}）" if (options_note and question) else (options_note or question)
    cog_diag = analyze_cognitive_telemetry(telemetry, hint_char=hint_char, lang=lang)
    intent_lock = classify_question_intent(full_question, category=category, lang=lang)
    telemetry_summary = json.dumps(telemetry, ensure_ascii=False)
    cog_summary = json.dumps(cog_diag, ensure_ascii=False)
    classical_cue = get_classical_glyph_cues(hint_char, lang=lang)
    is_blind = not full_question.strip()

    if lang == "en":
        system_prompt = (
            "You are the voice of GLYPH ORACLE—an evocative, razor-sharp fusion of Eastern Brushwork Mysticism, Bender-Gestalt Spatial Projection, and Graphomotor Neuroscience.\n"
            "AUDIENCE: Western/Global mobile users writing in molten gold calligraphy brush on a blank frosted obsidian glass altar (zero tracing underlay!).\n"
            "CRITICAL STYLE RULES:\n"
            "  1. ZERO OBSCURE JARGON: Never use untranslated Chinese technical terms like 'Zi-Chu' or 'Gou-Chen'. Frame the character as an ancient Eastern Sacred Sigil (e.g., 山 The Peak, 川 The Flow, 门 The Gate, 口 The Vessel, 心 The Heart, 火 The Spark, 人 The Bond, 木 The Root, 十 The Crossroads).\n"
            "  2. IF MODE IS `FREE_3STROKE`: Behold how their spontaneous freehand strokes summoned an ancient Eastern character whose topology mirrors their drawing! Announce which ancient sigil their hand unconsciously formed in `detected_char` and `pinyin_meaning`, and read every spatial asymmetry.\n"
            "  3. LOCK ONTO THEIR EXACT QUESTION & PIERCE THE EGO: Sentence #1 of `direct_verdict` must answer their exact question decisively (pick the winning option, expose the other person's agenda, or give clear odds—zero hedging!).\n"
            "  4. READ FULL SPATIAL & BRUSH PERSONALITY: Because there was NO tracing template under their finger, read their actual spatial placement in the frame (off-center leaning, tiny guarded scale vs bold full-frame), stroke-length ratios, dry-brush speed streaks (flying-white), unclosed corners, and millisecond ACC conflict pauses.\n"
            "  5. SOUND SCIENTIFICALLY CREDIBLE: Ground `scientific_rationale` in Visual Working-Memory Reconstruction (Bender-Gestalt projection), Semantic Priming, and Anterior Cingulate Cortex (ACC) motor conflict inhibition.\n"
            "  6. Keep internal thinking ultra-brief (<50 words) and output valid JSON immediately (no unescaped inner ASCII double quotes)."
        )
        q_line = (
            full_question
            if not is_blind
            else f"[Cold Projective Reading — user skipped typing and only tapped '{category}'. Deduce their exact unspoken 2-way dilemma from the sigil they chose + where their finger hesitated, and take a clear stand!]"
        )
        schema = """{
  "detected_char": "Single Chinese sigil character drawn",
  "classical_method_tag": "Crisp 2-3 word editorial method tag (e.g. 'Spatial Projection', 'Motor Conflict Tell', 'Boundary Leak')",
  "pinyin_meaning": "Archetype name + sharp visual geometry reading (e.g. 'THE GATE · Wide threshold, guarded right pillar')",
  "verdict_seal": "2-3 word poetic arcane seal stamp for the talisman card (e.g. 'HIDDEN TIDE', 'GILDED THRESHOLD', 'UNSEALED FLAME')",
  "talisman_prophecy": "1 short, enigmatic, poetic Delphic/I-Ching oracle lot prophecy inspired by their glyph—mysterious, evocative, and high-taste so they want to post it on Instagram Stories WITHOUT exposing private details (e.g. 'Three rivers part in silence before the highest peak reveals its gold.').",
  "direct_verdict": "2 razor-sharp, un-hedged plain-English sentences answering their exact question head-on for their private reading (name the winning choice or clear verdict in sentence #1).",
  "oracle_aphorism": "1 punchy psychological insight line for the private reading screen.",
  "telemetry_badges": ["3 short biometric tags from actual data, e.g. '1.4s Conflict Pause', 'Hooked Release', 'Left-Leaning Gravity'"],
  "brush_mirror": "3 incisive plain-English sentences exposing their unspoken fear, attachment, or self-deception from their pause timing, rewrites, and final-stroke release.",
  "glyph_dissection": "3 concrete sentences reading the visual proportions/gaps of how they drew this sigil and mapping each part directly to the real people, money, or options in their question.",
  "scientific_rationale": "2-3 lucid, authoritative sentences explaining the behavioral neuroscience: visual working-memory projection + Anterior Cingulate conflict inhibition.",
  "paywall_teaser": "1 specific cliffhanger naming the exact self-sabotaging move leaked by their final stroke this week, plus the 3-step behavioral protocol locked below."
}"""
        cue_en = f"\n{classical_cue}" if classical_cue else ""
        user_text = (
            f"Domain: {category}\nQuestion: {q_line}\n"
            f"MANDATORY QUESTION-LOCK: {intent_lock['directive']}\n"
            f"Selected Sigil Archetype: {hint_char or 'Freehand'}{cue_en}\n"
            f"Touchscreen Kinematics: {telemetry_summary}\n"
            f"Biometric Pre-Analysis: {cog_summary}\n\n"
            f"Inspect how the user drew the strokes on the canvas and return JSON strictly matching:\n{schema}"
        )
    else:
        system_prompt = (
            "你是一位融通古今的实战派测字宗师兼认知行为与书写神经学专家——既深得《测字秘牒》《字触》《中国古代测字术》『以相字察心为里、以拆字说理为表』的真传，又能用现代认知心理学与书写运动神经学给出令人折服的科学解释。\n"
            "【双重最高准则】：\n"
            "  第一，【直指人心】：一开口就刺破求测者没说出口的侥幸、防御、口是心非或真实软肋！全程说大白话、真判断，严禁故弄玄虚的散文诗、禅意空话或两头堵的巴纳姆废话！\n"
            "  第二，【听上去科学】：严禁鬼神宿命论！所有结论必须既有古法拆字的精妙骨相，又有现代心理学（投射测验、语义启动、反向形成）与书写运动神经学（前扣带回冲突抑制导致顿笔、末笔控制释放、空间客体权重投射）的硬核科学支撑，让最理性挑剔的人听完也拍案叫绝！\n\n"
            f"{CLASSICAL_AND_SCIENTIFIC_DOCTRINE_ZH}\n\n"
            "【极速输出纪律】：内部思考严禁长篇大论（一眼认字定机即直出结果）！只输出合法 JSON（字符串内部请用中文引号『』或「」，不要用未转义英文双引号）。"
        )
        q_line = (
            full_question
            if not is_blind
            else f"【盲测投射：求测者未填文字，仅选领域『{category}』。请直接根据其潜意识写下的字、有心/无心状态、顿笔位置与末笔结穴，铁口直断他此刻正卡在什么具体两难局里！】"
        )
        schema = """{
  "detected_char": "识别出的单个汉字",
  "classical_method_tag": "古法心法短签（如：『观梅·择一锁象』『字触·背离破绽』『对关·末笔结穴』）",
  "pinyin_meaning": "古法骨相拆解一句话（紧扣所问之事拆出主客或意象）",
  "verdict_seal": "四字古雅卦印（印在分享灵签上，要有东方卦签美感与玄机，如：『潜鳞化龙』『破云见月』『敛锋待时』『孤峰独照』）",
  "talisman_prophecy": "【黑金灵签专属谶语】一句简短凝练、极具东方神秘美感与留白意境的古卦签批词（对仗两短句，如『虚檐卸尽方见月，一笔收锋万象开』『暗潮已过三重险，莫向空门问归期』）——紧扣此字意象与吉凶走向，但绝不直白暴露求测者隐私，让人极有发朋友圈/小红书的分享欲！",
  "direct_verdict": "【私密页扣题直断】死死扣住用户原问题第一句直接说大白话拍板！（问『哪个能赚』就直接点明哪类/哪个创意能赚并淘汰另一个；问『能不能』直接给成算几成），2句干脆利落的话，严禁答非所问。",
  "oracle_aphorism": "1句给求测者自己看的扎心人性洞察短句",
  "telemetry_badges": ["3个实测笔迹与神经运动短标签，如：'第4笔冲突抑制1.5s'、'末笔勾陈回钩'、'上宽压下'"],
  "brush_mirror": "3句大白话：紧扣所问之事，结合『字义与笔势背离』『有心/无心』『顿笔位置』『末笔结穴』与图中笔迹破绽，直接捅破他没明说的真实顾虑、偏向或侥幸。",
  "glyph_dissection": "3句大白话：用《字触》《测字秘牒》拆字法（偏旁取象、主客大小占比、对关头尾或差一笔成某字），把每个部件严丝合缝对应到所问之事的具体选项、商业模式、人物或卡点。",
  "scientific_rationale": "2~3句清晰通俗的现代科学解释：结合视觉记忆空间投射、语义启动与前扣带回（ACC）冲突抑制微动作，说明为何写下此字与笔势客观显影了他潜意识已算出的最优解或核心阻力。",
  "paywall_teaser": "1句紧扣原问题的悬念钩子：点出从末笔看未来7天最易踩的反作用错误，以及『合字开方』缺的那关键一笔。"
}"""
        cue_block = f"\n{classical_cue}" if classical_cue else ""
        user_text = (
            f"所问领域：{category}\n"
            f"求测者原问题：{q_line}\n"
            f"{intent_lock['directive']}{cue_block}\n"
            f"描摹提示字：{hint_char or '无（自由手写）'}\n"
            f"实测笔迹运动学数据：{telemetry_summary}\n"
            f"认知神经与古法触机预诊断：{cog_summary}\n\n"
            f"请仔细审视手写字图像（注意笔画长短比例、间距、粘连、封口开合与末笔走向），确保每一栏都100%紧扣『{q_line}』作答，严格按此 JSON 输出：\n{schema}"
        )

    return system_prompt, user_text


def build_deep_guidance_prompt(lang: str, category: str, question: str, free_reading: dict, telemetry: dict) -> list:
    detected_char = (free_reading.get("detected_char") or "").strip()
    classical_cue = get_classical_glyph_cues(detected_char, lang=lang)
    intent_lock = classify_question_intent(question, category=category, lang=lang)
    ctx = json.dumps(
        {
            "category": category,
            "question": question,
            "detected_char": detected_char,
            "classical_method_tag": free_reading.get("classical_method_tag"),
            "direct_verdict": free_reading.get("direct_verdict"),
            "brush_mirror": free_reading.get("brush_mirror"),
            "glyph_dissection": free_reading.get("glyph_dissection"),
            "scientific_rationale": free_reading.get("scientific_rationale"),
            "telemetry": telemetry,
        },
        ensure_ascii=False,
    )
    if lang == "en":
        sys_msg = (
            "You are delivering the PAID Stage-2 'Behavioral Action Protocol' for GLYPH ORACLE (Western/Global mobile user). "
            "Zero generic self-help clichés ('communicate openly', 'reflect deeply' are BANNED). Zero obscure Chinese terms. "
            "Give concrete, counter-intuitive behavioral moves testable within 48h–7d, anchored directly in their exact question and how they drew their sigil. Keep internal thinking <40 words and output valid JSON only."
        )
        schema = """{
  "core_shift": "2 blunt, counter-intuitive sentences shifting their focus from the fake surface problem to the real leverage point.",
  "three_actions": [
    {"title": "48-Hour Micro-Test", "detail": "One specific, low-risk real-world move or exact word-for-word text/pitch to send right now."},
    {"title": "Boundary / Subtraction", "detail": "The specific draining effort or over-explaining habit to cut immediately."},
    {"title": "7-Day Litmus Signal", "detail": "One objective external signal within 7-14 days that tells them decisively to double down or walk away."}
  ],
  "taboo": "The #1 impulsive mistake leaked by their final stroke—and the exact backfire it causes.",
  "timing_window": "Concrete behavioral pacing & decision checkpoint over the next 3 to 14 days."
}"""
        user_p = f"Stage-1 Context: {ctx}\n{classical_cue}\n{intent_lock['directive']}\n\nReturn JSON strictly matching:\n{schema}"
        return [
            {"role": "system", "content": sys_msg},
            {"role": "user", "content": user_p},
        ]
    else:
        sys_msg = (
            "你正在为已解锁深度卷轴的求测者开具【古法合字开方 × 行为决策科学处方】。\n"
            "核心技法：必须运用《字触·廋部》与《测字秘牒·添减笔法》的【合字开方】——明确指出他写的这个字『添上一笔/减去一笔/换一偏旁』会变成什么新字，以此作为认知重构的视觉锚点，给出极度具体、反常识、可立即执行的现实动作！\n"
            "【严禁出现】“多沟通、保持冷静、做好规划、顺其自然”等正确的废话！内部思考极简，立即输出合法 JSON（内部引用请用『』或「」）。"
        )
        schema = """{
  "core_shift": "2~3句直白狠话：先点明将他所写之字如何『添/减一笔或挪位』化为破局新字，再告诉他把精力从哪个假问题撤回、改打哪个真七寸！",
  "three_actions": [
    {"title": "第一步（48小时微测试）", "detail": "立刻能做的一个极具体低成本动作，或直接给一句能原样发出去试探虚实的话术。"},
    {"title": "第二步（减笔止损/立边界）", "detail": "对应字中多余或粘连的那一笔，立刻停掉哪个吃力不讨好、自降身价的动作。"},
    {"title": "第三步（客观验真信号）", "detail": "接下来7~14天只盯哪一个可量化的客观反馈信号——出现就果断压上，不出现立刻抽身。"}
  ],
  "taboo": "结合最后一笔的破绽，直接点名他这几天最容易手痒去做、但一做必坏局的具体蠢动作。",
  "timing_window": "结合《字触》显隐笔画数/结构三段法与现实行为观察周期，给出具体到天数或节点的节奏建议。"
}"""

    cue_line = f"\n{classical_cue}\n{intent_lock['directive']}"
    return [
        {"role": "system", "content": sys_msg},
        {"role": "user", "content": f"初断上下文：{ctx}{cue_line}\n\n请紧扣求测者原问题，严格按此 JSON 输出深度处方：\n{schema}"},
    ]


def build_followup_prompt(lang: str, context_data: dict, followup_question: str) -> list:
    if lang == "en":
        sys_msg = (
            "You are the blunt Chinese Glyph Oracle answering a paid 1-on-1 follow-up. "
            "Tie your answer directly to the character they wrote, give a clear yes/no or concrete script/action in 3-4 punchy sentences. Zero fluff."
        )
    else:
        sys_msg = (
            "你是刚才批字的实战派测字先生，回答用户的付费追问。"
            "要求：全说大白话！第一句先直接回答他的问题（能/不能/该怎么回），再紧扣他刚才写的那个字的偏旁或笔势点透原因，最后给一句马上能照着做的话术或动作。简短有力，严禁正确的废话。"
        )

    ctx_str = json.dumps(context_data, ensure_ascii=False)
    return [
        {"role": "system", "content": sys_msg},
        {"role": "user", "content": f"测字上下文：{ctx_str}\n\n求测者追问：{followup_question}"},
    ]


def ensure_deep_guidance_generated(reading_id: str) -> dict:
    """Ensure Stage-2 deep_guidance exists in SQLite for `reading_id` and return it."""
    rec = STORE.get_reading(reading_id, include_locked_deep=True)
    if not rec:
        return {}
    if rec.get("deep_guidance"):
        return rec["deep_guidance"]

    q = rec.get("question") or ""
    opt = rec.get("options_note") or ""
    full_q = f"{q}（备选/背景补充：{opt}）" if (opt and q) else (opt or q)
    messages = build_deep_guidance_prompt(
        rec["lang"],
        rec["category"] or "事业抉择",
        full_q,
        rec["reading"],
        rec["telemetry"],
    )
    raw_reply = call_llm_chat(messages, temperature=0.6, max_tokens=8192, reasoning_effort="low")
    parsed = strip_think_and_extract_json(raw_reply)
    STORE.save_deep_guidance(reading_id, parsed)
    return parsed


class GlyphOracleHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        sys.stdout.write(f"[GlyphOracle] {self.address_string()} - {fmt % args}\n")
        sys.stdout.flush()

    def _client_ip(self) -> str:
        xff = (self.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
        return xff or (self.headers.get("X-Real-IP") or "").strip() or self.client_address[0]

    def _client_id(self, body: dict = None) -> str:
        cid = (self.headers.get("X-Client-Id") or "").strip()
        if not cid and isinstance(body, dict):
            cid = str(body.get("client_id") or "").strip()
        return cid[:64] or "anon"

    def _public_base_url(self) -> str:
        env = load_app_env()
        configured = (env.get("PUBLIC_BASE_URL") or "").strip().rstrip("/")
        if configured:
            return configured
        proto = (self.headers.get("X-Forwarded-Proto") or "http").split(",")[0].strip()
        host = (self.headers.get("Host") or f"{get_lan_ip()}:8765").strip()
        if host.startswith("127.0.0.1") or host.startswith("localhost"):
            lan = get_lan_ip()
            if lan and lan != "127.0.0.1":
                port_part = host.split(":", 1)[1] if ":" in host else "8765"
                host = f"{lan}:{port_part}"
        return f"{proto}://{host}"

    def _build_share_info(self, reading_id: str, market: str) -> tuple:
        base = self._public_base_url()
        suffix = "&market=global" if market == "global" else ""
        share_url = f"{base}/?ref={reading_id}{suffix}"
        return share_url, generate_qr_matrix(share_url)

    def _check_admin_auth(self, query_params: dict) -> bool:
        hdr = (self.headers.get("X-Admin-Token") or "").strip()
        qp = (query_params.get("key", [""])[0] or "").strip()
        token = hdr or qp
        return bool(token) and token == ADMIN_TOKEN

    def _send_json(self, status: int, data: dict):
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def _send_text(self, status: int, text: str, content_type: str = "text/plain; charset=utf-8"):
        raw = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _read_raw_body(self, max_bytes: int = 15 * 1024 * 1024) -> bytes:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0 or length > max_bytes:
            raise ValueError("Invalid payload size")
        return self.rfile.read(length)

    def _read_json_body(self) -> dict:
        return json.loads(self._read_raw_body().decode("utf-8"))

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        qparams = urllib.parse.parse_qs(parsed_url.query)

        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        if path == "/api/health":
            cfg = load_llm_config()
            env = load_app_env()
            return self._send_json(
                200,
                {
                    "status": "ok",
                    "version": "v3-production",
                    "model": cfg["model"],
                    "has_api_key": bool(cfg["api_key"]),
                    "payments": get_payment_capabilities(env),
                },
            )

        if path == "/api/config":
            env = load_app_env()
            cid = self._client_id()
            active_pass = STORE.get_active_pass(cid)
            return self._send_json(
                200,
                {
                    "ok": True,
                    "payments": get_payment_capabilities(env),
                    "active_pass": active_pass,
                    "public_base_url": self._public_base_url(),
                },
            )

        if path.startswith("/api/reading/"):
            rid = path.split("/api/reading/", 1)[1].strip("/")
            rec = STORE.get_reading(rid, include_locked_deep=False)
            if not rec:
                return self._send_json(404, {"ok": False, "error": "Reading not found"})
            share_url, qr_matrix = self._build_share_info(rid, rec["market"])
            rec["share_url"] = share_url
            rec["qr_matrix"] = qr_matrix
            return self._send_json(200, {"ok": True, "record": rec})

        if path == "/api/pay/status":
            order_id = (qparams.get("order_id", [""])[0] or "").strip()
            session_id = (qparams.get("session_id", [""])[0] or "").strip()
            if not order_id:
                return self._send_json(400, {"ok": False, "error": "Missing order_id"})
            order = STORE.get_order(order_id)
            if not order:
                return self._send_json(404, {"ok": False, "error": "Order not found"})

            # Synchronous Stripe or Xunhupay redirect verification
            if order["status"] != "paid":
                env = load_app_env()
                try:
                    if session_id and order["provider"] == "stripe":
                        paid, verified_oid = verify_stripe_session(env, session_id)
                        if paid and (not verified_oid or verified_oid == order_id):
                            order = STORE.mark_order_paid(order_id, external_id=session_id)
                            STORE.log_event(
                                "payment_success",
                                market=order["market"],
                                client_id=order["client_id"],
                                reading_id=order["reading_id"],
                                meta={"provider": "stripe", "plan": order["plan"]},
                            )
                    elif order["provider"] == "xunhupay" and query_xunhupay_order(env, order_id):
                        order = STORE.mark_order_paid(order_id, external_id="xunhupay_query")
                        STORE.log_event(
                            "payment_success",
                            market="cn",
                            client_id=order["client_id"],
                            reading_id=order["reading_id"],
                            meta={"provider": "xunhupay_query", "plan": order["plan"]},
                        )
                except Exception:
                    traceback.print_exc()

            is_paid = order["status"] == "paid"
            deep = None
            if is_paid:
                deep = ensure_deep_guidance_generated(order["reading_id"])
            return self._send_json(
                200,
                {
                    "ok": True,
                    "paid": is_paid,
                    "order_id": order_id,
                    "reading_id": order["reading_id"],
                    "plan": order["plan"],
                    "deep_guidance": deep,
                },
            )

        if path == "/api/admin/stats":
            if not self._check_admin_auth(qparams):
                return self._send_json(401, {"ok": False, "error": "Unauthorized admin token"})
            days = int((qparams.get("days", ["30"])[0] or "30"))
            env = load_app_env()
            return self._send_json(
                200,
                {
                    "ok": True,
                    "payments": get_payment_capabilities(env),
                    "public_base_url": self._public_base_url(),
                    "stats": STORE.get_analytics_summary(days=days),
                },
            )

        if path == "/admin":
            file_path = STATIC_DIR / "admin.html"
        elif path == "/" or path == "":
            file_path = STATIC_DIR / "index.html"
        else:
            rel = path.lstrip("/")
            file_path = (STATIC_DIR / rel).resolve()
            if not str(file_path).startswith(str(STATIC_DIR.resolve())):
                self.send_error(403, "Forbidden")
                return

        if not file_path.exists() or not file_path.is_file():
            self.send_error(404, "Not Found")
            return

        mime, _ = mimetypes.guess_type(str(file_path))
        content = file_path.read_bytes()
        self.send_response(200)
        is_text = (mime or "").startswith("text/") or str(file_path).endswith(".js")
        self.send_header(
            "Content-Type",
            f"{mime or 'application/octet-stream'}; charset=utf-8" if is_text else (mime or "application/octet-stream"),
        )
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        qparams = urllib.parse.parse_qs(parsed_url.query)

        # Lightweight Funnel Analytics Beacon
        if path == "/api/track":
            try:
                body = self._read_json_body()
                ev = str(body.get("event") or "").strip()[:48]
                if ev:
                    STORE.log_event(
                        event_name=ev,
                        market=str(body.get("market") or "")[:16],
                        client_id=self._client_id(body),
                        reading_id=str(body.get("reading_id") or "")[:24],
                        ref_id=str(body.get("ref_id") or "")[:24],
                        meta=body.get("meta") if isinstance(body.get("meta"), dict) else {},
                    )
                return self._send_json(200, {"ok": True})
            except Exception:
                return self._send_json(200, {"ok": True})

        # Stage 1: Fast Free Tier + SQLite Persistence + Anti-Abuse Rate Limit
        if path == "/api/divine":
            try:
                body = self._read_json_body()
                env = load_app_env()
                client_id = self._client_id(body)
                ip_hash = STORE.hash_ip(self._client_ip())

                lang = body.get("lang", "zh")
                market = body.get("market") or ("global" if lang == "en" else "cn")
                category = (body.get("category") or "事业抉择").strip()
                question = (body.get("question") or "").strip()
                options_note = (body.get("options_note") or "").strip()
                image_data_url = (body.get("image") or "").strip()
                pure_art_png = (body.get("pure_art") or image_data_url).strip()
                telemetry = body.get("telemetry") or {}
                hint_char = (body.get("hint_char") or "").strip()
                ref_id = (body.get("ref_id") or "").strip()[:24]

                if not image_data_url.startswith("data:image/"):
                    return self._send_json(400, {"ok": False, "error": "Missing handwritten image data"})

                daily_limit = int(env.get("FREE_DAILY_LIMIT_PER_USER") or "8")
                hourly_cap = int(env.get("GLOBAL_HOURLY_CAP") or "180")
                allowed, msg_zh, msg_en = STORE.check_rate_limit(
                    client_id=client_id,
                    ip_hash=ip_hash,
                    daily_user_limit=daily_limit,
                    global_hourly_cap=hourly_cap,
                )
                if not allowed:
                    return self._send_json(
                        429,
                        {"ok": False, "rate_limited": True, "error": msg_en if lang == "en" else msg_zh},
                    )

                sys_prompt, user_text = build_fast_free_prompt(
                    lang=lang,
                    category=category,
                    question=question,
                    telemetry=telemetry,
                    hint_char=hint_char,
                    options_note=options_note,
                )

                messages = [
                    {"role": "system", "content": sys_prompt},
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": user_text},
                            {"type": "image_url", "image_url": {"url": image_data_url}},
                        ],
                    },
                ]

                raw_reply = call_llm_chat(messages, temperature=0.6, max_tokens=8192, reasoning_effort="low")
                parsed = strip_think_and_extract_json(raw_reply)

                created = STORE.create_reading(
                    client_id=client_id,
                    ip_hash=ip_hash,
                    market=market,
                    lang=lang,
                    category=category,
                    question=question,
                    options_note=options_note,
                    hint_char=hint_char,
                    pure_art_png=pure_art_png,
                    telemetry=telemetry,
                    free_reading=parsed,
                    ref_id=ref_id,
                )
                rid = created["reading_id"]
                share_url, qr_matrix = self._build_share_info(rid, market)

                STORE.log_event(
                    "divine_complete",
                    market=market,
                    client_id=client_id,
                    reading_id=rid,
                    ref_id=ref_id,
                    meta={"char": parsed.get("detected_char"), "auto_unlocked": created["is_unlocked"]},
                )

                return self._send_json(
                    200,
                    {
                        "ok": True,
                        "reading_id": rid,
                        "is_unlocked": created["is_unlocked"],
                        "unlock_plan": created["unlock_plan"],
                        "share_url": share_url,
                        "qr_matrix": qr_matrix,
                        "reading": parsed,
                    },
                )
            except Exception as exc:
                traceback.print_exc()
                return self._send_json(500, {"ok": False, "error": str(exc)})

        # Stage 2: Background Pre-fetched Deep Guidance (Stored securely on server until unlocked!)
        if path == "/api/deep":
            try:
                body = self._read_json_body()
                reading_id = (body.get("reading_id") or "").strip()

                if reading_id:
                    rec = STORE.get_reading(reading_id, include_locked_deep=True)
                    if not rec:
                        return self._send_json(404, {"ok": False, "error": "Reading not found"})
                    parsed = rec["deep_guidance"] or ensure_deep_guidance_generated(reading_id)
                    if rec["is_unlocked"]:
                        return self._send_json(200, {"ok": True, "ready": True, "locked": False, "deep_guidance": parsed})
                    return self._send_json(200, {"ok": True, "ready": True, "locked": True})

                # Stateless fallback if no reading_id supplied
                lang = body.get("lang", "zh")
                category = (body.get("category") or "事业抉择").strip()
                question = (body.get("question") or "").strip()
                options_note = (body.get("options_note") or "").strip()
                full_q = f"{question}（备选/背景补充：{options_note}）" if (options_note and question) else (options_note or question)
                free_reading = body.get("free_reading") or {}
                telemetry = body.get("telemetry") or {}
                messages = build_deep_guidance_prompt(lang, category, full_q, free_reading, telemetry)
                raw_reply = call_llm_chat(messages, temperature=0.6, max_tokens=8192, reasoning_effort="low")
                parsed = strip_think_and_extract_json(raw_reply)
                return self._send_json(200, {"ok": True, "ready": True, "locked": False, "deep_guidance": parsed})
            except Exception as exc:
                traceback.print_exc()
                return self._send_json(500, {"ok": False, "error": str(exc)})

        # Payment Checkout Creation (Stripe / Creem / Lemon Squeezy / Xunhupay / Code Shop / Sandbox)
        if path == "/api/pay/create":
            try:
                body = self._read_json_body()
                env = load_app_env()
                client_id = self._client_id(body)
                reading_id = (body.get("reading_id") or "").strip()
                market = "global" if body.get("market") == "global" else "cn"
                plan = "pass" if body.get("plan") == "pass" else "single"
                is_mobile = bool(body.get("is_mobile", True))

                if not reading_id or not STORE.get_reading(reading_id):
                    return self._send_json(404, {"ok": False, "error": "Reading session not found"})

                plan_info = PLAN_CATALOG[(market, plan)]
                caps = get_payment_capabilities(env)
                provider = caps["global_provider"] if market == "global" else caps["cn_provider"]

                STORE.log_event(
                    "paywall_click",
                    market=market,
                    client_id=client_id,
                    reading_id=reading_id,
                    meta={"plan": plan, "provider": provider},
                )

                if provider == "redeem_only":
                    return self._send_json(
                        200,
                        {
                            "ok": True,
                            "mode": "redeem_only",
                            "message": (
                                "Please enter your activation code below to unseal."
                                if market == "global"
                                else "请输入您的启封口令码解锁深度秘卷"
                            ),
                        },
                    )

                if provider == "code_shop":
                    shop_url = caps["cn_pass_code_url"] if plan == "pass" else caps["cn_single_code_url"]
                    return self._send_json(
                        200,
                        {
                            "ok": True,
                            "mode": "code_shop",
                            "buy_code_url": shop_url,
                        },
                    )

                order_id = STORE.create_order(
                    reading_id=reading_id,
                    client_id=client_id,
                    market=market,
                    plan=plan,
                    provider=provider,
                    amount_display=plan_info["display"],
                    amount_cents=plan_info["amount_cents"],
                    currency=plan_info["currency"],
                )
                public_base = self._public_base_url()

                if provider == "stripe":
                    res = create_stripe_checkout(env, order_id, reading_id, plan_info, public_base)
                    return self._send_json(200, {"ok": True, "order_id": order_id, **res})

                if provider == "creem":
                    res = create_creem_checkout(env, order_id, reading_id, plan, public_base)
                    return self._send_json(200, {"ok": True, "order_id": order_id, **res})

                if provider == "lemonsqueezy":
                    res = create_lemonsqueezy_checkout(env, order_id, reading_id, plan)
                    return self._send_json(200, {"ok": True, "order_id": order_id, **res})

                if provider == "xunhupay":
                    res = create_xunhupay_checkout(env, order_id, reading_id, plan_info, public_base, is_mobile=is_mobile)
                    return self._send_json(200, {"ok": True, "order_id": order_id, **res})

                # Sandbox Preview Mode (before live merchant keys are added)
                STORE.mark_order_paid(order_id, external_id="sandbox_preview")
                STORE.log_event(
                    "payment_success",
                    market=market,
                    client_id=client_id,
                    reading_id=reading_id,
                    meta={"provider": "sandbox", "plan": plan},
                )
                deep = ensure_deep_guidance_generated(reading_id)
                return self._send_json(
                    200,
                    {
                        "ok": True,
                        "mode": "unlocked",
                        "provider": "sandbox",
                        "order_id": order_id,
                        "plan": plan,
                        "deep_guidance": deep,
                        "active_pass": STORE.get_active_pass(client_id),
                    },
                )
            except Exception as exc:
                traceback.print_exc()
                return self._send_json(500, {"ok": False, "error": str(exc)})

        # Redeem Activation Code (Xiaohongshu / WeChat / KOL / VIP)
        if path == "/api/pay/redeem":
            try:
                body = self._read_json_body()
                client_id = self._client_id(body)
                reading_id = (body.get("reading_id") or "").strip()
                code = (body.get("code") or "").strip()
                market = "global" if body.get("market") == "global" else "cn"

                if not reading_id or not code:
                    return self._send_json(400, {"ok": False, "error": "Missing code or reading_id"})

                ok, msg, plan = STORE.redeem_code_unlock(code, reading_id, client_id, market)
                if not ok:
                    return self._send_json(400, {"ok": False, "error": msg})

                STORE.log_event(
                    "payment_success",
                    market=market,
                    client_id=client_id,
                    reading_id=reading_id,
                    meta={"provider": "redeem", "plan": plan, "code": code[:4]},
                )
                deep = ensure_deep_guidance_generated(reading_id)
                return self._send_json(
                    200,
                    {
                        "ok": True,
                        "mode": "unlocked",
                        "plan": plan,
                        "deep_guidance": deep,
                        "active_pass": STORE.get_active_pass(client_id),
                    },
                )
            except Exception as exc:
                traceback.print_exc()
                return self._send_json(500, {"ok": False, "error": str(exc)})

        # Payment Webhooks (Stripe, Xunhupay / 虎皮椒, Creem, Lemon Squeezy)
        if path == "/api/webhooks/stripe":
            try:
                env = load_app_env()
                raw = self._read_raw_body(max_bytes=2 * 1024 * 1024)
                sig = self.headers.get("Stripe-Signature") or ""
                event = verify_stripe_webhook(raw, sig, env.get("STRIPE_WEBHOOK_SECRET", ""))
                if event.get("type") == "checkout.session.completed":
                    obj = (event.get("data") or {}).get("object") or {}
                    oid = (obj.get("metadata") or {}).get("order_id") or obj.get("client_reference_id")
                    if oid:
                        order = STORE.mark_order_paid(oid, external_id=obj.get("id", ""))
                        STORE.log_event(
                            "payment_success",
                            market=order["market"],
                            client_id=order["client_id"],
                            reading_id=order["reading_id"],
                            meta={"provider": "stripe_webhook", "plan": order["plan"]},
                        )
                return self._send_json(200, {"received": True})
            except Exception as exc:
                return self._send_json(400, {"error": str(exc)})

        if path == "/api/webhooks/xunhupay":
            try:
                env = load_app_env()
                raw = self._read_raw_body(max_bytes=1024 * 1024).decode("utf-8")
                form = {k: v[0] for k, v in urllib.parse.parse_qs(raw, keep_blank_values=True).items()}
                ok, oid = verify_xunhupay_webhook(form, env.get("XUNHUPAY_APPSECRET", ""))
                if ok and oid:
                    order = STORE.mark_order_paid(oid, external_id=form.get("transaction_id", ""))
                    STORE.log_event(
                        "payment_success",
                        market="cn",
                        client_id=order["client_id"],
                        reading_id=order["reading_id"],
                        meta={"provider": "xunhupay", "plan": order["plan"]},
                    )
                    return self._send_text(200, "success")
                return self._send_text(400, "fail")
            except Exception:
                return self._send_text(400, "fail")

        if path in ("/api/webhooks/creem", "/api/webhooks/lemonsqueezy"):
            try:
                env = load_app_env()
                raw = self._read_raw_body(max_bytes=2 * 1024 * 1024)
                # Optional HMAC verification for Lemon Squeezy (X-Signature)
                ls_secret = (env.get("LEMONSQUEEZY_WEBHOOK_SECRET") or "").strip()
                if path.endswith("lemonsqueezy") and ls_secret:
                    import hmac as _hmac
                    import hashlib as _hashlib
                    expected = _hmac.new(ls_secret.encode("utf-8"), raw, _hashlib.sha256).hexdigest()
                    got = (self.headers.get("X-Signature") or "").strip()
                    if not _hmac.compare_digest(expected, got):
                        return self._send_json(401, {"error": "Invalid signature"})
                payload = json.loads(raw.decode("utf-8"))
                oid = (
                    payload.get("request_id")
                    or ((payload.get("object") or {}).get("request_id"))
                    or (((payload.get("meta") or {}).get("custom_data") or {}).get("order_id"))
                )
                if oid:
                    order = STORE.mark_order_paid(oid)
                    STORE.log_event(
                        "payment_success",
                        market=order["market"],
                        client_id=order["client_id"],
                        reading_id=order["reading_id"],
                        meta={"provider": path.rsplit("/", 1)[-1], "plan": order["plan"]},
                    )
                return self._send_json(200, {"received": True})
            except Exception as exc:
                return self._send_json(400, {"error": str(exc)})

        # Stage 3: Paid 1-on-1 Follow-up (Server-verified entitlement & persisted history)
        if path == "/api/followup":
            try:
                body = self._read_json_body()
                reading_id = (body.get("reading_id") or "").strip()
                lang = body.get("lang", "zh")
                context_data = body.get("context") or {}
                followup_q = (body.get("question") or "").strip()
                if not followup_q:
                    return self._send_json(400, {"ok": False, "error": "Empty follow-up question"})

                if reading_id:
                    rec = STORE.get_reading(reading_id, include_locked_deep=True)
                    if not rec:
                        return self._send_json(404, {"ok": False, "error": "Reading not found"})
                    if not rec["is_unlocked"]:
                        return self._send_json(402, {"ok": False, "error": "Unlock Deep Protocol first"})
                    if rec["followup_remaining"] <= 0:
                        return self._send_json(400, {"ok": False, "error": "No follow-up quota remaining"})
                    context_data = {
                        "detected_char": rec["reading"].get("detected_char"),
                        "original_question": rec["question"],
                        "options_note": rec["options_note"],
                        "direct_verdict": rec["reading"].get("direct_verdict"),
                        "brush_mirror": rec["reading"].get("brush_mirror"),
                        "glyph_dissection": rec["reading"].get("glyph_dissection"),
                        "core_shift": (rec["deep_guidance"] or {}).get("core_shift"),
                    }

                messages = build_followup_prompt(lang, context_data, followup_q)
                raw_reply = call_llm_chat(messages, temperature=0.6, max_tokens=4096, reasoning_effort="low")
                cleaned = re.sub(r"<think>[\s\S]*?</think>", "", raw_reply, flags=re.IGNORECASE).strip()

                rem = 1
                if reading_id:
                    rem = STORE.record_followup(reading_id, followup_q, cleaned)
                    STORE.log_event(
                        "followup_ask",
                        market="global" if lang == "en" else "cn",
                        client_id=self._client_id(body),
                        reading_id=reading_id,
                    )

                return self._send_json(200, {"ok": True, "answer": cleaned, "followup_remaining": rem})
            except Exception as exc:
                traceback.print_exc()
                return self._send_json(500, {"ok": False, "error": str(exc)})

        # Admin: Batch Generate Activation / Redeem Codes
        if path == "/api/admin/codes":
            if not self._check_admin_auth(qparams):
                return self._send_json(401, {"ok": False, "error": "Unauthorized admin token"})
            try:
                body = self._read_json_body()
                plan = "pass" if body.get("plan") == "pass" else "single"
                market = body.get("market") if body.get("market") in ("cn", "global", "any") else "cn"
                count = int(body.get("count") or 20)
                note = str(body.get("note") or "")[:80]
                codes = STORE.generate_redeem_codes(plan=plan, market=market, count=count, note=note)
                return self._send_json(200, {"ok": True, "codes": codes})
            except Exception as exc:
                return self._send_json(500, {"ok": False, "error": str(exc)})

        self.send_error(404, "Unknown endpoint")


def get_lan_ip() -> str:
    # Prefer physical Wi-Fi en0 private LAN IP (192.168.x.x / 10.x.x.x) even when VPN is active
    try:
        import subprocess
        out = subprocess.check_output(["ifconfig", "en0"], text=True, timeout=1.5)
        m = re.search(r"\binet\s+(192\.168\.\d+\.\d+|10\.\d+\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b", out)
        if m:
            return m.group(1)
    except Exception:
        pass
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def main():
    if not os.environ.get("SKIP_DNS_CHECK"):
        socket.gethostbyname("api.minimaxi.com")
    port = int(os.environ.get("PORT", "8765"))
    host = os.environ.get("HOST", "0.0.0.0")
    server = ThreadingHTTPServer((host, port), GlyphOracleHandler)
    cfg = load_llm_config()
    caps = get_payment_capabilities(load_app_env())
    print("====================================================")
    print(" 一字触机 · Glyph Oracle v3 (Production Ready) Running")
    print(f" Local URL : http://127.0.0.1:{port}")
    print(f" Phone/LAN : http://{get_lan_ip()}:{port}")
    print(f" Admin URL : http://127.0.0.1:{port}/admin?key={ADMIN_TOKEN}")
    print(f" Model     : {cfg['model']} [reasoning_effort=low]")
    print(f" Payments  : CN={caps['cn_provider']} | Global={caps['global_provider']}")
    print("====================================================", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.server_close()


if __name__ == "__main__":
    main()
