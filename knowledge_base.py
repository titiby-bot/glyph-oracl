#!/usr/bin/env python3
"""
Classical Glyph Divination & Cognitive Graphomotor Knowledge Base (古法测字 × 认知书写科学双引擎知识库)

Synthesizes four foundational works:
  1. 清·程省《测字秘牒》 (十法：装头/接脚/穿心/包笼/破解/添笔/减笔/对关/摘字/观梅；心易六法；取格大法；散格骨格；至理测法)
  2. 《中国古代测字秘传心法》 (含现代形意状态法：笔画冲刺、越界、压迫、破绽触机)
  3. 清·周亮工《字触》 (廋部/外部/晰部/几部/谐部/说部 —— “触者随意所触，不必字之本义；有心加心，无心如字”)
  4. 詹绪佐、朱良志《中国古代测字术》 (学术级心理解构：“以相字察笔迹为里，以拆字说理为表”；书写运动学“心画”；六神末笔结穴；字义与笔势背离)
"""

from datetime import datetime

# 12 Traditional Shichen + Circadian Cognitive State (观梅据时 × 昼夜认知节律)
SHICHEN_MAP = [
    (23, 1, "子时", "夜深水旺·潜意识防御最低，多情绪反刍与隐秘焦虑，所写之字最易暴露白昼掩饰的真实软肋"),
    (1, 3, "丑时", "丑土闭藏·思维处于倦怠与执念交界，落笔多反映悬而未决的沉重牵挂"),
    (3, 5, "寅时", "平旦木生·破晓前焦灼或早起谋划，字象多指向急欲破局的先机"),
    (5, 7, "卯时", "日出东方·清气初升，直觉清澈少伪饰，字势倾向反映真实行动意愿"),
    (7, 9, "辰时", "食时土旺·日常事务启动期，选字多锚定现实利益、职场权责与近期执行抓手"),
    (9, 11, "巳时", "隅中火升·前额叶理性控制最强，若此时仍有顿笔或涂改，必是触及核心利益卡点"),
    (11, 13, "午时", "日中火盛·心气外显、易急躁求快，须防笔势过刚或虎头蛇尾"),
    (13, 15, "未时", "日昳土缓·精力微回落，手部微动作控制放松，末笔最易泄密真实退缩或留恋"),
    (15, 17, "申时", "晡时金肃·决断与权衡窗口，字中左右/上下博弈直接映射现实去留取舍"),
    (17, 19, "酉时", "日入兑金·白昼收官期，易触发得失盘点与人际关系敏感点"),
    (19, 21, "戌时", "黄昏土困·卸下社交面具后的复盘时刻，选字常带补偿心理或未竟之憾"),
    (21, 23, "亥时", "人定水静·感性投射压过理性算计，笔势粘连或停顿直指内心最放不下的人与事"),
]


def get_temporal_context(lang: str = "zh") -> dict:
    now = datetime.now()
    h = now.hour
    shichen, note_zh = "午时", "日中之象，心迹显露"
    for start, end, name, desc in SHICHEN_MAP:
        if start > end:  # 23..1
            if h >= start or h < end:
                shichen, note_zh = name, desc
                break
        elif start <= h < end:
            shichen, note_zh = name, desc
            break

    if lang == "en":
        period = (
            "Late-night low-inhibition rumination window (subconscious defenses lowered)"
            if (h >= 22 or h < 5)
            else "Daytime executive decision window (high prefrontal monitoring)"
            if (8 <= h < 18)
            else "Evening decompression & emotional reflection window"
        )
        return {
            "local_time": now.strftime("%Y-%m-%d %H:%M"),
            "circadian_state": period,
        }
    return {
        "local_time": now.strftime("%Y-%m-%d %H:%M"),
        "shichen": shichen,
        "circadian_state": f"{shichen}（{note_zh}）",
    }


