(() => {
  "use strict";

  const MARKET_CONFIG = {
    cn: {
      lang: "zh",
      brandTitle: "一 字 触 机",
      coverEyebrow: "东方古法字触 × 书写微动作神经学",
      coverHeadline: "一 字 窥 天 机",
      coverTagline: "“落笔的每一次毫厘迟疑，都在泄露潜意识早已写好的结局。”",
      coverPillars: ["✦ 狼毫泥金手写", "✦ 毫秒顿笔捕心", "✦ 一字成谶"],
      coverBtn: "轻 触 启 阵 · 落 笔 问 心",
      coverSeal: "启",
      coverFootnote: "无需懂书法 · 仅凭指尖一字窥见破局真机",
      morphGlyphs: ["机", "心", "道", "山", "破", "川"],
      stepTag1: "玄晶秘阁 · 壹",
      heroAskTitle: "此刻，哪件事最令你悬心未决？",
      heroAskSub: "问题越具体，泥金毛笔照见的潜意识真机越锋利",
      domains: ["事业", "感情", "财运", "心境"],
      domainFull: ["事业抉择", "感情关系", "合作财运", "当下心境"],
      quickPrompts: [
        [
          "我手头想的几个创业创意，哪个最能赚到钱？",
          "眼前的这个新机会该不该接，成算有几成？",
          "现在这事该主动硬推，还是先按兵不动？",
        ],
        [
          "对方现在对我到底是什么真实想法和底牌？",
          "这段关系该继续推进，还是果断止损？",
          "现在僵住了，我该不该主动先开口？",
        ],
        [
          "这次合作能不能投，对方有没有藏着坑？",
          "两个变现方向选哪一个更能快速跑通现金流？",
        ],
        [
          "我现在最该狠心砍掉哪件事才能破局？",
          "一直纠结的两个选择，选新突破还是守旧盘？",
        ],
      ],
      qPlaceholder: "直接写下你最纠结的具体事（如：我手头几个创意哪个能赚钱？）",
      compareClosed: "+ 填入备选项 A / B（选填，直接帮你拍板选哪一个）",
      compareOpen: "备选项对比（填上可直接点名拍板）：",
      optPlaceholder: "例：省钱社区 / 手写测字 / 咖啡交友",
      goDraw: "入阵 · 凝神落墨",
      blindSkip: "不立文字 · 直接落笔盲断窥心 →",
      backToAsk: "← 改问",
      miniRefLabel: "闪现",
      heroDrawSub: "狼毫泥金 · 空白琉璃落笔（无底板框束，100%保留长短与空间心画）",
      flashNotice: "观想字形一息，金影消散后凭脑海印象自由落笔…",
      defaultMode: "",
      modes: [
        { key: "", glyph: "✎", name: "自由手写", sub: "随心一字" },
        { key: "问", glyph: "问", name: "问", sub: "闪现观想" },
        { key: "舍", glyph: "舍", name: "舍", sub: "闪现观想" },
        { key: "破", glyph: "破", name: "破", sub: "闪现观想" },
        { key: "安", glyph: "安", name: "安", sub: "闪现观想" },
        { key: "变", glyph: "变", name: "变", sub: "闪现观想" },
      ],
      placeholder: "指尖落墨 · 一字成机",
      placeholderSub: "快掠飞白出锋 · 慢按饱墨藏锋",
      teleIdle: "星盘待命 · 实时捕捉落笔潜伏期、空间偏正与末笔锋势",
      submit: "凝神落印 · 启阵解字",
      sealChip: "敕",
      sealTop: "天机",
      sealBot: "敕印",
      ritualPhases: [
        "壹 · 封字入阵：二十八宿星盘逆旋聚气…",
        "贰 · 寻机锁穴：正在点亮潜意识顿笔星轨…",
        "叁 · 辨势析骨：正在映射空间偏正与主客强弱…",
        "肆 · 朱砂敕印：真机已成，落印展卷！",
      ],
      resetTop: "← 再测一事",
      posterBtn: "✦ 黑金灵签卡",
      hdrDirectVerdict: "扣题直断",
      tabHeart: "心画破绽",
      tabGlyph: "字象对号",
      tabScience: "科学解码",
      hdrBrushMirror: "潜意识微动作泄密",
      hdrGlyphDissection: "结构空间与现实博弈映射",
      hdrScienceRationale: "认知与书写运动神经学依据",
      deepBadge: "合字开方 · 深度破局秘卷",
      plan1Badge: "新人首单特惠",
      plan1Name: "单次深度破局处方",
      plan1Orig: "¥9.9",
      plan1Price: "¥3.9",
      plan1Desc: "含本次合字转局总纲 + 7日行动三策 + 末笔大忌 + 2次一对一追问",
      plan1Cta: "微信支付 ¥3.9 开启秘卷（体验模式）",
      plan1CtaLive: "微信支付 ¥3.9 开启秘卷",
      plan2Name: "三次随心卡（不自动续费）",
      plan2Price: "¥16.8",
      plan2Desc: "随时可测 3 件事 · 含每日心象校准签 · 永久有效",
      plan2Cta: "微信支付 ¥16.8 开通三次卡（体验模式）",
      plan2CtaLive: "微信支付 ¥16.8 开通三次卡",
      redeemToggle: "已有启封口令码 / 小红书兑换码？点此输入 →",
      redeemPlaceholder: "输入8位启封口令码",
      redeemBtn: "启封",
      redeemShopText: "✦ 点击前往自动发卡页获取启封口令码 →",
      qrInviteLine: "扫码入阵 · 落笔窥你一字天机",
      dualBond: "✦ 双人合字测关系（邀对方同落一字合看主导权）· ¥29.9 即将开启",
      unlockedPill: "✦ 深度破局秘卷已启封",
      hdrCoreShift: "合字开方 · 反常识破局总纲",
      hdrThreeActions: "7日破局三策",
      hdrTaboo: "末笔泄密大忌",
      hdrTiming: "字机应期与决策窗口",
      hdrFollowup: "顺势深推",
      quotaFmt: (n) => `剩余 ${n} 次`,
      followupPlaceholder: "紧扣此字继续追问具体细节…",
      sendBtn: "追问",
      modalTitle: "黑金泥金灵签卡（小红书 / 朋友圈 3:4）",
      albumTipHtml: "✦ iPhone / 微信请直接<strong>「长按上方灵签图」</strong>→ 点<strong>「存储到“照片”」</strong>直存系统相册",
      downloadBtnMobile: "调用系统分享 / 存相册",
      downloadBtnDesktop: "下载高清黑金灵签 (.PNG)",
      longPressAlert: "请直接用手指「长按上方的黑金灵签图片 1 秒」→ 在弹出菜单点击「存储到“照片”」，即可直接保存进手机系统相册！（网页端直接下载会被苹果放进“文件App”而非相册）",
      posterBrand: "一字触机 · 泥金心画与书写神经投射",
    },

    global: {
      lang: "en",
      brandTitle: "GLYPH ORACLE",
      coverEyebrow: "ANCIENT EASTERN SIGILS × BRUSHWORK BIOMETRICS",
      coverHeadline: "GLYPH ORACLE",
      coverTagline: "“One glyph in molten gold. Every micro-hesitation of your hand betrays the future your mind conceals.”",
      coverPillars: ["✦ No Chinese Needed", "✦ Motor Conflict Sensing", "✦ Sacred Talisman"],
      coverBtn: "Enter The Sanctuary",
      coverSeal: "敕",
      coverFootnote: "3 simple strokes on frosted crystal · Decode your subconscious",
      morphGlyphs: ["山", "川", "门", "心", "火", "道"],
      stepTag1: "SANCTUARY · STEP 01",
      heroAskTitle: "What unspoken truth are you seeking tonight?",
      heroAskSub: "Ask concretely. Your golden brushwork on the blank crystal exposes what your ego hides.",
      domains: ["Venture", "Love", "Wealth", "Clarity"],
      domainFull: ["Career & Venture", "Love & Relationship", "Wealth & Deal", "Inner Clarity"],
      quickPrompts: [
        [
          "Among my business ideas, which one will actually make money?",
          "Should I take this new offer or stay where I am?",
          "Should I push hard right now or hold back?",
        ],
        [
          "What are they truly feeling—and hiding—about us right now?",
          "Is this bond worth investing in, or is it time to walk?",
          "We are in a standoff—should I reach out first?",
        ],
        [
          "Is this partnership/deal solid or hiding a trap?",
          "Which revenue path gets me to cashflow fastest?",
        ],
        [
          "What is the #1 thing I need to cut to break my stagnation?",
          "Between the safe option and the bold leap, which wins?",
        ],
      ],
      qPlaceholder: "Ask your exact question (e.g. Which of my ideas will make money?)",
      compareClosed: "+ Add options A / B to compare (optional, for a direct pick)",
      compareOpen: "Options to compare (we will pick one decisively):",
      optPlaceholder: "e.g. Frugal Community / Glyph App / Coffee Club",
      goDraw: "Enter the Sanctuary",
      blindSkip: "Skip typing — cold-read my raw brushwork →",
      backToAsk: "← Question",
      miniRefLabel: "Peek",
      heroDrawSub: "Zero underlay tracing — draw 3 free strokes OR flash-imprint a 3-stroke sigil from memory",
      flashNotice: "Imprint this sigil in your mind… draw freely once the golden smoke dissolves",
      defaultMode: "山",
      modes: [
        { key: "FREE_3STROKE", glyph: "✦", name: "3-Stroke", sub: "Free Intuition" },
        { key: "山", glyph: "山", name: "Peak", sub: "3st · Flash" },
        { key: "川", glyph: "川", name: "Flow", sub: "3st · Flash" },
        { key: "门", glyph: "门", name: "Gate", sub: "3st · Flash" },
        { key: "口", glyph: "口", name: "Vessel", sub: "3st · Flash" },
        { key: "心", glyph: "心", name: "Heart", sub: "4st · Flash" },
        { key: "火", glyph: "火", name: "Spark", sub: "4st · Flash" },
      ],
      placeholder: "Draw in molten gold upon the blank glass",
      placeholderSub: "Fast flicks create dry-brush taper · 100% of your spatial traits preserved",
      teleIdle: "Astrolabe armed · tracking pre-touch latency, spatial gravity & brush release",
      submit: "Awaken Seal & Divine",
      sealChip: "敕",
      sealTop: "SEAL",
      sealBot: "CAST",
      ritualPhases: [
        "Phase I · Sealing golden calligraphy into the Eight-Trigram field…",
        "Phase II · Locking Anterior Cingulate hesitation star-nodes…",
        "Phase III · Decoding spatial gravity, scale & brush closure…",
        "Phase IV · Stamping Imperial Cinnabar Talisman!",
      ],
      resetTop: "← New Reading",
      posterBtn: "✦ Talisman Card",
      hdrDirectVerdict: "THE VERDICT",
      tabHeart: "Subconscious Tell",
      tabGlyph: "Spatial Geometry",
      tabScience: "Neuro Basis",
      hdrBrushMirror: "What Your Brushwork Leaked",
      hdrGlyphDissection: "Spatial Power & Reality Map",
      hdrScienceRationale: "Bender-Gestalt & Graphomotor Science",
      deepBadge: "7-DAY TALISMAN PROTOCOL",
      plan1Badge: "FIRST READING OFFER",
      plan1Name: "Single Deep Protocol",
      plan1Orig: "$4.99",
      plan1Price: "$1.99",
      plan1Desc: "Counter-intuitive shift + 3 concrete 7-day moves + end-stroke taboo + 2 follow-ups",
      plan1Cta: "Unlock with Apple Pay · $1.99 (Preview)",
      plan1CtaLive: "Unlock with Apple Pay · $1.99",
      plan2Name: "Unlimited Weekly Pass",
      plan2Price: "$6.99/wk",
      plan2Desc: "Unlimited readings + Daily Sigil Calibration · Cancel anytime",
      plan2Cta: "Start Weekly Pass · $6.99/wk (Preview)",
      plan2CtaLive: "Start Weekly Pass · $6.99/wk",
      redeemToggle: "Have an activation or VIP code? Enter here →",
      redeemPlaceholder: "Enter 8-char code",
      redeemBtn: "Unseal",
      redeemShopText: "✦ Get an instant activation code →",
      qrInviteLine: "Scan Talisman Seal · Draw Your Golden Sigil",
      dualBond: "✦ Dual-Glyph Compatibility (Invite partner to draw & compare) · $14.99 Soon",
      unlockedPill: "✦ Talisman Protocol Unsealed",
      hdrCoreShift: "Counter-Intuitive Strategy",
      hdrThreeActions: "Three 7-Day Tactical Moves",
      hdrTaboo: "End-Stroke Taboo",
      hdrTiming: "Pacing & Decision Window",
      hdrFollowup: "1-on-1 Oracle Follow-up",
      quotaFmt: (n) => `${n} left`,
      followupPlaceholder: "Ask a specific follow-up about your next move…",
      sendBtn: "Ask",
      modalTitle: "Instagram / TikTok Talisman Story (9:16)",
      albumTipHtml: "✦ On iPhone, <strong>press &amp; hold the card above</strong> → tap <strong>“Save to Photos”</strong> for Camera Roll",
      downloadBtnMobile: "Share / Save to Camera Roll",
      downloadBtnDesktop: "Download High-Res PNG",
      longPressAlert: "Press and hold the Talisman image above for 1 second, then tap “Save to Photos” to save directly into your iPhone Camera Roll!",
      posterBrand: "GLYPH ORACLE · EASTERN BRUSH BIOMETRICS",
    },
  };

  // Auto-detect market from ?market=global or browser locale
  const urlParams = new URLSearchParams(window.location.search);
  const paramMarket = urlParams.get("market");
  const browserIsZh = (navigator.language || "zh").toLowerCase().startsWith("zh");
  let market = paramMarket === "global" || paramMarket === "cn"
    ? paramMarket
    : (browserIsZh ? "cn" : "global");

  let selectedDomainIdx = 0;
  let activeModeKey = MARKET_CONFIG[market].defaultMode; // "", "FREE_3STROKE", or a single character
  let compareExpanded = false;
  let selectedPlan = "single";

  // Handwriting & Physics State
  let strokes = []; // Array of stroke arrays: [{x, y, t, r, sf, v, isFold}]
  let currentStroke = null;
  let lastMoveMid = null;
  let prevVecAngle = null;
  let rewriteCount = 0;
  let undoCount = 0;
  let contemplationStart = Date.now();
  let firstStrokeDelayMs = null;

  // Flash-Imprint Memory Ghost State (dissolves into golden smoke in ~1.35s!)
  let flashChar = "";
  let flashAlpha = 0;

  // Live FX & 4-Phase Waiting Ceremony State
  let particles = [];
  let ripples = [];
  let pointerGlow = null;
  let ritualActive = false;
  let constellationNodes = [];
  let scanAngle = 0;
  let phaseTimers = [];
  let audioCtx = null;

  let lastReading = null;
  let deepGuidancePromise = null;
  let followupRemaining = 2;
  let serverPayments = { cn_provider: "sandbox", global_provider: "sandbox", cn_buy_code_url: "" };
  let activePass = null;
  let qrPollTimer = null;

  function getOrCreateClientId() {
    try {
      let cid = localStorage.getItem("glyph_oracle_cid");
      if (!cid) {
        cid = (window.crypto && crypto.randomUUID)
          ? crypto.randomUUID()
          : ("cid_" + Math.random().toString(36).slice(2) + Date.now().toString(36));
        localStorage.setItem("glyph_oracle_cid", cid);
      }
      return cid;
    } catch (_e) {
      return "cid_ephemeral";
    }
  }
  const clientId = getOrCreateClientId();
  const initialRefId = (urlParams.get("ref") || "").trim();

  function trackEvent(eventName, meta = {}) {
    try {
      fetch("/api/track", {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-Client-Id": clientId },
        body: JSON.stringify({
          event: eventName,
          market,
          client_id: clientId,
          reading_id: (lastReading && lastReading._readingId) || "",
          ref_id: initialRefId,
          meta,
        }),
        keepalive: true,
      }).catch(() => {});
    } catch (_e) {}
  }

  const el = (id) => document.getElementById(id);
  const guideCanvas = el("guideCanvas");
  const inkCanvas = el("inkCanvas");
  const fxCanvas = el("fxCanvas");
  const gCtx = guideCanvas.getContext("2d");
  const iCtx = inkCanvas.getContext("2d");
  const fCtx = fxCanvas.getContext("2d");

  // ==========================================================================
  // GENTLE WEB-AUDIO SINGING BOWL & BRONZE SEAL RESONANCE (Zero MP3 needed)
  // ==========================================================================
  function playSacredTone(freq = 432, duration = 1.5, isSealThud = false) {
    try {
      if (!audioCtx) {
        const AC = window.AudioContext || window.webkitAudioContext;
        if (!AC) return;
        audioCtx = new AC();
      }
      if (audioCtx.state === "suspended") audioCtx.resume();
      const now = audioCtx.currentTime;
      const osc1 = audioCtx.createOscillator();
      const osc2 = audioCtx.createOscillator();
      const gain = audioCtx.createGain();

      osc1.type = isSealThud ? "triangle" : "sine";
      osc1.frequency.setValueAtTime(freq, now);
      osc2.type = "sine";
      osc2.frequency.setValueAtTime(freq * (isSealThud ? 0.5 : 2.01), now);

      gain.gain.setValueAtTime(0.0008, now);
      gain.gain.exponentialRampToValueAtTime(isSealThud ? 0.13 : 0.05, now + 0.03);
      gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);

      osc1.connect(gain);
      osc2.connect(gain);
      gain.connect(audioCtx.destination);
      osc1.start(now);
      osc2.start(now);
      osc1.stop(now + duration);
      osc2.stop(now + duration);
    } catch (_e) {}
  }

  function showScreen(screenId) {
    ["screenCover", "screenAsk", "screenDraw", "screenResult"].forEach((id) => {
      const node = el(id);
      if (node) node.classList.toggle("hidden", id !== screenId);
    });
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  // ==========================================================================
  // ETCHED FROSTED-GLASS ASTROLABE GUIDE (Zero Permanent Tracing Underlay!)
  // ==========================================================================
  function renderEtchedGlassGuide() {
    const w = guideCanvas.width;
    const h = guideCanvas.height;
    gCtx.clearRect(0, 0, w, h);

    gCtx.save();
    gCtx.strokeStyle = "rgba(242, 217, 157, 0.13)";
    gCtx.lineWidth = 1.1;
    gCtx.beginPath();
    gCtx.arc(w / 2, h / 2, 276, 0, Math.PI * 2);
    gCtx.stroke();

    gCtx.strokeStyle = "rgba(242, 217, 157, 0.065)";
    gCtx.beginPath();
    gCtx.arc(w / 2, h / 2, 256, 0, Math.PI * 2);
    gCtx.stroke();

    gCtx.setLineDash([3, 12]);
    gCtx.strokeStyle = "rgba(242, 217, 157, 0.08)";
    gCtx.beginPath();
    gCtx.moveTo(w / 2, 62);
    gCtx.lineTo(w / 2, h - 62);
    gCtx.moveTo(62, h / 2);
    gCtx.lineTo(w - 62, h / 2);
    gCtx.stroke();
    gCtx.restore();
  }

  // Trigger 1.35s Flash-Imprint Memory Projection: flashes golden sigil then dissolves into smoke!
  function triggerFlashImprint(ch) {
    if (!ch || ch === "FREE_3STROKE") {
      flashChar = "";
      flashAlpha = 0;
      return;
    }
    flashChar = ch;
    flashAlpha = 1.0;
    el("canvasPlaceholder").style.opacity = "0";
    el("teleLiveText").textContent = MARKET_CONFIG[market].flashNotice;
    // Release gentle golden stardust as the vision imprints
    for (let i = 0; i < 16; i++) {
      const ang = (Math.PI * 2 * i) / 16;
      spawnEmbers(340 + Math.cos(ang) * 95, 340 + Math.sin(ang) * 95, 1, false);
    }
  }

  // ==========================================================================
  // 19-FILAMENT WOLF-HAIR MOLTEN GOLD CALLIGRAPHY BRUSH ENGINE (狼毫泥金毛笔)
  // ==========================================================================
  const NIB_ANGLE = -0.66; // ~ -38 deg traditional calligraphy cant
  const COS_A = Math.cos(NIB_ANGLE);
  const SIN_A = Math.sin(NIB_ANGLE);

  const BRISTLES = Array.from({ length: 19 }, (_, idx) => {
    const norm = (idx / 18) * 2 - 1;
    const edgeDist = Math.abs(norm);
    return {
      u: norm,
      weight: (1 - edgeDist * 0.58) * (0.82 + ((idx * 37) % 11) * 0.025),
      threshold: 0.42 + (1 - edgeDist) * 0.78 + ((idx * 17) % 7) * 0.03,
      isCore: edgeDist < 0.36,
    };
  });

  function stampCalligraphyDab(ctx, x, y, radius, speedFactor, alphaBoost = 1) {
    const wetness = Math.max(0.28, 1.08 - speedFactor * 0.56);

    if (wetness > 0.62) {
      ctx.save();
      ctx.fillStyle = `rgba(224, 176, 84, ${0.075 * wetness * alphaBoost})`;
      ctx.beginPath();
      ctx.ellipse(x, y, radius * 1.18, radius * 0.62, NIB_ANGLE, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }

    for (let b = 0; b < BRISTLES.length; b++) {
      const br = BRISTLES[b];
      if (wetness < 1.15 - br.threshold * 0.52) continue;

      const spread = radius * 0.92;
      const offX = br.u * spread * COS_A;
      const offY = br.u * spread * SIN_A;
      const filR = Math.max(0.55, radius * 0.24 * br.weight * Math.min(1.08, wetness + 0.2));

      ctx.fillStyle = br.isCore
        ? `rgba(255, 240, 196, ${Math.min(0.97, 0.86 * alphaBoost)})`
        : `rgba(218, 172, 88, ${Math.min(0.88, 0.68 * wetness * alphaBoost)})`;

      ctx.beginPath();
      ctx.ellipse(x + offX, y + offY, filR * 1.35, filR * 0.78, NIB_ANGLE, 0, Math.PI * 2);
      ctx.fill();
    }
  }

  function stampDunPress(ctx, x, y, baseR, scale = 1.0) {
    const r = baseR * scale;
    ctx.save();
    ctx.shadowColor = "rgba(238, 194, 108, 0.42)";
    ctx.shadowBlur = 9;
    for (let k = 0; k < 5; k++) {
      const t = k / 4;
      const dx = (t - 0.5) * r * 0.55 * COS_A;
      const dy = (t - 0.5) * r * 0.55 * SIN_A;
      stampCalligraphyDab(ctx, x + dx, y + dy, r * (0.72 + Math.sin(t * Math.PI) * 0.34), 0.08, 0.95);
    }
    ctx.restore();
  }

  function drawSplineCalligraphyCurve(ctx, p0, ctrl, p2) {
    const approxLen =
      Math.hypot(ctrl.x - p0.x, ctrl.y - p0.y) + Math.hypot(p2.x - ctrl.x, p2.y - ctrl.y);
    const steps = Math.max(2, Math.ceil(approxLen / 1.45));

    for (let i = 1; i <= steps; i++) {
      const t = i / steps;
      const mt = 1 - t;
      const x = mt * mt * p0.x + 2 * mt * t * ctrl.x + t * t * p2.x;
      const y = mt * mt * p0.y + 2 * mt * t * ctrl.y + t * t * p2.y;
      const r = mt * mt * p0.r + 2 * mt * t * ctrl.r + t * t * p2.r;
      const sf = mt * p0.sf + t * p2.sf;
      stampCalligraphyDab(ctx, x, y, Math.max(0.7, r), sf, 1.0);
    }
  }

  function drawCalligraphyExitFlick(ctx, strokePts) {
    if (strokePts.length < 3) return;
    const n = strokePts.length;
    const last = strokePts[n - 1];
    const ref = strokePts[Math.max(0, n - 4)];
    const dx = last.x - ref.x;
    const dy = last.y - ref.y;
    const dist = Math.hypot(dx, dy);
    const dt = Math.max(1, (last.t || 16) - (ref.t || 0));
    const exitVel = dist / dt;

    if (exitVel > 0.24 && dist > 3) {
      const ux = dx / dist;
      const uy = dy / dist;
      const flickLen = Math.min(46, Math.max(14, exitVel * 32));
      const steps = Math.ceil(flickLen / 1.3);
      for (let i = 1; i <= steps; i++) {
        const ratio = i / steps;
        const ease = Math.pow(1 - ratio, 1.55);
        stampCalligraphyDab(
          ctx,
          last.x + ux * flickLen * ratio,
          last.y + uy * flickLen * ratio,
          Math.max(0.35, last.r * ease),
          Math.min(1.15, last.sf + ratio * 0.4),
          ease
        );
      }
    } else {
      stampDunPress(ctx, last.x, last.y, last.r, 0.92);
    }
  }

  function renderCompleteBrushStroke(ctx, pts) {
    if (!pts || pts.length === 0) return;
    stampDunPress(ctx, pts[0].x, pts[0].y, pts[0].r, 1.04);
    if (pts.length === 1) return;
    if (pts.length === 2) {
      drawSplineCalligraphyCurve(ctx, pts[0], pts[0], pts[1]);
      drawCalligraphyExitFlick(ctx, pts);
      return;
    }
    let prevMid = pts[0];
    for (let i = 1; i < pts.length - 1; i++) {
      const mid = {
        x: (pts[i].x + pts[i + 1].x) / 2,
        y: (pts[i].y + pts[i + 1].y) / 2,
        r: (pts[i].r + pts[i + 1].r) / 2,
        sf: (pts[i].sf + pts[i + 1].sf) / 2,
      };
      if (pts[i].isFold) {
        stampDunPress(ctx, pts[i].x, pts[i].y, pts[i].r, 1.08);
      }
      drawSplineCalligraphyCurve(ctx, prevMid, pts[i], mid);
      prevMid = mid;
    }
    drawSplineCalligraphyCurve(ctx, prevMid, pts[pts.length - 2], pts[pts.length - 1]);
    drawCalligraphyExitFlick(ctx, pts);
  }

  function redrawAllStrokes() {
    renderEtchedGlassGuide();
    iCtx.clearRect(0, 0, inkCanvas.width, inkCanvas.height);
    for (const s of strokes) {
      renderCompleteBrushStroke(iCtx, s.points);
    }
    el("canvasPlaceholder").style.opacity = strokes.length === 0 && flashAlpha <= 0.05 ? "1" : "0";
    el("btnSubmit").disabled = strokes.length === 0 || ritualActive;
    if (!ritualActive && flashAlpha <= 0.05) {
      updateLivePulseText();
    }
  }

  // ==========================================================================
  // 60FPS FX LOOP: FLASH-IMPRINT SMOKE + STARDUST + RIPPLES + RITUAL NODES
  // ==========================================================================
  function spawnEmbers(x, y, count = 2, isCinnabar = false) {
    for (let i = 0; i < count; i++) {
      particles.push({
        x: x + (Math.random() - 0.5) * 14,
        y: y + (Math.random() - 0.5) * 14,
        vx: (Math.random() - 0.5) * 1.1,
        vy: -0.45 - Math.random() * 1.3,
        r: 1.2 + Math.random() * 2.3,
        life: 1.0,
        decay: 0.018 + Math.random() * 0.02,
        cinnabar: isCinnabar,
      });
    }
  }

  function spawnRipple(x, y, maxR = 62, isCinnabar = false) {
    ripples.push({ x, y, r: 6, maxR, alpha: 0.72, cinnabar: isCinnabar });
  }

  function animateFX() {
    fCtx.clearRect(0, 0, fxCanvas.width, fxCanvas.height);

    // 1. Flash-Imprint Memory Ghost (shimmers for ~1.35s then dissolves upward into blank glass!)
    if (flashAlpha > 0 && flashChar) {
      fCtx.save();
      const liftY = (1 - flashAlpha) * -18;
      fCtx.globalAlpha = Math.pow(flashAlpha, 1.35) * 0.46;
      fCtx.shadowColor = "rgba(242, 200, 118, 0.75)";
      fCtx.shadowBlur = 24;
      fCtx.fillStyle = "#f4dba0";
      fCtx.font = '340px "Kaiti SC", "STKaiti", "Songti SC", serif';
      fCtx.textAlign = "center";
      fCtx.textBaseline = "middle";
      fCtx.fillText(flashChar, fxCanvas.width / 2, fxCanvas.height / 2 + 14 + liftY);
      fCtx.restore();

      flashAlpha -= 0.0125; // ~1.33s at 60fps
      if (flashAlpha <= 0) {
        flashAlpha = 0;
        if (strokes.length === 0 && !ritualActive) {
          el("canvasPlaceholder").style.opacity = "1";
          updateLivePulseText();
        }
      }
    }

    // 2. Warm golden light bloom under finger while writing on frosted crystal
    if (pointerGlow) {
      const g = fCtx.createRadialGradient(
        pointerGlow.x, pointerGlow.y, 4,
        pointerGlow.x, pointerGlow.y, 96
      );
      g.addColorStop(0, "rgba(255, 238, 188, 0.25)");
      g.addColorStop(0.5, "rgba(226, 188, 115, 0.08)");
      g.addColorStop(1, "rgba(226, 188, 115, 0)");
      fCtx.fillStyle = g;
      fCtx.beginPath();
      fCtx.arc(pointerGlow.x, pointerGlow.y, 96, 0, Math.PI * 2);
      fCtx.fill();
    }

    // 3. Harmonic Touch & Seal Ripples
    for (let i = ripples.length - 1; i >= 0; i--) {
      const rp = ripples[i];
      rp.r += (rp.maxR - rp.r) * 0.09 + 0.8;
      rp.alpha *= 0.93;
      fCtx.strokeStyle = rp.cinnabar
        ? `rgba(228, 74, 58, ${rp.alpha})`
        : `rgba(242, 217, 157, ${rp.alpha})`;
      fCtx.lineWidth = rp.cinnabar ? 2 : 1.2;
      fCtx.beginPath();
      fCtx.arc(rp.x, rp.y, rp.r, 0, Math.PI * 2);
      fCtx.stroke();
      if (rp.alpha < 0.03) ripples.splice(i, 1);
    }

    // 4. Drifting Golden Stardust & Cinnabar Sparks
    for (let i = particles.length - 1; i >= 0; i--) {
      const pt = particles[i];
      pt.x += pt.vx;
      pt.y += pt.vy;
      pt.life -= pt.decay;
      if (pt.life <= 0) {
        particles.splice(i, 1);
        continue;
      }
      fCtx.fillStyle = pt.cinnabar
        ? `rgba(238, 86, 72, ${pt.life})`
        : `rgba(252, 226, 162, ${pt.life})`;
      fCtx.beginPath();
      fCtx.arc(pt.x, pt.y, pt.r * pt.life, 0, Math.PI * 2);
      fCtx.fill();
    }

    // 5. Active Divination Waiting Ceremony: Astrolabe Sweep + Real Hesitation Star-Nodes!
    if (ritualActive) {
      const cx = fxCanvas.width / 2;
      const cy = fxCanvas.height / 2;
      scanAngle += 0.03;

      fCtx.save();
      fCtx.translate(cx, cy);
      fCtx.rotate(scanAngle);
      const sweepGrad = fCtx.createLinearGradient(0, 0, 268, 0);
      sweepGrad.addColorStop(0, "rgba(242, 217, 157, 0.02)");
      sweepGrad.addColorStop(1, "rgba(242, 217, 157, 0.36)");
      fCtx.strokeStyle = sweepGrad;
      fCtx.lineWidth = 1.6;
      fCtx.beginPath();
      fCtx.moveTo(0, 0);
      fCtx.lineTo(272, 0);
      fCtx.stroke();
      fCtx.restore();

      if (constellationNodes.length > 0) {
        fCtx.save();
        fCtx.strokeStyle = "rgba(242, 217, 157, 0.44)";
        fCtx.lineWidth = 1.1;
        fCtx.setLineDash([4, 5]);
        fCtx.beginPath();
        constellationNodes.forEach((nd, idx) => {
          if (idx === 0) fCtx.moveTo(nd.x, nd.y);
          else fCtx.lineTo(nd.x, nd.y);
        });
        fCtx.stroke();
        fCtx.setLineDash([]);

        constellationNodes.forEach((nd) => {
          const pulse = 8 + Math.sin(Date.now() * 0.008 + nd.x) * 3;
          fCtx.strokeStyle = nd.isPause ? "rgba(235, 84, 70, 0.88)" : "rgba(255, 238, 188, 0.82)";
          fCtx.lineWidth = 1.5;
          fCtx.beginPath();
          fCtx.arc(nd.x, nd.y, pulse, 0, Math.PI * 2);
          fCtx.stroke();

          fCtx.fillStyle = nd.isPause ? "#ff6e61" : "#fff3d1";
          fCtx.beginPath();
          fCtx.arc(nd.x, nd.y, 3.8, 0, Math.PI * 2);
          fCtx.fill();

          if (nd.label) {
            fCtx.font = '600 16px "SF Mono", -apple-system, sans-serif';
            fCtx.fillStyle = nd.isPause ? "#ff9a8f" : "rgba(252, 236, 198, 0.94)";
            const lx = Math.min(fxCanvas.width - 175, Math.max(24, nd.x + 14));
            const ly = Math.min(fxCanvas.height - 24, Math.max(32, nd.y + 5));
            fCtx.fillText(nd.label, lx, ly);
          }
        });
        fCtx.restore();
      }
    }

    requestAnimationFrame(animateFX);
  }

  // ==========================================================================
  // POINTER INPUT & GRAPHOMOTOR BIOMETRICS
  // ==========================================================================
  function getCanvasCoords(evt) {
    const rect = inkCanvas.getBoundingClientRect();
    return {
      x: (evt.clientX - rect.left) * (inkCanvas.width / rect.width),
      y: (evt.clientY - rect.top) * (inkCanvas.height / rect.height),
    };
  }

  function setupBrushEvents() {
    inkCanvas.addEventListener("pointerdown", (evt) => {
      if (ritualActive) return;
      evt.preventDefault();
      inkCanvas.setPointerCapture(evt.pointerId);

      // Immediately dissolve any remaining flash-imprint ghost on first touch!
      flashAlpha = 0;

      const now = Date.now();
      if (strokes.length === 0 && firstStrokeDelayMs === null) {
        firstStrokeDelayMs = Math.min(45000, Math.max(250, now - contemplationStart));
      }
      const pos = getCanvasCoords(evt);
      pointerGlow = pos;
      const hwP = evt.pressure && evt.pressure > 0 && evt.pressure !== 0.5 ? evt.pressure : 0.78;
      const startR = 13.5 * (0.75 + hwP * 0.45);
      const pt0 = { x: pos.x, y: pos.y, t: now, r: startR, sf: 0.08, v: 0, isFold: false };

      currentStroke = {
        points: [pt0],
        startTime: now,
        endTime: now,
        midSlowdowns: 0,
      };
      lastMoveMid = pt0;
      prevVecAngle = null;

      el("canvasPlaceholder").style.opacity = "0";
      stampDunPress(iCtx, pt0.x, pt0.y, pt0.r, 1.04);
      spawnRipple(pos.x, pos.y, 56, false);
      spawnEmbers(pos.x, pos.y, 4, false);
      if (strokes.length === 0) playSacredTone(528, 0.5, false);
    });

    inkCanvas.addEventListener("pointermove", (evt) => {
      if (!currentStroke || ritualActive) return;
      evt.preventDefault();
      const pos = getCanvasCoords(evt);
      pointerGlow = pos;
      const pts = currentStroke.points;
      const prev = pts[pts.length - 1];
      const dx = pos.x - prev.x;
      const dy = pos.y - prev.y;
      const dist = Math.hypot(dx, dy);
      if (dist < 2.2) return;

      const now = Date.now();
      const dt = Math.max(1, now - prev.t);
      const v = dist / dt;
      if (dt > 135 && v < 0.085) {
        currentStroke.midSlowdowns += 1;
      }

      const ang = Math.atan2(dy, dx);
      let isFold = false;
      if (prevVecAngle !== null) {
        let delta = Math.abs(ang - prevVecAngle);
        if (delta > Math.PI) delta = Math.PI * 2 - delta;
        if (delta > 0.92 && v < 1.1) isFold = true;
      }
      prevVecAngle = ang;

      const hwP = evt.pressure && evt.pressure > 0 && evt.pressure !== 0.5 ? evt.pressure : 0.75;
      const speedNorm = Math.min(1.25, v / 1.55);
      const targetR = isFold
        ? 15.8
        : Math.max(3.6, Math.min(17.5, (16.4 - speedNorm * 10.6) * (0.78 + hwP * 0.35)));
      const smoothR = prev.r * 0.56 + targetR * 0.44;
      const sf = prev.sf * 0.5 + speedNorm * 0.5;

      const pt = { x: pos.x, y: pos.y, t: now, r: smoothR, sf, v, isFold };
      pts.push(pt);
      currentStroke.endTime = now;

      const nextMid = {
        x: (prev.x + pt.x) / 2,
        y: (prev.y + pt.y) / 2,
        r: (prev.r + pt.r) / 2,
        sf: (prev.sf + pt.sf) / 2,
      };
      if (isFold) stampDunPress(iCtx, prev.x, prev.y, smoothR, 1.06);
      drawSplineCalligraphyCurve(iCtx, lastMoveMid, prev, nextMid);
      lastMoveMid = nextMid;

      if (Math.random() < 0.45) spawnEmbers(pos.x, pos.y, 1, false);
    });

    const finishStroke = () => {
      if (!currentStroke) return;
      const pts = currentStroke.points;
      const tail = pts[pts.length - 1];
      if (pts.length >= 2 && lastMoveMid) {
        drawSplineCalligraphyCurve(iCtx, lastMoveMid, tail, tail);
      }
      drawCalligraphyExitFlick(iCtx, pts);
      spawnRipple(tail.x, tail.y, 44, false);

      currentStroke.endTime = Date.now();
      strokes.push(currentStroke);
      currentStroke = null;
      lastMoveMid = null;
      prevVecAngle = null;
      pointerGlow = null;

      el("btnSubmit").disabled = strokes.length === 0;
      updateLivePulseText();
    };

    inkCanvas.addEventListener("pointerup", finishStroke);
    inkCanvas.addEventListener("pointercancel", finishStroke);
  }

  function analyzeEndStroke(lastStroke, avgStrokeLen, lang) {
    const pts = lastStroke.points;
    if (pts.length < 2) {
      return {
        shortTag: lang === "en" ? "Guarded Dot" : "玄武敛收",
        detail: lang === "en"
          ? "Guarded short end-point (withholding full commitment)"
          : "玄武敛藏势（末笔短促点收，心底留有防备后手）",
      };
    }

    let pathLen = 0;
    let directionFlips = 0;
    let prevAngle = null;
    for (let i = 1; i < pts.length; i++) {
      const dx = pts[i].x - pts[i - 1].x;
      const dy = pts[i].y - pts[i - 1].y;
      const seg = Math.hypot(dx, dy);
      pathLen += seg;
      if (seg > 4) {
        const ang = Math.atan2(dy, dx);
        if (prevAngle !== null) {
          let diff = Math.abs(ang - prevAngle);
          if (diff > Math.PI) diff = Math.PI * 2 - diff;
          if (diff > 1.05) directionFlips += 1;
        }
        prevAngle = ang;
      }
    }

    const startR = pts[0].r;
    const endR = pts[pts.length - 1].r;
    const directChord = Math.hypot(pts[pts.length - 1].x - pts[0].x, pts[pts.length - 1].y - pts[0].y);
    const tortuosity = pathLen / Math.max(1, directChord);

    let hasTailHook = false;
    if (pts.length >= 5) {
      const midIdx = Math.floor(pts.length * 0.72);
      const a1 = Math.atan2(pts[midIdx].y - pts[0].y, pts[midIdx].x - pts[0].x);
      const a2 = Math.atan2(pts[pts.length - 1].y - pts[midIdx].y, pts[pts.length - 1].x - pts[midIdx].x);
      let d = Math.abs(a2 - a1);
      if (d > Math.PI) d = Math.PI * 2 - d;
      if (d > 1.15) hasTailHook = true;
    }

    if (directionFlips >= 3 || tortuosity > 1.75) {
      return {
        shortTag: lang === "en" ? "Winding Loop" : "螣蛇盘绕",
        detail: lang === "en"
          ? "Winding multi-turn finale (cognitive rumination & over-calculating)"
          : "螣蛇盘绕势（末笔曲折回绕：潜意识反复权衡反刍、内耗偏高）",
      };
    }
    if (hasTailHook || lastStroke.midSlowdowns >= 2) {
      return {
        shortTag: lang === "en" ? "Hooked Release" : "勾陈回钩",
        detail: lang === "en"
          ? "Hooked/stalled finale (last-minute cold feet & attachment to old safety net)"
          : "勾陈弯滞势（末笔转折回钩：临门一脚瞻前顾后，手底不舍旧筹码）",
      };
    }
    if (endR < startR * 0.62) {
      return {
        shortTag: lang === "en" ? "Sharp Flick" : "悬针出锋",
        detail: lang === "en"
          ? "Fast dry-brush flick exit (sharp initial drive, eager to cut through)"
          : "悬针飞白出锋（收笔疾掠出尖：破局心切，锋芒外露而需防后劲泄气）",
      };
    }
    if (pathLen < avgStrokeLen * 0.42) {
      return {
        shortTag: lang === "en" ? "Restrained End" : "玄武敛锋",
        detail: lang === "en"
          ? "Compact restrained finale (cautious risk-hedging)"
          : "玄武敛藏势（末笔克制回锋：行事留有退路）",
      };
    }
    return {
      shortTag: lang === "en" ? "Clean Release" : "青龙舒展",
      detail: lang === "en"
        ? "Steady uninhibited finale (subconscious decision already formed)"
        : "青龙舒展势（末笔凝稳舒展：潜意识其实已有定见）",
    };
  }

  function computeTelemetry() {
    if (strokes.length === 0) return {};
    const lang = MARKET_CONFIG[market].lang;
    const w = inkCanvas.width;
    const h = inkCanvas.height;
    let minX = w, maxX = 0, minY = h, maxY = 0;
    let sumX = 0, sumY = 0, totalPts = 0;
    let velocities = [];
    let totalMidSlowdowns = 0;
    let strokeLengths = [];
    let jitterCount = 0;

    strokes.forEach((s) => {
      totalMidSlowdowns += s.midSlowdowns || 0;
      let sLen = 0;
      let prevA = null;
      s.points.forEach((p, idx) => {
        if (p.x < minX) minX = p.x;
        if (p.x > maxX) maxX = p.x;
        if (p.y < minY) minY = p.y;
        if (p.y > maxY) maxY = p.y;
        sumX += p.x;
        sumY += p.y;
        totalPts += 1;
        if (p.v > 0) velocities.push(p.v);
        if (idx > 0) {
          const dx = p.x - s.points[idx - 1].x;
          const dy = p.y - s.points[idx - 1].y;
          const seg = Math.hypot(dx, dy);
          sLen += seg;
          if (seg > 3) {
            const a = Math.atan2(dy, dx);
            if (prevA !== null) {
              let d = Math.abs(a - prevA);
              if (d > Math.PI) d = Math.PI * 2 - d;
              if (d > 0.75) jitterCount += 1;
            }
            prevA = a;
          }
        }
      });
      strokeLengths.push(sLen);
    });

    let pauses = [];
    let longestPauseMs = 0;
    let longestPauseBeforeStroke = null;
    let closeJumps = 0;
    let wideJumps = 0;

    for (let i = 1; i < strokes.length; i++) {
      const gap = Math.max(0, strokes[i].startTime - strokes[i - 1].endTime);
      pauses.push({ before_stroke: i + 1, pause_sec: Number((gap / 1000).toFixed(2)) });
      if (gap > longestPauseMs) {
        longestPauseMs = gap;
        longestPauseBeforeStroke = i + 1;
      }
      const prevEnd = strokes[i - 1].points[strokes[i - 1].points.length - 1];
      const curStart = strokes[i].points[0];
      const jumpDist = Math.hypot(curStart.x - prevEnd.x, curStart.y - prevEnd.y) / w;
      if (jumpDist < 0.055) closeJumps += 1;
      if (jumpDist > 0.34) wideJumps += 1;
    }

    const avgLen = strokeLengths.reduce((a, b) => a + b, 0) / Math.max(1, strokeLengths.length);
    const endStrokeInfo = analyzeEndStroke(strokes[strokes.length - 1], avgLen, lang);

    let connectivityProfile = lang === "en" ? "Balanced stroke spacing" : "部件疏密匀停（边界清晰）";
    if (strokes.length >= 3 && closeJumps >= Math.ceil((strokes.length - 1) * 0.55)) {
      connectivityProfile = lang === "en"
        ? "Clinging/entangled stroke transitions (reluctance to sever ties)"
        : "笔势牵丝粘连（思绪或利益钩连较深，理智想切分但潜意识难割舍）";
    } else if (strokes.length >= 2 && wideJumps >= Math.ceil((strokes.length - 1) * 0.5)) {
      connectivityProfile = lang === "en"
        ? "Wide spatial separation between strokes (emotional distance or decoupled execution)"
        : "部件间距疏阔（主客心理边界拉开，或想法与落地脱节）";
    }

    const jitterRatio = jitterCount / Math.max(1, totalPts);
    const tremorProfile = jitterRatio > 0.14
      ? (lang === "en" ? "Elevated micro-tension on turns" : "局部转折张力紧绷")
      : (lang === "en" ? "Smooth confident trajectory" : "行笔轨迹凝稳顺畅");

    const cx = sumX / Math.max(1, totalPts) / w;
    const cy = sumY / Math.max(1, totalPts) / h;
    const boxAreaRatio = ((maxX - minX) * (maxY - minY)) / (w * h);

    const hBias = cx < 0.43 ? (lang === "en" ? "left-leaning (anchored in past cost)" : "重心偏左（顾虑沉没成本）")
                : cx > 0.57 ? (lang === "en" ? "right-leaning (eager to push forward)" : "重心偏右（急于向外求进）")
                : (lang === "en" ? "horizontally centered" : "左右居中");
    const vBias = cy < 0.43 ? (lang === "en" ? "top-floating (head-heavy, light execution)" : "重心偏上（想法多、抓手轻）")
                : cy > 0.57 ? (lang === "en" ? "bottom-weighted (grounded pressure)" : "重心沉下（现实压力感重）")
                : (lang === "en" ? "vertically balanced" : "上下匀称");
    const sizeScale = boxAreaRatio < 0.15 ? (lang === "en" ? "compact & guarded in frame" : "字形收敛偏小（防御谨慎）")
                    : boxAreaRatio > 0.46 ? (lang === "en" ? "expansive & bold across frame" : "字形阔大满格（扩张破局欲强）")
                    : (lang === "en" ? "proportioned in frame" : "篇幅适中");

    const avgVel = velocities.length
      ? velocities.reduce((a, b) => a + b, 0) / velocities.length
      : 0.5;
    const half = Math.floor(velocities.length / 2);
    let tempoShift = lang === "en" ? "steady tempo" : "行笔速度均匀";
    if (half > 3) {
      const firstHalf = velocities.slice(0, half).reduce((a, b) => a + b, 0) / half;
      const secondHalf = velocities.slice(half).reduce((a, b) => a + b, 0) / (velocities.length - half);
      if (firstHalf > secondHalf * 1.26) {
        tempoShift = lang === "en" ? "fast start, cautious decelerating finish" : "起笔急促果断，收尾明显放缓审慎";
      } else if (secondHalf > firstHalf * 1.26) {
        tempoShift = lang === "en" ? "cautious start, accelerated decisive finish" : "起笔试探克制，收尾加速决断";
      }
    }

    return {
      first_stroke_hesitation_sec: Number(((firstStrokeDelayMs || 1100) / 1000).toFixed(2)),
      stroke_count: strokes.length,
      total_writing_duration_sec: Number(((strokes[strokes.length - 1].endTime - strokes[0].startTime) / 1000).toFixed(2)),
      longest_pause_sec: Number((longestPauseMs / 1000).toFixed(2)),
      longest_pause_before_stroke: longestPauseBeforeStroke,
      inter_stroke_pauses: pauses.slice(0, 12),
      mid_stroke_hesitation_count: totalMidSlowdowns,
      avg_brush_velocity: Number(avgVel.toFixed(2)),
      brush_tempo_shift: tempoShift,
      spatial_center_of_gravity: `${hBias}, ${vBias}`,
      glyph_scale_in_frame: sizeScale,
      end_stroke_short: endStrokeInfo.shortTag,
      end_stroke_profile: endStrokeInfo.detail,
      connectivity_profile: connectivityProfile,
      tremor_profile: tremorProfile,
      rewrite_clear_count: rewriteCount,
      stroke_undo_count: undoCount,
      writing_mode: activeModeKey === "FREE_3STROKE" ? "free_3stroke_intuition" : (activeModeKey ? "flash_memory_imprint" : "pure_freehand"),
    };
  }

  function updateLivePulseText() {
    const cfg = MARKET_CONFIG[market];
    const node = el("teleLiveText");
    if (strokes.length === 0) {
      node.textContent = cfg.teleIdle;
      return;
    }
    const t = computeTelemetry();
    if (cfg.lang === "en") {
      const pTxt = t.longest_pause_before_stroke ? ` · Pause ${t.longest_pause_sec}s (#${t.longest_pause_before_stroke})` : "";
      node.textContent = `${t.stroke_count} stroke(s) · Latency ${t.first_stroke_hesitation_sec}s${pTxt} · ${t.end_stroke_short}`;
    } else {
      const pTxt = t.longest_pause_before_stroke ? ` · 顿笔 ${t.longest_pause_sec}s` : "";
      node.textContent = `已凝炼 ${t.stroke_count} 笔 · 潜伏 ${t.first_stroke_hesitation_sec}s${pTxt} · ${t.end_stroke_short}`;
    }
  }

  // Export crisp Molten-Gold-on-Obsidian snapshot for AI Vision & Result Thumbnail
  function exportObsidianGoldSnapshot(size = 480) {
    const off = document.createElement("canvas");
    off.width = size;
    off.height = size;
    const ctx = off.getContext("2d");
    ctx.fillStyle = "#0b0b0f";
    ctx.fillRect(0, 0, size, size);
    ctx.drawImage(guideCanvas, 0, 0, size, size);
    ctx.drawImage(inkCanvas, 0, 0, size, size);
    return off.toDataURL("image/jpeg", 0.90);
  }

  // ==========================================================================
  // LIVE 4-PHASE SACRED WAITING CEREMONY + PARALLEL API EXECUTION
  // ==========================================================================
  function clearPhaseTimers() {
    phaseTimers.forEach((id) => clearTimeout(id));
    phaseTimers = [];
  }

  function startInPlaceWaitingRitual(telemetry) {
    clearPhaseTimers();
    ritualActive = true;
    constellationNodes = [];
    el("ritualSeal").classList.remove("stamped");
    el("btnSubmit").disabled = true;
    document.body.classList.add("ritual-active");

    const cfg = MARKET_CONFIG[market];
    const phases = cfg.ritualPhases;
    const fill = el("burnFill");

    // Phase I (0.0s): Seal golden strokes into accelerating Eight-Trigram field
    el("teleLiveText").textContent = phases[0];
    fill.style.width = "22%";
    playSacredTone(432, 2.0, false);
    spawnRipple(340, 340, 250, false);

    // Locate real biometric points on user's actual strokes!
    const firstPt = strokes[0].points[0];
    const pauseIdx = telemetry.longest_pause_before_stroke
      ? Math.min(strokes.length - 1, Math.max(0, telemetry.longest_pause_before_stroke - 1))
      : Math.floor(strokes.length / 2);
    const pausePt = strokes[pauseIdx].points[0];
    const lastPts = strokes[strokes.length - 1].points;
    const endPt = lastPts[lastPts.length - 1];

    // Phase II (1.3s -> 2.9s): Light up real hesitation constellation nodes
    phaseTimers.push(setTimeout(() => {
      if (!ritualActive) return;
      el("teleLiveText").textContent = phases[1];
      fill.style.width = "48%";
      constellationNodes.push({
        x: firstPt.x,
        y: firstPt.y,
        isPause: false,
        label: cfg.lang === "en"
          ? `LATENCY ${telemetry.first_stroke_hesitation_sec}s`
          : `起笔潜伏 ${telemetry.first_stroke_hesitation_sec}s`,
      });
      spawnRipple(firstPt.x, firstPt.y, 54, false);
      playSacredTone(576, 1.1, false);
    }, 1300));

    phaseTimers.push(setTimeout(() => {
      if (!ritualActive) return;
      if (strokes.length >= 2) {
        const pSec = telemetry.longest_pause_sec || 0.4;
        constellationNodes.push({
          x: pausePt.x,
          y: pausePt.y,
          isPause: true,
          label: cfg.lang === "en" ? `ACC PAUSE ${pSec}s` : `冲突顿笔 ${pSec}s`,
        });
        spawnRipple(pausePt.x, pausePt.y, 76, true);
        spawnEmbers(pausePt.x, pausePt.y, 10, true);
        playSacredTone(648, 1.1, false);
      }
    }, 2350));

    // Phase III (3.5s): Spatial gravity & finale lock
    phaseTimers.push(setTimeout(() => {
      if (!ritualActive) return;
      el("teleLiveText").textContent = phases[2];
      fill.style.width = "76%";
      constellationNodes.push({
        x: endPt.x,
        y: endPt.y,
        isPause: false,
        label: telemetry.end_stroke_short,
      });
      spawnRipple(endPt.x, endPt.y, 56, false);
    }, 3450));
  }

  async function concludeRitualWithSealAndReveal(readingObj) {
    clearPhaseTimers();
    const cfg = MARKET_CONFIG[market];
    el("teleLiveText").textContent = cfg.ritualPhases[3];
    el("burnFill").style.width = "100%";

    // Stamp glowing Imperial Cinnabar Talisman Seal onto frosted crystal!
    el("ritualSealTop").textContent = cfg.sealTop;
    el("ritualSealBot").textContent = cfg.sealBot;
    el("ritualSeal").classList.add("stamped");

    const altar = el("frostedAltar");
    altar.classList.remove("seal-impact");
    void altar.offsetWidth;
    altar.classList.add("seal-impact");

    spawnRipple(580, 580, 190, true);
    spawnEmbers(580, 580, 26, true);
    playSacredTone(174, 1.35, true);
    if (navigator.vibrate) navigator.vibrate([35, 40, 20]);

    await new Promise((r) => setTimeout(r, 900));

    ritualActive = false;
    constellationNodes = [];
    document.body.classList.remove("ritual-active");
    el("burnFill").style.width = "0%";
    playSacredTone(528, 1.5, false);
    renderResultScreen(readingObj);
  }

  async function submitDivination() {
    if (strokes.length === 0 || ritualActive) return;
    const cfg = MARKET_CONFIG[market];
    const lang = cfg.lang;
    const telemetry = computeTelemetry();
    const compositeUrl = exportObsidianGoldSnapshot(480);
    const pureArtUrl = inkCanvas.toDataURL("image/png");
    const category = cfg.domainFull[selectedDomainIdx];
    const question = el("questionInput").value.trim();
    const optionsNote = el("optionsInput").value.trim();

    const ritualStartTs = Date.now();
    startInPlaceWaitingRitual(telemetry);

    try {
      const resp = await fetch("/api/divine", {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-Client-Id": clientId },
        body: JSON.stringify({
          lang,
          market,
          category,
          question,
          options_note: optionsNote,
          image: compositeUrl,
          pure_art: pureArtUrl,
          telemetry,
          hint_char: activeModeKey,
          ref_id: initialRefId,
        }),
      });
      const rawText = await resp.text();
      let data;
      try {
        data = JSON.parse(rawText);
      } catch (_e) {
        throw new Error(rawText.slice(0, 120) || "Empty server response");
      }

      if (!resp.ok || !data.ok) {
        throw new Error(data.error || "Oracle reading failed");
      }

      // Ensure at least 3.9s of the sacred astrolabe ritual plays out before stamping seal
      const elapsed = Date.now() - ritualStartTs;
      if (elapsed < 3900) {
        await new Promise((r) => setTimeout(r, 3900 - elapsed));
      }

      lastReading = {
        ...data.reading,
        _readingId: data.reading_id || "",
        _isUnlocked: Boolean(data.is_unlocked),
        _unlockPlan: data.unlock_plan || "",
        _shareUrl: data.share_url || window.location.origin,
        _qrMatrix: data.qr_matrix || null,
        _market: market,
        _question: question,
        _optionsNote: optionsNote,
        _category: category,
        _telemetry: telemetry,
        _pureArtUrl: pureArtUrl,
      };

      if (data.reading_id && window.history && window.history.replaceState) {
        const nextUrl = `/?r=${encodeURIComponent(data.reading_id)}${market === "global" ? "&market=global" : ""}`;
        window.history.replaceState(null, "", nextUrl);
      }

      await concludeRitualWithSealAndReveal(lastReading);

      // Background pre-fetch Stage 2 Deep Talisman Protocol (stored securely on server until unlocked!)
      deepGuidancePromise = fetch("/api/deep", {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-Client-Id": clientId },
        body: JSON.stringify({
          reading_id: data.reading_id,
          lang,
          category,
          question,
          options_note: optionsNote,
          free_reading: data.reading,
          telemetry,
        }),
      })
        .then((r) => r.json())
        .then((res) => {
          if (res && res.ok && res.deep_guidance) {
            lastReading.deep_guidance = res.deep_guidance;
            populateDeepProtocol(res.deep_guidance);
          }
          return res;
        })
        .catch(() => null);
    } catch (err) {
      clearPhaseTimers();
      ritualActive = false;
      constellationNodes = [];
      document.body.classList.remove("ritual-active");
      el("burnFill").style.width = "0%";
      el("btnSubmit").disabled = strokes.length === 0;
      updateLivePulseText();
      alert((lang === "en" ? "Reading Error: " : "解字异常：") + err.message);
    }
  }

  // ==========================================================================
  // UI RENDERING & PAYWALL / SHAREABLE DARK-GOLD TALISMAN CARD
  // ==========================================================================
  function checkSelectionQuestionAutoOpen() {
    const q = el("questionInput").value.trim().toLowerCase();
    const isSelect = ["哪个", "哪一个", "哪项", "选哪", "还是", "或者", "什么创意", "什么项目", "which", " or ", " vs "].some((k) => q.includes(k));
    el("compareDrawer").classList.toggle("auto-active", isSelect);
    if (isSelect && !compareExpanded) {
      compareExpanded = true;
      el("compareInputWrap").classList.remove("hidden");
      el("lblCompareToggle").textContent = MARKET_CONFIG[market].compareOpen;
    }
  }

  function updatePaywallButtonText() {
    const cfg = MARKET_CONFIG[market];
    el("planSingle").classList.toggle("selected", selectedPlan === "single");
    el("planPass").classList.toggle("selected", selectedPlan === "pass");
    const provider = market === "global" ? serverPayments.global_provider : serverPayments.cn_provider;
    const isLive = provider && provider !== "sandbox";
    const sCta = isLive ? cfg.plan1CtaLive : cfg.plan1Cta;
    const pCta = isLive ? cfg.plan2CtaLive : cfg.plan2Cta;
    el("btnUnlockText").textContent = selectedPlan === "single" ? sCta : pCta;

    if (el("lblRedeemToggle")) el("lblRedeemToggle").textContent = cfg.redeemToggle;
    if (el("redeemCodeInput")) el("redeemCodeInput").placeholder = cfg.redeemPlaceholder;
    if (el("btnRedeemApply")) el("btnRedeemApply").textContent = cfg.redeemBtn;
    const shopLink = el("redeemShopLink");
    if (shopLink) {
      shopLink.textContent = cfg.redeemShopText;
      const targetShopUrl = selectedPlan === "pass"
        ? (serverPayments.cn_pass_code_url || serverPayments.cn_buy_code_url)
        : (serverPayments.cn_single_code_url || serverPayments.cn_buy_code_url);
      if (targetShopUrl && market === "cn") {
        shopLink.href = targetShopUrl;
        shopLink.classList.remove("hidden");
      } else {
        shopLink.classList.add("hidden");
      }
    }
  }

  function switchLensTab(lensKey) {
    el("tabHeart").classList.toggle("active", lensKey === "heart");
    el("tabGlyph").classList.toggle("active", lensKey === "glyph");
    el("tabScience").classList.toggle("active", lensKey === "science");
    el("panelHeart").classList.toggle("hidden", lensKey !== "heart");
    el("panelGlyph").classList.toggle("hidden", lensKey !== "glyph");
    el("panelScience").classList.toggle("hidden", lensKey !== "science");
  }

  function updateMiniRefPill() {
    const badge = el("miniRefBadge");
    const isChar = activeModeKey && activeModeKey !== "FREE_3STROKE";
    badge.classList.toggle("hidden", !isChar);
    if (isChar) {
      el("miniRefLabel").textContent = MARKET_CONFIG[market].miniRefLabel;
      el("miniRefChar").textContent = activeModeKey;
    }
  }

  function applyMarketUI() {
    const cfg = MARKET_CONFIG[market];
    document.body.dataset.market = market;
    document.documentElement.lang = cfg.lang === "en" ? "en" : "zh-CN";

    document.querySelectorAll(".market-opt").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.market === market);
    });

    el("brandTitle").textContent = cfg.brandTitle;
    el("coverEyebrow").textContent = cfg.coverEyebrow;
    el("coverHeadline").textContent = cfg.coverHeadline;
    el("coverTagline").textContent = cfg.coverTagline;
    el("coverBtnText").textContent = cfg.coverBtn;
    el("coverSealChip").textContent = cfg.coverSeal;
    el("coverFootnote").textContent = cfg.coverFootnote;
    const pillarsWrap = el("coverPillars");
    if (pillarsWrap) {
      pillarsWrap.innerHTML = cfg.coverPillars.map((p) => `<span>${p}</span>`).join("");
    }

    el("stepTag1").textContent = cfg.stepTag1;
    el("heroAskTitle").textContent = cfg.heroAskTitle;
    el("heroAskSub").textContent = cfg.heroAskSub;
    el("questionInput").placeholder = cfg.qPlaceholder;
    el("lblCompareToggle").textContent = compareExpanded ? cfg.compareOpen : cfg.compareClosed;
    el("optionsInput").placeholder = cfg.optPlaceholder;
    el("btnGoDrawText").textContent = cfg.goDraw;
    el("btnBlindSkipText").textContent = cfg.blindSkip;

    el("lblBack").textContent = cfg.backToAsk;
    el("heroDrawSub").textContent = cfg.heroDrawSub;
    el("placeholderText").textContent = cfg.placeholder;
    el("placeholderSub").textContent = cfg.placeholderSub;
    el("btnSubmitText").textContent = cfg.submit;
    el("btnSealChip").textContent = cfg.sealChip;

    el("btnResetTopText").textContent = cfg.resetTop;
    el("btnPosterText").textContent = cfg.posterBtn;
    el("hdrDirectVerdict").textContent = cfg.hdrDirectVerdict;
    el("tabHeart").textContent = cfg.tabHeart;
    el("tabGlyph").textContent = cfg.tabGlyph;
    el("tabScience").textContent = cfg.tabScience;
    el("hdrBrushMirror").textContent = cfg.hdrBrushMirror;
    el("hdrGlyphDissection").textContent = cfg.hdrGlyphDissection;
    el("hdrScienceRationale").textContent = cfg.hdrScienceRationale;

    el("lblDeepBadge").textContent = cfg.deepBadge;
    el("plan1Badge").textContent = cfg.plan1Badge;
    el("plan1Name").textContent = cfg.plan1Name;
    el("plan1Orig").textContent = cfg.plan1Orig;
    el("plan1Price").textContent = cfg.plan1Price;
    el("plan1Desc").textContent = cfg.plan1Desc;
    el("plan2Name").textContent = cfg.plan2Name;
    el("plan2Price").textContent = cfg.plan2Price;
    el("plan2Desc").textContent = cfg.plan2Desc;
    el("lblDualBond").textContent = cfg.dualBond;
    updatePaywallButtonText();

    el("lblUnlockedPill").textContent = cfg.unlockedPill;
    el("hdrCoreShift").textContent = cfg.hdrCoreShift;
    el("hdrThreeActions").textContent = cfg.hdrThreeActions;
    el("hdrTaboo").textContent = cfg.hdrTaboo;
    el("hdrTiming").textContent = cfg.hdrTiming;
    el("hdrFollowup").textContent = cfg.hdrFollowup;
    el("followupQuota").textContent = cfg.quotaFmt(followupRemaining);
    el("followupInput").placeholder = cfg.followupPlaceholder;
    el("btnSendFollowup").textContent = cfg.sendBtn;
    const isMobileTouch = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent) || navigator.maxTouchPoints > 1;
    el("modalTitle").textContent = cfg.modalTitle;
    el("posterAlbumTip").innerHTML = cfg.albumTipHtml;
    el("btnDownloadText").textContent = isMobileTouch ? cfg.downloadBtnMobile : cfg.downloadBtnDesktop;

    // Topic Bar
    const bar = el("domainBar");
    bar.innerHTML = "";
    cfg.domains.forEach((d, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "seg-btn" + (idx === selectedDomainIdx ? " active" : "");
      btn.textContent = d;
      btn.addEventListener("click", () => {
        selectedDomainIdx = idx;
        applyMarketUI();
      });
      bar.appendChild(btn);
    });

    // Curated Prompts
    const qWrap = el("quickQuestions");
    qWrap.innerHTML = "";
    (cfg.quickPrompts[selectedDomainIdx] || []).forEach((qText) => {
      const chip = document.createElement("button");
      chip.type = "button";
      chip.className = "curated-chip";
      const span = document.createElement("span");
      span.textContent = qText;
      chip.appendChild(span);
      chip.addEventListener("click", () => {
        el("questionInput").value = qText;
        checkSelectionQuestionAutoOpen();
      });
      qWrap.appendChild(chip);
    });

    // Mode & Flash-Imprint Sigil Tray
    const tray = el("traceChips");
    tray.innerHTML = "";
    cfg.modes.forEach((m) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "sigil-pill" + (activeModeKey === m.key ? " active" : "");
      btn.innerHTML = `
        <span class="s-glyph">${m.glyph}</span>
        <span class="s-meta">
          <span class="s-name">${m.name}</span>
          <span class="s-sub">${m.sub}</span>
        </span>
      `;
      btn.addEventListener("click", () => {
        if (ritualActive) return;
        activeModeKey = m.key;
        strokes = [];
        firstStrokeDelayMs = null;
        contemplationStart = Date.now();
        el("ritualSeal").classList.remove("stamped");
        updateMiniRefPill();
        applyMarketUI();
        if (m.key && m.key !== "FREE_3STROKE") {
          triggerFlashImprint(m.key);
        }
      });
      tray.appendChild(btn);
    });

    updateMiniRefPill();
    redrawAllStrokes();
  }

  function enterDrawScreen(clearQuestion = false) {
    if (clearQuestion) {
      el("questionInput").value = "";
      el("optionsInput").value = "";
    }
    const cfg = MARKET_CONFIG[market];
    const q = el("questionInput").value.trim();
    el("drawQuestionWhisper").textContent = q || (cfg.lang === "en" ? "Cold Brushwork Reading" : "无字盲断");
    strokes = [];
    currentStroke = null;
    rewriteCount = 0;
    undoCount = 0;
    firstStrokeDelayMs = null;
    contemplationStart = Date.now();
    el("ritualSeal").classList.remove("stamped");
    trackEvent("draw_start", { blind: clearQuestion, mode: activeModeKey || "free" });
    showScreen("screenDraw");
    redrawAllStrokes();

    // If a sigil is pre-selected (e.g. Global default '山'), flash-imprint it for 1.35s then vanish!
    if (activeModeKey && activeModeKey !== "FREE_3STROKE") {
      triggerFlashImprint(activeModeKey);
    }
  }

  function populateDeepProtocol(dg) {
    if (!dg) return;
    el("resCoreShift").textContent = dg.core_shift || "";
    const wrap = el("resThreeActions");
    wrap.innerHTML = "";
    (dg.three_actions || []).forEach((act, idx) => {
      const div = document.createElement("div");
      div.className = "move-row";
      const st = document.createElement("strong");
      st.textContent = `0${idx + 1} · ${act.title || ""}`;
      const sp = document.createElement("span");
      sp.textContent = act.detail || "";
      div.appendChild(st);
      div.appendChild(sp);
      wrap.appendChild(div);
    });
    el("resTaboo").textContent = dg.taboo || "";
    el("resTiming").textContent = dg.timing_window || "";
  }

  function renderResultScreen(r) {
    const cfg = MARKET_CONFIG[market];
    showScreen("screenResult");
    switchLensTab("heart");

    const echo = el("resQuestionEcho");
    echo.innerHTML = "";
    const prefix = document.createElement("span");
    prefix.textContent = `${r._category} · `;
    const strong = document.createElement("strong");
    strong.textContent = r._question
      ? (r._optionsNote ? `${r._question} (${r._optionsNote})` : r._question)
      : (cfg.lang === "en" ? "Cold Subconscious Brushwork" : "盲写潜意识投射");
    echo.appendChild(prefix);
    echo.appendChild(strong);

    el("resGlyphImg").src = r._pureArtUrl;
    el("resVerdictSeal").textContent = r.verdict_seal || (cfg.lang === "en" ? "VERDICT" : "直断");
    const ch = r.detected_char || "字";
    el("resDetectedChar").textContent = cfg.lang === "en" ? `Sigil ${ch}` : `「${ch}」`;
    el("resPinyinMeaning").textContent = r.pinyin_meaning || "";
    el("resMethodTag").textContent = r.classical_method_tag || (cfg.lang === "en" ? "Spatial Biometrics" : "字触心画");

    el("resDirectVerdict").textContent = r.direct_verdict || "";
    const lotVerse = r.talisman_prophecy || r.oracle_aphorism || "";
    el("resProphecy").textContent = lotVerse ? `「 ${lotVerse} 」` : "";

    const chips = el("resTeleBadges");
    chips.innerHTML = "";
    (r.telemetry_badges || []).slice(0, 3).forEach((b) => {
      const s = document.createElement("span");
      s.className = "bio-chip";
      s.textContent = b;
      chips.appendChild(s);
    });

    el("resBrushMirror").textContent = r.brush_mirror || "";
    el("resGlyphDissection").textContent = r.glyph_dissection || "";
    el("resScienceRationale").textContent = r.scientific_rationale || "";
    el("resPaywallTeaser").textContent = r.paywall_teaser || "";

    populateDeepProtocol(r.deep_guidance || {});

    if (el("wechatQrBox")) el("wechatQrBox").classList.add("hidden");
    const isUnlocked = Boolean(r._isUnlocked);
    el("paywallLocked").classList.toggle("hidden", isUnlocked);
    el("paywallUnlocked").classList.toggle("hidden", !isUnlocked);
    el("btnUnlock").disabled = false;
    updatePaywallButtonText();

    followupRemaining = typeof r._followupRemaining === "number" ? r._followupRemaining : 2;
    el("followupQuota").textContent = cfg.quotaFmt(followupRemaining);
    const thread = el("followupThread");
    thread.innerHTML = "";
    (r._followups || []).forEach((turn) => {
      const uDiv = document.createElement("div");
      uDiv.className = "chat-bubble chat-user";
      uDiv.textContent = turn.q;
      thread.appendChild(uDiv);
      const aDiv = document.createElement("div");
      aDiv.className = "chat-bubble chat-oracle";
      aDiv.textContent = turn.a;
      thread.appendChild(aDiv);
    });
    el("followupInput").disabled = followupRemaining <= 0;
    el("btnSendFollowup").disabled = followupRemaining <= 0;
  }

  function wrapCanvasText(ctx, text, x, y, maxWidth, lineHeight, maxLines = 6) {
    if (!text) return y;
    const isSpaceLang = text.split(" ").length > 4 && !/[\u4e00-\u9fa5]{4,}/.test(text);
    const units = isSpaceLang ? text.split(" ") : Array.from(text);
    let line = "";
    let lineCount = 0;

    for (let n = 0; n < units.length; n++) {
      const sep = isSpaceLang && line ? " " : "";
      const testLine = line + sep + units[n];
      if (ctx.measureText(testLine).width > maxWidth && line) {
        ctx.fillText(line, x, y);
        line = units[n];
        y += lineHeight;
        lineCount++;
        if (lineCount >= maxLines - 1) {
          const rest = units.slice(n).join(isSpaceLang ? " " : "");
          let clipped = rest;
          while (ctx.measureText(clipped + "…").width > maxWidth && clipped.length > 0) {
            clipped = clipped.slice(0, -1);
          }
          ctx.fillText(clipped + (clipped.length < rest.length ? "…" : ""), x, y);
          return y + lineHeight;
        }
      } else {
        line = testLine;
      }
    }
    if (line) {
      ctx.fillText(line, x, y);
      y += lineHeight;
    }
    return y;
  }

  // ==========================================================================
  // MINIMALIST ENIGMATIC PROPHECY TALISMAN CARD (一字成谶 · 极简高分享欲黑金卦签)
  // ==========================================================================
  function renderSharePoster() {
    if (!lastReading) return;
    const isGlobal = market === "global";
    const cfg = MARKET_CONFIG[market];
    const c = el("posterCanvas");
    const W = 900;
    const H = isGlobal ? 1600 : 1200;
    c.width = W;
    c.height = H;
    const ctx = c.getContext("2d");

    // 1. Deep Obsidian Lacquer Background
    ctx.fillStyle = "#07070b";
    ctx.fillRect(0, 0, W, H);

    // Warm Golden & Subtle Cinnabar Sanctuary Glow
    const centerY = isGlobal ? 520 : 410;
    const glow = ctx.createRadialGradient(W / 2, centerY, 24, W / 2, centerY, 480);
    glow.addColorStop(0, "rgba(224, 180, 96, 0.24)");
    glow.addColorStop(0.5, "rgba(184, 51, 42, 0.07)");
    glow.addColorStop(1, "rgba(7, 7, 11, 0)");
    ctx.fillStyle = glow;
    ctx.fillRect(0, 0, W, H);

    // 2. Sacred Talisman Double Gold Hairline Border + Corner Ornaments
    ctx.strokeStyle = "rgba(232, 194, 120, 0.36)";
    ctx.lineWidth = 2;
    ctx.strokeRect(40, 40, W - 80, H - 80);
    ctx.strokeStyle = "rgba(232, 194, 120, 0.14)";
    ctx.lineWidth = 1;
    ctx.strokeRect(54, 54, W - 108, H - 108);

    // Corner filigree ticks
    const tk = 26;
    ctx.strokeStyle = "#e8c47a";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(40, 40 + tk); ctx.lineTo(40, 40); ctx.lineTo(40 + tk, 40);
    ctx.moveTo(W - 40 - tk, 40); ctx.lineTo(W - 40, 40); ctx.lineTo(W - 40, 40 + tk);
    ctx.moveTo(40, H - 40 - tk); ctx.lineTo(40, H - 40); ctx.lineTo(40 + tk, H - 40);
    ctx.moveTo(W - 40 - tk, H - 40); ctx.lineTo(W - 40, H - 40); ctx.lineTo(W - 40, H - 40 - tk);
    ctx.stroke();

    // 3. Top Celestial Lot Header
    const dateStr = new Date().toISOString().slice(0, 10).replace(/-/g, ".");
    const topY = isGlobal ? 132 : 110;
    ctx.fillStyle = "#f2d99d";
    ctx.font = isGlobal
      ? '700 24px "Cinzel", Georgia, serif'
      : 'bold 26px "Songti SC", "STSong", serif';
    ctx.textAlign = "left";
    ctx.fillText(`☲  ${cfg.brandTitle}`, 88, topY);

    ctx.fillStyle = "#a69d8e";
    ctx.font = '19px "SF Mono", -apple-system, sans-serif';
    ctx.textAlign = "right";
    ctx.fillText(isGlobal ? `SACRED LOT · ${dateStr}` : `天机灵签 · ${dateStr}`, W - 88, topY);

    // Subtle Trigram Crown above Medallion
    ctx.fillStyle = "rgba(226, 188, 115, 0.55)";
    ctx.font = '20px "Songti SC", serif';
    ctx.textAlign = "center";
    ctx.fillText("☰   ☲   ☵   ☷", W / 2, isGlobal ? 228 : 178);

    // 4. Centerpiece Astrolabe Altar showcasing User's Glowing 24K Gold Calligraphy
    const boxSize = isGlobal ? 490 : 410;
    const boxX = (W - boxSize) / 2;
    const boxY = isGlobal ? 268 : 206;

    ctx.fillStyle = "rgba(20, 18, 16, 0.76)";
    ctx.fillRect(boxX, boxY, boxSize, boxSize);
    ctx.strokeStyle = "rgba(242, 217, 157, 0.44)";
    ctx.lineWidth = 1.8;
    ctx.strokeRect(boxX, boxY, boxSize, boxSize);

    // Concentric Sacred Astrolabe Rings inside Talisman Box
    ctx.save();
    const mCx = boxX + boxSize / 2;
    const mCy = boxY + boxSize / 2;
    ctx.strokeStyle = "rgba(242, 217, 157, 0.18)";
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.arc(mCx, mCy, boxSize * 0.43, 0, Math.PI * 2);
    ctx.stroke();

    ctx.setLineDash([4, 9]);
    ctx.strokeStyle = "rgba(242, 217, 157, 0.12)";
    ctx.beginPath();
    ctx.arc(mCx, mCy, boxSize * 0.36, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();

    // User's actual molten-gold wolf-hair calligraphy (supports restored ?r=<id> image too!)
    const artSource = (lastReading && lastReading._pureArtImg && lastReading._pureArtImg.complete)
      ? lastReading._pureArtImg
      : inkCanvas;
    ctx.drawImage(artSource, boxX + 18, boxY + 18, boxSize - 36, boxSize - 36);

    // 5. Carved Cinnabar Oracle Seal Stamp
    const stamp = (lastReading.verdict_seal || (isGlobal ? "UNSEALED" : "天机既显")).toUpperCase();
    ctx.font = isGlobal
      ? '700 22px "Cinzel", Georgia, serif'
      : 'bold 24px "Songti SC", "STSong", serif';
    const pillW = Math.max(158, ctx.measureText(stamp).width + 52);
    const pillH = 52;
    const pillX = (W - pillW) / 2;
    const pillY = boxY + boxSize - 26;
    ctx.fillStyle = "#b93229";
    ctx.fillRect(pillX, pillY, pillW, pillH);
    ctx.strokeStyle = "rgba(255, 206, 196, 0.55)";
    ctx.lineWidth = 1.5;
    ctx.strokeRect(pillX, pillY, pillW, pillH);
    ctx.fillStyle = "#fff8f4";
    ctx.textAlign = "center";
    ctx.fillText(stamp, W / 2, pillY + 34);

    // 6. Enigmatic Lot Kicker ("✦ 一字成谶 ✦")
    let curY = pillY + (isGlobal ? 132 : 104);
    ctx.fillStyle = "#c99e52";
    ctx.font = isGlobal
      ? '600 19px "Cinzel", Georgia, serif'
      : '600 21px "Songti SC", "STSong", serif';
    ctx.textAlign = "center";
    ctx.fillText(
      isGlobal
        ? `✦   SIGIL  ${lastReading.detected_char || ""}  ·  ORACLE VERSE   ✦`
        : `✦   所书「${lastReading.detected_char || ""}」字  ·  灵签谶语   ✦`,
      W / 2,
      curY
    );

    // 7. THE PROPHECY VERSE ONLY (Poetic, mysterious, zero private plain-text leakage!)
    const prophecy =
      lastReading.talisman_prophecy ||
      lastReading.oracle_aphorism ||
      (isGlobal
        ? "Where the golden brush hesitated, the hidden gate was already opening."
        : "毫端微顿天机现，一笔收锋万象开。");

    curY += isGlobal ? 92 : 76;
    ctx.fillStyle = "#f7e2ad";
    ctx.font = isGlobal
      ? 'italic 600 44px "Cormorant Garamond", Georgia, serif'
      : 'bold 39px "Songti SC", "STSong", serif';
    ctx.textAlign = "center";
    curY = wrapCanvasText(
      ctx,
      isGlobal ? `“${prophecy}”` : `「 ${prophecy} 」`,
      W / 2,
      curY,
      W - 180,
      isGlobal ? 64 : 62,
      3
    );

    // Subtle Gold Ornament Line below Prophecy
    curY += isGlobal ? 36 : 26;
    ctx.strokeStyle = "rgba(226, 188, 115, 0.25)";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(W / 2 - 90, curY);
    ctx.lineTo(W / 2 + 90, curY);
    ctx.stroke();

    // 8. Gilded QR Talisman Seal + Viral Attribution Colophon
    const qrMat = lastReading._qrMatrix;
    if (Array.isArray(qrMat) && qrMat.length > 0) {
      const qrSize = isGlobal ? 112 : 92;
      const footerCenterY = H - (isGlobal ? 138 : 114);
      const qrX = isGlobal ? 96 : 94;
      const qrY = footerCenterY - qrSize / 2;

      // High-contrast champagne-gold seal ground (100% universal WeChat & iOS Camera recognition)
      ctx.fillStyle = "#ebd39c";
      ctx.fillRect(qrX, qrY, qrSize, qrSize);
      ctx.strokeStyle = "rgba(255, 240, 198, 0.7)";
      ctx.lineWidth = 1.5;
      ctx.strokeRect(qrX - 4, qrY - 4, qrSize + 8, qrSize + 8);

      const nMod = qrMat.length;
      const quiet = 2.5;
      const cell = qrSize / (nMod + quiet * 2);
      ctx.fillStyle = "#09080c";
      for (let r = 0; r < nMod; r++) {
        for (let col = 0; col < nMod; col++) {
          if (qrMat[r][col]) {
            const mx = qrX + (col + quiet) * cell;
            const my = qrY + (r + quiet) * cell;
            ctx.fillRect(mx, my, Math.ceil(cell), Math.ceil(cell));
          }
        }
      }

      const textX = qrX + qrSize + 26;
      ctx.textAlign = "left";
      ctx.fillStyle = "#e8c47a";
      ctx.font = isGlobal
        ? '600 22px "Cinzel", Georgia, serif'
        : 'bold 23px "Songti SC", "STSong", serif';
      ctx.fillText(cfg.qrInviteLine, textX, footerCenterY - 8);

      ctx.fillStyle = "#8f8678";
      ctx.font = '18px "SF Mono", -apple-system, sans-serif';
      ctx.fillText(cfg.posterBrand, textX, footerCenterY + 24);
    } else {
      ctx.fillStyle = "#8f8678";
      ctx.font = '19px "SF Mono", -apple-system, sans-serif';
      ctx.textAlign = "center";
      ctx.fillText(cfg.posterBrand, W / 2, H - 84);
    }

    // Write directly into real <img> so iPhone Safari / WeChat supports Long-Press -> Save to Photos Album!
    const dataUrl = c.toDataURL("image/png");
    const previewImg = el("posterPreviewImg");
    if (previewImg) {
      previewImg.src = dataUrl;
    }
  }

  // ==========================================================================
  // COVER PORTAL STARDUST & MORPHING GLYPH ENGINE
  // ==========================================================================
  function setupCoverPortal() {
    const dustCvs = el("coverDustCanvas");
    const morphNode = el("coverMorphGlyph");
    if (!dustCvs || !morphNode) return;
    const dCtx = dustCvs.getContext("2d");

    const motes = Array.from({ length: 34 }, () => ({
      x: Math.random() * dustCvs.width,
      y: Math.random() * dustCvs.height,
      r: 0.9 + Math.random() * 2.2,
      vy: -0.22 - Math.random() * 0.45,
      vx: (Math.random() - 0.5) * 0.28,
      a: 0.18 + Math.random() * 0.65,
      phase: Math.random() * Math.PI * 2,
    }));

    function tickCoverDust() {
      const coverVisible = !el("screenCover").classList.contains("hidden");
      if (coverVisible) {
        dCtx.clearRect(0, 0, dustCvs.width, dustCvs.height);
        const t = Date.now() * 0.002;
        for (const m of motes) {
          m.x += m.vx;
          m.y += m.vy;
          if (m.y < -10) {
            m.y = dustCvs.height + 10;
            m.x = Math.random() * dustCvs.width;
          }
          const twinkle = m.a * (0.55 + 0.45 * Math.sin(t + m.phase));
          dCtx.fillStyle = `rgba(246, 218, 152, ${twinkle})`;
          dCtx.beginPath();
          dCtx.arc(m.x, m.y, m.r, 0, Math.PI * 2);
          dCtx.fill();
        }
      }
      requestAnimationFrame(tickCoverDust);
    }
    requestAnimationFrame(tickCoverDust);

    let glyphIdx = 0;
    setInterval(() => {
      if (el("screenCover").classList.contains("hidden")) return;
      const list = MARKET_CONFIG[market].morphGlyphs || ["机", "心", "道"];
      glyphIdx = (glyphIdx + 1) % list.length;
      morphNode.classList.add("fading");
      setTimeout(() => {
        morphNode.textContent = list[glyphIdx];
        morphNode.classList.remove("fading");
      }, 480);
    }, 2800);

    const enterFromCover = () => {
      playSacredTone(432, 1.4, false);
      trackEvent("enter_sanctuary");
      showScreen("screenAsk");
    };
    el("btnEnterSanctuary").addEventListener("click", enterFromCover);
    el("coverPortalBtn").addEventListener("click", enterFromCover);
  }

  async function syncServerConfig() {
    try {
      const resp = await fetch("/api/config", { headers: { "X-Client-Id": clientId } });
      const data = await resp.json();
      if (data && data.ok) {
        serverPayments = data.payments || serverPayments;
        activePass = data.active_pass || null;
        updatePaywallButtonText();
      }
    } catch (_e) {}
  }

  async function restoreSavedReadingIfPresent() {
    const savedRid = (urlParams.get("r") || "").trim();
    const orderParam = (urlParams.get("order") || "").trim();
    const sessionParam = (urlParams.get("session_id") || "").trim();
    if (!savedRid) return false;

    try {
      if (orderParam) {
        await fetch(
          `/api/pay/status?order_id=${encodeURIComponent(orderParam)}&session_id=${encodeURIComponent(sessionParam)}`,
          { headers: { "X-Client-Id": clientId } }
        ).catch(() => {});
      }

      const resp = await fetch(`/api/reading/${encodeURIComponent(savedRid)}`, {
        headers: { "X-Client-Id": clientId },
      });
      const data = await resp.json();
      if (!resp.ok || !data.ok || !data.record) return false;

      const rec = data.record;
      if (rec.market === "cn" || rec.market === "global") {
        market = rec.market;
        applyMarketUI();
      }

      let restoredImg = null;
      if (rec.pure_art_png) {
        restoredImg = new Image();
        await new Promise((resolve) => {
          restoredImg.onload = resolve;
          restoredImg.onerror = resolve;
          restoredImg.src = rec.pure_art_png;
        });
        iCtx.clearRect(0, 0, inkCanvas.width, inkCanvas.height);
        iCtx.drawImage(restoredImg, 0, 0, inkCanvas.width, inkCanvas.height);
      }

      lastReading = {
        ...(rec.reading || {}),
        deep_guidance: rec.deep_guidance || null,
        _readingId: rec.reading_id,
        _isUnlocked: Boolean(rec.is_unlocked),
        _unlockPlan: rec.unlock_plan || "",
        _followupRemaining: rec.followup_remaining,
        _followups: rec.followups || [],
        _shareUrl: rec.share_url || window.location.origin,
        _qrMatrix: rec.qr_matrix || null,
        _market: market,
        _question: rec.question || "",
        _optionsNote: rec.options_note || "",
        _category: rec.category || "",
        _telemetry: rec.telemetry || {},
        _pureArtUrl: rec.pure_art_png || "",
        _pureArtImg: restoredImg,
      };

      renderResultScreen(lastReading);

      if (!rec.deep_ready) {
        fetch("/api/deep", {
          method: "POST",
          headers: { "Content-Type": "application/json", "X-Client-Id": clientId },
          body: JSON.stringify({ reading_id: rec.reading_id }),
        })
          .then((r) => r.json())
          .then((res) => {
            if (res && res.deep_guidance) {
              lastReading.deep_guidance = res.deep_guidance;
              populateDeepProtocol(res.deep_guidance);
            }
          })
          .catch(() => {});
      }
      return true;
    } catch (_e) {
      return false;
    }
  }

  // ==========================================================================
  // INITIALIZE APP
  // ==========================================================================
  function init() {
    setupBrushEvents();
    setupCoverPortal();
    applyMarketUI();
    showScreen("screenCover");
    requestAnimationFrame(animateFX);
    syncServerConfig();
    trackEvent("cover_view");
    if (initialRefId) {
      trackEvent("qr_referral_visit", { ref: initialRefId });
    }
    restoreSavedReadingIfPresent();

    document.querySelectorAll(".market-opt").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (ritualActive) return;
        const nextM = btn.dataset.market;
        if (nextM && nextM !== market) {
          market = nextM;
          activeModeKey = MARKET_CONFIG[market].defaultMode;
          strokes = [];
          firstStrokeDelayMs = null;
          flashAlpha = 0;
          const morphList = MARKET_CONFIG[market].morphGlyphs || ["机"];
          if (el("coverMorphGlyph")) el("coverMorphGlyph").textContent = morphList[0];
          applyMarketUI();
        }
      });
    });

    el("brandHomeBtn").addEventListener("click", () => {
      if (!ritualActive) showScreen("screenCover");
    });

    el("btnToggleCompare").addEventListener("click", () => {
      compareExpanded = !compareExpanded;
      el("compareInputWrap").classList.toggle("hidden", !compareExpanded);
      el("lblCompareToggle").textContent = compareExpanded
        ? MARKET_CONFIG[market].compareOpen
        : MARKET_CONFIG[market].compareClosed;
    });

    el("questionInput").addEventListener("input", checkSelectionQuestionAutoOpen);

    el("btnGoDraw").addEventListener("click", () => enterDrawScreen(false));
    el("btnBlindSkip").addEventListener("click", () => enterDrawScreen(true));
    el("btnBackToAsk").addEventListener("click", () => {
      if (!ritualActive) showScreen("screenAsk");
    });

    el("miniRefBadge").addEventListener("click", () => {
      if (!ritualActive && activeModeKey && activeModeKey !== "FREE_3STROKE") {
        triggerFlashImprint(activeModeKey);
      }
    });

    el("btnUndo").addEventListener("click", () => {
      if (!ritualActive && strokes.length > 0) {
        strokes.pop();
        undoCount += 1;
        redrawAllStrokes();
      }
    });

    el("btnClear").addEventListener("click", () => {
      if (!ritualActive && strokes.length > 0) {
        strokes = [];
        rewriteCount += 1;
        firstStrokeDelayMs = null;
        contemplationStart = Date.now();
        el("ritualSeal").classList.remove("stamped");
        redrawAllStrokes();
        if (activeModeKey && activeModeKey !== "FREE_3STROKE") {
          triggerFlashImprint(activeModeKey);
        }
      }
    });

    el("btnSubmit").addEventListener("click", submitDivination);
    el("btnResetTop").addEventListener("click", () => showScreen("screenAsk"));

    ["tabHeart", "tabGlyph", "tabScience"].forEach((id) => {
      el(id).addEventListener("click", () => switchLensTab(el(id).dataset.lens));
    });

    el("planSingle").addEventListener("click", () => {
      selectedPlan = "single";
      updatePaywallButtonText();
    });
    el("planPass").addEventListener("click", () => {
      selectedPlan = "pass";
      updatePaywallButtonText();
    });

    el("btnUnlock").addEventListener("click", async () => {
      if (!lastReading) return;
      const btn = el("btnUnlock");
      btn.disabled = true;
      el("btnUnlockText").textContent = market === "global" ? "Opening Secure Checkout…" : "正在开启秘卷…";

      try {
        if (deepGuidancePromise) {
          await deepGuidancePromise;
        }
        const isMobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent) || navigator.maxTouchPoints > 1;
        const resp = await fetch("/api/pay/create", {
          method: "POST",
          headers: { "Content-Type": "application/json", "X-Client-Id": clientId },
          body: JSON.stringify({
            reading_id: lastReading._readingId,
            market,
            plan: selectedPlan,
            is_mobile: isMobile,
          }),
        });
        const res = await resp.json();
        if (!resp.ok || !res.ok) throw new Error(res.error || "Checkout failed");

        if (res.mode === "unlocked") {
          lastReading._isUnlocked = true;
          if (res.deep_guidance) {
            lastReading.deep_guidance = res.deep_guidance;
            populateDeepProtocol(res.deep_guidance);
          }
          el("paywallLocked").classList.add("hidden");
          el("paywallUnlocked").classList.remove("hidden");
          return;
        }

        if (res.mode === "redirect" && res.checkout_url) {
          window.location.href = res.checkout_url;
          return;
        }

        if (res.mode === "wechat_qr" && res.qr_image_url) {
          el("wechatQrImg").src = res.qr_image_url;
          el("wechatQrBox").classList.remove("hidden");
          if (qrPollTimer) clearInterval(qrPollTimer);
          qrPollTimer = setInterval(async () => {
            try {
              const st = await fetch(`/api/pay/status?order_id=${encodeURIComponent(res.order_id)}`, {
                headers: { "X-Client-Id": clientId },
              }).then((r) => r.json());
              if (st && st.paid) {
                clearInterval(qrPollTimer);
                lastReading._isUnlocked = true;
                if (st.deep_guidance) {
                  lastReading.deep_guidance = st.deep_guidance;
                  populateDeepProtocol(st.deep_guidance);
                }
                el("paywallLocked").classList.add("hidden");
                el("paywallUnlocked").classList.remove("hidden");
              }
            } catch (_e) {}
          }, 2200);
          return;
        }

        if (res.mode === "code_shop" || res.mode === "redeem_only") {
          el("redeemFormWrap").classList.remove("hidden");
          if (res.buy_code_url) {
            window.open(res.buy_code_url, "_blank");
          } else if (res.message) {
            alert(res.message);
          }
        }
      } catch (err) {
        alert((market === "global" ? "Checkout Error: " : "启封异常：") + err.message);
      } finally {
        btn.disabled = false;
        updatePaywallButtonText();
      }
    });

    el("btnToggleRedeem").addEventListener("click", () => {
      el("redeemFormWrap").classList.toggle("hidden");
    });

    el("btnRedeemApply").addEventListener("click", async () => {
      if (!lastReading) return;
      const code = el("redeemCodeInput").value.trim();
      if (!code) return;
      el("btnRedeemApply").disabled = true;
      try {
        const resp = await fetch("/api/pay/redeem", {
          method: "POST",
          headers: { "Content-Type": "application/json", "X-Client-Id": clientId },
          body: JSON.stringify({
            reading_id: lastReading._readingId,
            code,
            market,
          }),
        });
        const res = await resp.json();
        if (!resp.ok || !res.ok) throw new Error(res.error || "Invalid code");
        lastReading._isUnlocked = true;
        if (res.deep_guidance) {
          lastReading.deep_guidance = res.deep_guidance;
          populateDeepProtocol(res.deep_guidance);
        }
        el("redeemCodeInput").value = "";
        el("paywallLocked").classList.add("hidden");
        el("paywallUnlocked").classList.remove("hidden");
      } catch (err) {
        alert(err.message);
      } finally {
        el("btnRedeemApply").disabled = false;
      }
    });

    el("btnOpenPoster").addEventListener("click", () => {
      trackEvent("poster_open");
      renderSharePoster();
      el("posterModal").classList.remove("hidden");
    });

    el("btnCloseModal").addEventListener("click", () => el("posterModal").classList.add("hidden"));
    el("posterModal").addEventListener("click", (evt) => {
      if (evt.target === el("posterModal")) el("posterModal").classList.add("hidden");
    });

    // Save to Photos Album (Web Share API Level 2 on HTTPS -> Long-Press Guide on Mobile LAN -> Download on Desktop)
    el("btnDownloadPoster").addEventListener("click", async () => {
      trackEvent("poster_save");
      const cfg = MARKET_CONFIG[market];
      const cvs = el("posterCanvas");
      const ch = (lastReading && lastReading.detected_char) || "sigil";
      const fileName = `glyph-oracle-${market}-${ch}-${Date.now()}.png`;
      const isMobileTouch = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent) || navigator.maxTouchPoints > 1;

      // 1. Try Native iOS / Android System Share Sheet ("Save Image" goes directly to Camera Roll!)
      if (navigator.share && navigator.canShare) {
        try {
          const blob = await new Promise((resolve) => cvs.toBlob(resolve, "image/png"));
          if (blob) {
            const file = new File([blob], fileName, { type: "image/png" });
            if (navigator.canShare({ files: [file] })) {
              await navigator.share({
                files: [file],
                title: cfg.brandTitle,
              });
              return;
            }
          }
        } catch (err) {
          if (err && err.name === "AbortError") return;
        }
      }

      // 2. On Mobile non-HTTPS LAN (where iOS disables navigator.share and dumps <a download> into hidden Files app):
      //    Pulse the real <img> card and prompt native 1-second Long-Press -> "存储到‘照片’ / Save to Photos"!
      if (isMobileTouch) {
        const wrap = document.querySelector(".poster-wrap");
        if (wrap) {
          wrap.classList.remove("pulse-guide");
          void wrap.offsetWidth;
          wrap.classList.add("pulse-guide");
        }
        alert(cfg.longPressAlert);
        return;
      }

      // 3. Desktop Mac / PC: Standard PNG file download
      const link = document.createElement("a");
      link.download = fileName;
      link.href = cvs.toDataURL("image/png");
      link.click();
    });

    el("followupForm").addEventListener("submit", async (evt) => {
      evt.preventDefault();
      if (followupRemaining <= 0 || !lastReading) return;
      const cfg = MARKET_CONFIG[market];
      const input = el("followupInput");
      const q = input.value.trim();
      if (!q) return;

      input.value = "";
      input.disabled = true;
      el("btnSendFollowup").disabled = true;

      const thread = el("followupThread");
      const uDiv = document.createElement("div");
      uDiv.className = "chat-bubble chat-user";
      uDiv.textContent = q;
      thread.appendChild(uDiv);

      const aDiv = document.createElement("div");
      aDiv.className = "chat-bubble chat-oracle";
      aDiv.textContent = cfg.lang === "en" ? "Reading your golden strokes…" : "正在紧扣金墨字象深推…";
      thread.appendChild(aDiv);

      try {
        const resp = await fetch("/api/followup", {
          method: "POST",
          headers: { "Content-Type": "application/json", "X-Client-Id": clientId },
          body: JSON.stringify({
            reading_id: lastReading._readingId || "",
            lang: cfg.lang,
            question: q,
            context: {
              detected_char: lastReading.detected_char,
              original_question: lastReading._question,
              options_note: lastReading._optionsNote,
              direct_verdict: lastReading.direct_verdict,
              brush_mirror: lastReading.brush_mirror,
              glyph_dissection: lastReading.glyph_dissection,
              core_shift: lastReading.deep_guidance && lastReading.deep_guidance.core_shift,
            },
          }),
        });
        const data = await resp.json();
        if (!resp.ok || !data.ok) throw new Error(data.error || "Failed");
        aDiv.textContent = data.answer;
        followupRemaining = typeof data.followup_remaining === "number"
          ? data.followup_remaining
          : Math.max(0, followupRemaining - 1);
        el("followupQuota").textContent = cfg.quotaFmt(followupRemaining);
      } catch (err) {
        aDiv.textContent =
          (cfg.lang === "en" ? "Channel busy — tap Ask to retry (" : "通道瞬时拥堵，问题已保留，直接点追问即可重试（") +
          err.message +
          (cfg.lang === "en" ? ")" : "）");
        input.value = q;
      } finally {
        if (followupRemaining > 0) {
          input.disabled = false;
          el("btnSendFollowup").disabled = false;
          input.focus();
        }
      }
    });
  }

  document.addEventListener("DOMContentLoaded", init);
})();