def analyze_cognitive_telemetry(telemetry: dict, hint_char: str = "", lang: str = "zh") -> dict:
    """
    Deterministic <1ms preprocessor translating raw Canvas kinematics into:
      1. Classical 《字触》/《中国古代测字术》 behavioral triggers (有心 vs 无心, 六神末笔结穴, 粘连/疏离)
      2. Modern Cognitive & Graphomotor Neuroscience biomarkers
    """
    hesitation = float(telemetry.get("first_stroke_hesitation_sec") or 1.2)
    longest_pause = float(telemetry.get("longest_pause_sec") or 0.0)
    pause_stroke = telemetry.get("longest_pause_before_stroke")
    rewrites = int(telemetry.get("rewrite_clear_count") or 0)
    undos = int(telemetry.get("stroke_undo_count") or 0)
    mid_slows = int(telemetry.get("mid_stroke_hesitation_count") or 0)
    stroke_count = int(telemetry.get("stroke_count") or 1)
    end_profile = telemetry.get("end_stroke_profile") or ""
    connectivity = telemetry.get("connectivity_profile") or ""
    tremor_level = telemetry.get("tremor_profile") or ""

    # 1. 有心 vs 无心 (《字触·串字案》&《中国古代测字术》高自我监控 vs 自由联想投射)
    is_intentional = (rewrites >= 1) or (undos >= 1) or (hesitation >= 4.2) or bool(hint_char)
    if lang == "en":
        if rewrites > 0 or undos > 0:
            mind_mode = (
                f"HIGH SELF-MONITORING (rewrites={rewrites}, undos={undos}): "
                "Active ego filtering & perfectionist defense—look for the anxiety they tried to edit out."
            )
        elif hesitation >= 4.2:
            mind_mode = (
                f"DELIBERATE COGNITIVE WEIGHING ({hesitation}s pre-touch latency): "
                "High executive conflict before committing finger to screen."
            )
        else:
            mind_mode = (
                f"UNFILTERED SUBCONSCIOUS PROJECTION ({hesitation}s fast start, 0 edits): "
                "Low-defense associative priming straight from instinct."
            )
    else:
        if rewrites > 0 or undos > 0:
            mind_mode = (
                f"【有心书字·高自我监控态】（重写{rewrites}次/撤回{undos}笔）："
                "触发《字触》『有心加心』法则——求测者落笔前经历了自我审查与修饰，越想控制字形或讨好彩头，越暴露内心对失控的防御与不托底。"
            )
        elif hesitation >= 4.2:
            mind_mode = (
                f"【审慎择字·高认知负荷态】（落笔前凝思{hesitation}秒）："
                "大脑前额叶经历多选项权衡后才落笔，所写之字是其反复掂量后的核心心理锚点。"
            )
        elif hint_char:
            mind_mode = (
                f"【借象投射态】（凭直觉点选『{hint_char}』描摹）："
                "在候选字象中第一眼被此字吸引，属于典型的语义启动效应（Semantic Priming），笔势快慢与偏斜更能暴露其潜意识态度。"
            )
        else:
            mind_mode = (
                f"【无心触机·直觉自由联想态】（{hesitation}秒果断落笔，0涂改）："
                "触发《字触》『无心如字』法则——未经意识粉饰的第一直觉投射，字形结构最直接反映真实处境。"
            )

    # 2. 顿笔抑制定位 (ACC Conflict Inhibition)
    if lang == "en":
        pause_diag = (
            f"Peak motor inhibition of {longest_pause}s right before Stroke #{pause_stroke} (mid-stroke micro-stalls: {mid_slows})."
            if pause_stroke and longest_pause >= 0.65
            else f"Continuous motor execution across {stroke_count} strokes without major inter-stroke freeze (mid-stroke stalls: {mid_slows})."
        )
    else:
        if pause_stroke and longest_pause >= 0.65:
            stage_pos = (
                "前段起局处（代表开口破题或迈出第一步的底气）"
                if pause_stroke <= max(2, stroke_count // 3)
                else "末段收官处（代表最终拍板、止损或承担后果的决心）"
                if pause_stroke >= max(3, int(stroke_count * 0.75))
                else "中段核心转换处（代表从表面想法落到真金白银、核心筹码或对方底牌的衔接点）"
            )
            pause_diag = (
                f"第{pause_stroke}笔前出现显著运动抑制（停顿{longest_pause}秒，行笔中途微凝滞{mid_slows}次），"
                f"恰好卡在全字【{stage_pos}】——神经运动学上，触及未决冲突时前扣带回（ACC）会瞬间抑制手部落笔。"
            )
        else:
            pause_diag = (
                f"共{stroke_count}笔一气贯通（最长间隔仅{longest_pause}秒，中途微凝滞{mid_slows}次），"
                "基底神经节运动程序执行流畅，说明心里其实早有倾向，来测字是为了找一个拍板的确认或破局切口。"
            )

    return {
        "is_intentional": is_intentional,
        "mind_mode": mind_mode,
        "pause_diagnosis": pause_diag,
        "end_stroke_profile": end_profile,
        "connectivity_profile": connectivity,
        "tremor_profile": tremor_level,
        "temporal_context": get_temporal_context(lang),
    }


# Authentic Classical Archetypes from 《测字秘牒》(取格/散格/对关) & 《字触》(六部)
CLASSICAL_GLYPH_ARCHETYPES = {
    "问": "《秘牒·门部》门外张口易、门内落口难；门可开可闭，口居中宫，主『话到嘴边留半句，非无路可走，实差推门一问』。",
    "破": "《字触·外部》石乃硬骨定盘，皮乃表层包袱；不破表皮不见真石，主『先破虚面子、后立硬里子』（如《砚》案先破后完）。",
    "止": "《秘牒·散格》止为正字少一顶横（差一步封顶），又为企字去人、步字上半；非真停死，乃『蓄足待发、不可盲冲过界』。",
    "变": "《秘牒》上亦（弯头变脸、恋头）下又（交不加点、收成之手）；心恋旧局（恋去心）而手欲翻盘，成败全在下半截那只『又』手是否果断斩断牵丝。",
    "舍": "《秘牒》人＋舌（或吉上加人）：古字『舍』藏『人、吉、口』，非一无所有，乃『腾出旧屋方容新吉，嘴上说舍、底下口框若紧闭则仍攥着不放』。",
    "道": "《秘牒·辶部》首（头脑主见）＋辶（行动步履）：《秘牒》云『首若无走则道不行』，想得太多（首大）而走之底局促，主脑热脚滞；走底舒展则路自通。",
    "字": "《秘牒》宝盖大屋罩一稚子，《字触·说部》寅头子尾：屋顶（场面/规划/包袱）若画得过宽，则下面『子』（核心单点/真抓手）受压难长，宜缩屋育子。",
    "去": "《字触·何中立断去案》土（旧地盘/沉没成本）＋厶（私心盘算）：若上下粘连或收笔回钩，必是『口言欲去、脚陷旧土，表面想走实则牵绊未断』。",
    "退": "《测字术·赵鼎秦桧同写退案》艮（日＋人，核心利益/对方）＋辶（退步）：看『艮』与『辶』距离——贴得越紧越是假退真恋栈，拉开距离方是真抽身。",
    "好": "《字触·晰部》女＋子并立：勿泥字面吉义！左右若分家疏离则『各怀心思、貌合神离』；左右匀贴方为互补成局；若刻意求好（有心），反露患得患失。",
    "公": "《秘牒·至理测法》『字虽公字，却系分字头、去字脚，内藏一团私心』——合局之中已有分账单干之念，强求表面一团和气反易成讼。",
    "用": "《秘牒·至理测法》外框如门内撑木，末态截角不出头；主『对方或局势正处闭门防守态，硬敲不开，须换侧门切入』。",
    "磨": "《秘牒·至理测法》勿作消磨凶断！乃『历字头、磐字尾，广厦下林石成基』，虽眼下受磨耗之苦，实为立定长久根基之象。",
    "德": "《字触·晰部》双立人（行动/合作者）＋十四＋一心：应期多扣『十四日/四日』，看『十』横是否斜刺双立人（防外部突发摩擦伤及关系）。",
    "心": "《秘牒·散格》心字三点如星拱钩，无倚则悬；单写心字主『思虑过载、缺一事一物落地承载』，添门成闷、添田成思、添相成想（须落木目实证）。",
    "成": "《字触·廋部》『成不成，戊午昭然』——看斜钩与末点是否饱满：缺力则成『戊』（空架无实），戈钩有力一点落定方能收官。",
    "困": "《秘牒·囗部》四围木塞其中：木在框内长不大，越在原框架里死磕越憋屈；拆框出木（跳出既有规则或换场子）方活。",
    "安": "《秘牒·宀部》宝盖护女：求稳有余、破局不足；若宝盖压得太低，则是用『虚假舒适区』困住了行动力。",
}

# Equal-Complexity (3-4 Strokes ONLY) Pictographic Sigils for Non-Chinese Overseas Users
# Eliminates Motor Effort Bias while maximizing Rorschach-style spatial & kinematic projection!
GLOBAL_SIGIL_ARCHETYPES_EN = {
    "山": "SIGIL '山' (THE PEAK · 3 strokes: center vertical spine + left/right flanking ridges). Projective geometry: compare height of center peak (self-assertion/core goal) vs side ridges (external rivals/pressures), and whether the bottom baseline holds steady or tilts.",
    "川": "SIGIL '川' (THE FLOW · 3 parallel vertical streams). Projective geometry: measures alignment of parallel priorities, cashflow/momentum, and emotional boundaries—converging/colliding lines expose entangled priorities; widening gaps expose scattered focus.",
    "门": "SIGIL '门' (THE GATE · 3 strokes: threshold dot + left/right pillars). Projective geometry: width of the opening reveals readiness for new opportunity vs defensive guarding; asymmetric pillars show unequal leverage between self and the other party.",
    "口": "SIGIL '口' (THE VESSEL · 3-4 strokes enclosing an inner space). Projective geometry: classic boundary & commitment test—an unclosed gap leaks resources/secrets or seeks an escape hatch; a cramped tiny box signals self-suppression; a bold sealed square signals control.",
    "心": "SIGIL '心' (THE HEART · 4 strokes: curved cradle + 3 floating sparks). Projective geometry: tests emotional containment—does the bottom curve securely hold the 3 dots, or do the dots fly outside (emotional overwhelm / divided loyalty)?",
    "火": "SIGIL '火' (THE SPARK · 4 strokes: two flanking sparks + central splitting legs). Projective geometry: measures risk appetite, urgency, and chemistry—wide grounded legs signal bold execution; pinched or lopsided strokes expose burnout fear.",
}


def get_classical_glyph_cues(char_text: str, lang: str = "zh") -> str:
    if not char_text:
        return ""
    if char_text == "FREE_3STROKE":
        return (
            "[FREE 3-STROKE INTUITION MODE — NO TEMPLATE USED]: The user drew completely freehand intuitive strokes on a blank canvas with ZERO visual guide! "
            "1) Match the topological geometry of their raw strokes to the closest elemental Chinese pictographic character (e.g., 3 rising/grounded peaks -> 山 Peak; parallel/flowing lines -> 川 Flow; threshold/pillars -> 门 Gate; enclosed loop/box -> 口 Vessel; cradle + sparks -> 心 Heart; crossing/flaring lines -> 火 Spark; branching/leaning -> 人 Bond or 木 Growth; single decisive slash -> 一 Unity; cross -> 十 Crossroads). "
            "2) Treat 100% of their spatial placement (left/right/top/bottom gravity), overall scale (tiny guarded vs huge expansive), stroke length asymmetry, and open gaps as PURE UNFILTERED SUBCONSCIOUS PROJECTION!"
        )
    ch = char_text.strip()[:1]
    if lang == "en":
        if ch in GLOBAL_SIGIL_ARCHETYPES_EN:
            return (
                f"[FLASH-IMPRINT MEMORY MODE — SIGIL '{ch}']: The template vanished into smoke BEFORE they wrote! "
                "They reconstructed this sigil from brief visual memory on a BLANK frosted glass canvas (Bender-Gestalt style), so 100% of scale, off-center placement, stroke-length distortion, and unclosed gaps reflect their true subconscious state!\n"
                f"{GLOBAL_SIGIL_ARCHETYPES_EN[ch]}"
            )
        return ""
    if ch in CLASSICAL_GLYPH_ARCHETYPES:
        return f"【观想瞬隐模式·原典字机参考（{ch}）】（底板落笔前已消散，字形大小、偏正与长短全系求测者真实心画投射）：{CLASSICAL_GLYPH_ARCHETYPES[ch]}"
    return ""


def classify_question_intent(question: str, category: str = "", lang: str = "zh") -> dict:
    """
    Strictly classifies the exact interrogative type of the user's question so the model
    NEVER gives generic off-topic advice and ALWAYS answers the exact thing asked.
    """
    q = (question or "").strip()
    if not q:
        if lang == "en":
            return {
                "type": "BLIND_COLD_READ",
                "directive": f"Seeker typed NO question (domain: {category}). Perform a surgical cold-reading: deduce the exact unspoken 2-way dilemma on their mind right now from the glyph + stroke hesitation, and take a clear side.",
            }
        return {
            "type": "BLIND_COLD_READ",
            "directive": f"求测者未输入文字（仅选领域：{category}）。请直接根据所写之字的偏旁结构与顿笔破绽，铁口盲断他此刻心里正纠结的具体是什么事，并直接给出进退决断！",
        }

    q_lower = q.lower()
    # 1. Selection / "Which one?" / A vs B
    selection_kw = ("哪个", "哪一个", "哪项", "哪种", "哪条", "选哪", "什么创意", "什么项目", "什么生意", "什么方向", "谁更", "还是", "或者", "抑或", "which ", " or ", " vs ")
    if any(k in q_lower for k in selection_kw):
        if lang == "en":
            return {
                "type": "SELECTION_WHICH",
                "directive": (
                    f"CRITICAL QUESTION-LOCK: The user is asking a WHICH-ONE / SELECTION question: '{q}'. "
                    "DO NOT give generic execution advice! "
                    "1) If specific options are mentioned in the question, explicitly NAME the winning option in sentence #1 and eliminate the others. "
                    "2) If options are NOT listed (e.g. 'Which startup idea will make money?'), you MUST deduce and profile the EXACT type of idea/option in their head that wins directly from the glyph's radicals & imagery (e.g., 'Among the ideas on your mind, the money-maker is the ONE centered on [exact domain/mechanism mapped from glyph radicals: e.g. 1-on-1 decision/language/private tool/beverage/etc.], NOT the heavy community/platform idea'). Pinpoint concrete attributes so they immediately know WHICH idea in their list you mean!"
                ),
            }
        return {
            "type": "SELECTION_WHICH",
            "directive": (
                f"【审题死命令——严禁答非所问！】：用户问的是『{q}』——这是一道【多选一 / 锁定具体哪一个】的择一题！"
                "绝对禁止只讲宽泛的『怎么执行/小步快跑』而回避『到底是哪一个』！\n"
                "  ① 若问题中已提到具体备选项（如A还是B），第一句必须指名道姓拍板选哪一个、淘汰哪一个！\n"
                "  ② 若用户只问『哪个创意能赚钱/选哪个方向』而没列出清单，你必须运用《测字秘牒·观梅象物》与语义启动投射原理，直接从他手写字的【偏旁物象与结构属性】精准画像并锁定他脑海里最能赚钱的那一个创意！（例如：字带口/言/心/门/文→锁定『一对一咨询、情绪解惑、文字/语音交互或私密决策工具类创意』；字带水/木/火/皿→锁定『线下饮品/实体消费/高频日常体验类创意』；字带贝/金/刀→锁定『直接帮人省钱算账或交易抽成类工具』；宝盖/框包单子→锁定『极轻单人闭环小工具，排除掉重度拉新做社区的创意』）。必须在第一句就把【能赚钱的那个创意长什么样、靠什么收钱】和【赚不到钱该淘汰的那个创意长什么样】直接点名对号入座！"
            ),
        }

    # 2. Timing / "When?"
    timing_kw = ("什么时候", "何时", "多久", "几月", "哪天", "近期能", "今年能", "when ", "how soon", "how long")
    if any(k in q_lower for k in timing_kw):
        return {
            "type": "TIMING_WHEN",
            "directive": (
                f"【审题死命令】：用户问的是时间与节点『{q}』！第一句必须直接给出明确的时间窗口/快慢结论（结合字中显隐笔画数与结构三段进退），绝不回避时间！"
                if lang != "en"
                else f"CRITICAL QUESTION-LOCK: User asks WHEN ('{q}'). Sentence #1 must give a concrete timeframe/window anchored in stroke structure."
            ),
        }

    # 3. Other person's motive / trustworthiness
    motive_kw = ("怎么想", "什么想法", "真心", "态度", "靠谱", "骗", "能信", "喜欢我", "在乎", "think of me", "trust", "true intention")
    if any(k in q_lower for k in motive_kw):
        return {
            "type": "MOTIVE_READ",
            "directive": (
                f"【审题死命令】：用户问的是识人窥心『{q}』！第一句必须直接揭穿对方的真实底牌、算盘与态度（是真心投入、权衡观望还是画饼利用），并用字中主客部件占比做铁证！"
                if lang != "en"
                else f"CRITICAL QUESTION-LOCK: User asks about the OTHER PARTY's true motive ('{q}'). Sentence #1 must expose their exact real agenda using radical power balance."
            ),
        }

    # 4. Default: Viability / Action / Outcome
    return {
        "type": "DIRECT_OUTCOME",
        "directive": (
            f"【审题死命令】：紧扣用户原问题『{q}』逐字作答！第一句必须正面回答他问的核心诉求（能成不能成、能赚不能赚、该进还是该退），每一段拆字都必须扣回『{q}』本身，严禁套用万能模板！"
            if lang != "en"
            else f"CRITICAL QUESTION-LOCK: Answer the exact question '{q}' head-on in sentence #1. Every paragraph must tie directly back to '{q}'."
        ),
    }


# Compact, high-density Classical Synthesis injected into System Prompt (distilled from all 4 books)
CLASSICAL_AND_SCIENTIFIC_DOCTRINE_ZH = """
【四书断字心髓（以相字察心为里，以拆字说理为表——严禁迷信黑话，直击人性与现实博弈）】：
1. 字义与笔势背离（最高优先级·《中国古代测字术》）：若写『断/舍/去/退/止』等抽身字，笔势却粘连回钩或部件紧贴（秦桧写退、何中立断去）→ 直戳“嘴上想断，潜意识还死抓旧筹码”；若写讨彩头吉字，笔势却涂改、萎缩或尾尖泄气 → 直戳“用表面乐观掩饰心虚（反向形成）”。
2. 六神末笔结穴：“起笔可伪装，末笔必泄密！”青龙舒展=心意已决；白虎起阔尾尖=开局猛收尾虚；勾陈转折回钩=临门瞻前顾后；螣蛇盘绕=反复内耗；玄武短敛=留有后手。
3. 《字触》活触机：破除字面好坏（『好』可拆女与子各散；『磨』乃历头磐尾成基；『公』乃分头去脚藏私心）。有心涂改则加『心』参断，无心直写直取本真。手写破绽（少笔/未封口/歪斜/草化误似他字）即潜意识真机。左/上为现状与己方，右/下为结局与对方，面积大小直接定谁占主导、谁受挤压。
4. 《测字秘牒》对关与差一笔：拆出头尾张力，或指出“离某圆满字只差哪一笔/多哪一笔累赘”。
5. 科学可信度铁律：严禁宿命鬼神词！用①语义启动与罗夏投射（压力下大脑自动检索与核心焦虑/最优解同构的汉字）、②书写运动神经学（前扣带回ACC冲突抑制导致某笔前卡顿，末笔控制释放暴露真实进退）、③具身空间权重投射，给出冷静、通俗、令人信服的科学解释。
""".strip()

CLASSICAL_AND_SCIENTIFIC_DOCTRINE_EN = """
[CORE SYNTHESIS OF 4 CLASSICAL MANUALS + MODERN COGNITIVE SCIENCE]:
1. Dual-Track Mechanism (Zhan & Zhu, *Ancient Chinese Glyph Divination*):
   - **Incongruence Detection (Top Priority!)**: Contrast the *semantic intent* of the chosen character against their *actual graphomotor telemetry*. E.g., writing a character meaning 'let go / leave / break' with hooked, overlapping, cramped strokes = rational mind wants out, subconscious is still clinging; writing a 'lucky / win' character with rewrites, shrinking scale, or weak tapering end-stroke = defensive overcompensation masking deep doubt.
   - **End-Stroke Release ('Mo-Bi Jie-Xue' / Six-Spirit Finale)**: Opening strokes are consciously staged; the FINAL stroke leaks true intent as motor inhibition drops (expansive upward sweep = resolved action; wide-to-thin taper = bravado running out of fuel; hooked/stalled corner = last-minute cold feet; winding curve = anxious rumination).
2. Zhou Lianggong's *Zi Chu* (Living Trigger):
   - Break dictionary literalism: an auspicious-looking glyph can split into isolation, while a harsh glyph like 'grind (磨)' reveals rock-solid foundation ('stone + forest under shelter').
   - **Intentional ('You-Xin') vs Spontaneous ('Wu-Xin')**: Rewrites/undos/long pre-ink delay mean high ego self-monitoring—mentally add 'heart/anxiety (心)' to the glyph; fast zero-rewrite ink is pure associative projection.
   - **Spatial Power Dynamics & Timeline**: Top/Left = origin & current self; Bottom/Right = outcome & other party. Compare actual drawn size/compression of each part to expose who holds leverage and who feels squeezed. Spot visual slips (missing stroke, unclosed box, looking like another character).
3. **Scientific Credibility Rule (Zero Superstition)**:
   - Never use fatalistic superstition or mystical jargon. Ground insights cleanly in **Semantic Priming & Projective Psychology** (why stress activated this specific character), **Graphomotor Kinematics / ACC Conflict Inhibition** (why hesitation hit right before stroke N and how the final stroke released), and **Gestalt Cognitive Restructuring**.
""".strip()
