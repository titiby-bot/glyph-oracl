"""
Dual-Market Payment Gateway Adapter for Glyph Oracle (一字触机).
Zero external dependencies (Python 3 stdlib urllib + hmac + hashlib).

Supported Providers:
  - Global ($ USD):
      1. Stripe Checkout (Apple Pay / Google Pay / Cards) via STRIPE_SECRET_KEY
      2. Creem Checkout (Solo-founder global merchant of record) via CREEM_API_KEY
      3. Lemon Squeezy Hosted Checkout via LEMONSQUEEZY_SINGLE_URL / LEMONSQUEEZY_PASS_URL
  - China (¥ CNY):
      1. Xunhupay / 虎皮椒 WeChat Pay H5 & Native QR via XUNHUPAY_APPID + XUNHUPAY_APPSECRET
      2. Auto-Ship Redeem Code Shop (面包多 / 小红书 / 发卡网) via CN_BUY_CODE_URL
  - Built-in Redeem Code System (works across both CN & Global without third-party keys)
  - Sandbox Preview Mode (when PAYMENT_MODE=auto and no live keys are configured yet)
"""

import hashlib
import hmac
import json
import time
import urllib.error
import urllib.parse
import urllib.request


PLAN_CATALOG = {
    ("cn", "single"): {
        "amount_cents": 390,
        "currency": "CNY",
        "display": "¥3.9",
        "title": "一字触机 · 单次深度破局处方",
    },
    ("cn", "pass"): {
        "amount_cents": 1680,
        "currency": "CNY",
        "display": "¥16.8",
        "title": "一字触机 · 三次随心卡",
    },
    ("global", "single"): {
        "amount_cents": 199,
        "currency": "USD",
        "display": "$1.99",
        "title": "GLYPH ORACLE · Single Deep Talisman Protocol",
    },
    ("global", "pass"): {
        "amount_cents": 699,
        "currency": "USD",
        "display": "$6.99",
        "title": "GLYPH ORACLE · 7-Day Unlimited Oracle Pass",
    },
}


def get_payment_capabilities(env: dict) -> dict:
    mode = (env.get("PAYMENT_MODE") or "auto").strip().lower()
    has_stripe = bool(env.get("STRIPE_SECRET_KEY"))
    has_creem = bool(env.get("CREEM_API_KEY"))
    has_lemon = bool(env.get("LEMONSQUEEZY_SINGLE_URL") or env.get("LEMONSQUEEZY_PASS_URL"))
    has_xunhu = bool(env.get("XUNHUPAY_APPID") and env.get("XUNHUPAY_APPSECRET"))
    single_code_url = (env.get("CN_SINGLE_CODE_URL") or env.get("CN_BUY_CODE_URL") or "").strip()
    pass_code_url = (env.get("CN_PASS_CODE_URL") or single_code_url).strip()

    global_provider = (
        "stripe"
        if has_stripe
        else ("creem" if has_creem else ("lemonsqueezy" if has_lemon else ("redeem_only" if mode == "live" else "sandbox")))
    )
    cn_provider = (
        "xunhupay"
        if has_xunhu
        else ("code_shop" if single_code_url else ("redeem_only" if mode == "live" else "sandbox"))
    )
    return {
        "payment_mode": mode,
        "cn_provider": cn_provider,
        "global_provider": global_provider,
        "cn_buy_code_url": single_code_url,
        "cn_single_code_url": single_code_url,
        "cn_pass_code_url": pass_code_url,
        "redeem_enabled": True,
    }


def create_stripe_checkout(
    env: dict,
    order_id: str,
    reading_id: str,
    plan_info: dict,
    public_base: str,
) -> dict:
    secret_key = env["STRIPE_SECRET_KEY"].strip()
    success_url = f"{public_base}/?r={reading_id}&order={order_id}&session_id={{CHECKOUT_SESSION_ID}}"
    cancel_url = f"{public_base}/?r={reading_id}"

    form_data = {
        "mode": "payment",
        "client_reference_id": order_id,
        "success_url": success_url,
        "cancel_url": cancel_url,
        "line_items[0][quantity]": "1",
        "line_items[0][price_data][currency]": plan_info["currency"].lower(),
        "line_items[0][price_data][unit_amount]": str(plan_info["amount_cents"]),
        "line_items[0][price_data][product_data][name]": plan_info["title"],
        "metadata[order_id]": order_id,
        "metadata[reading_id]": reading_id,
    }
    encoded = urllib.parse.urlencode(form_data).encode("utf-8")
    req = urllib.request.Request(
        "https://api.stripe.com/v1/checkout/sessions",
        data=encoded,
        method="POST",
        headers={
            "Authorization": f"Bearer {secret_key}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return {
        "mode": "redirect",
        "provider": "stripe",
        "checkout_url": body["url"],
        "external_id": body["id"],
    }


def verify_stripe_session(env: dict, session_id: str) -> tuple:
    """Synchronously check Stripe Checkout Session payment_status on redirect back."""
    secret_key = (env.get("STRIPE_SECRET_KEY") or "").strip()
    if not secret_key or not session_id:
        return (False, "")
    url = f"https://api.stripe.com/v1/checkout/sessions/{urllib.parse.quote(session_id)}"
    req = urllib.request.Request(
        url,
        method="GET",
        headers={"Authorization": f"Bearer {secret_key}"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    paid = body.get("payment_status") == "paid"
    order_id = (body.get("metadata") or {}).get("order_id") or body.get("client_reference_id") or ""
    return (paid, order_id)


def verify_stripe_webhook(raw_body: bytes, sig_header: str, webhook_secret: str) -> dict:
    """Verify Stripe-Signature HMAC-SHA256 header and return parsed event dict."""
    if not sig_header or not webhook_secret:
        raise ValueError("Missing Stripe signature or webhook secret")
    parts = {}
    sigs = []
    for item in sig_header.split(","):
        if "=" in item:
            k, v = item.strip().split("=", 1)
            if k == "v1":
                sigs.append(v)
            else:
                parts[k] = v
    ts = parts.get("t")
    if not ts or not sigs:
        raise ValueError("Malformed Stripe-Signature header")
    if abs(time.time() - int(ts)) > 300:
        raise ValueError("Stripe webhook timestamp outside tolerance")

    signed_payload = f"{ts}.".encode("utf-8") + raw_body
    expected = hmac.new(webhook_secret.encode("utf-8"), signed_payload, hashlib.sha256).hexdigest()
    if not any(hmac.compare_digest(expected, s) for s in sigs):
        raise ValueError("Invalid Stripe webhook signature")
    return json.loads(raw_body.decode("utf-8"))


def create_creem_checkout(
    env: dict,
    order_id: str,
    reading_id: str,
    plan: str,
    public_base: str,
) -> dict:
    api_key = env["CREEM_API_KEY"].strip()
    prod_id = (
        env.get("CREEM_PASS_PRODUCT_ID")
        if plan == "pass"
        else env.get("CREEM_SINGLE_PRODUCT_ID")
    )
    if not prod_id:
        raise RuntimeError("Missing CREEM_SINGLE_PRODUCT_ID / CREEM_PASS_PRODUCT_ID in .env")
    payload = {
        "product_id": prod_id.strip(),
        "request_id": order_id,
        "success_url": f"{public_base}/?r={reading_id}&order={order_id}",
        "metadata": {"order_id": order_id, "reading_id": reading_id},
    }
    base = (env.get("CREEM_BASE_URL") or "https://api.creem.io").rstrip("/")
    req = urllib.request.Request(
        f"{base}/v1/checkouts",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={"x-api-key": api_key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return {
        "mode": "redirect",
        "provider": "creem",
        "checkout_url": body["checkout_url"],
        "external_id": body.get("id", ""),
    }


def create_lemonsqueezy_checkout(
    env: dict,
    order_id: str,
    reading_id: str,
    plan: str,
) -> dict:
    url = (
        env.get("LEMONSQUEEZY_PASS_URL")
        if plan == "pass"
        else env.get("LEMONSQUEEZY_SINGLE_URL")
    )
    if not url:
        raise RuntimeError("Missing LEMONSQUEEZY checkout URL")
    sep = "&" if "?" in url else "?"
    qs = urllib.parse.urlencode(
        {
            "checkout[custom][order_id]": order_id,
            "checkout[custom][reading_id]": reading_id,
        }
    )
    return {
        "mode": "redirect",
        "provider": "lemonsqueezy",
        "checkout_url": f"{url.strip()}{sep}{qs}",
        "external_id": "",
    }


def _xunhupay_sign(params: dict, appsecret: str) -> str:
    items = [
        f"{k}={v}"
        for k, v in sorted(params.items())
        if k != "hash" and v is not None and str(v) != ""
    ]
    raw = "&".join(items) + appsecret
    return hashlib.md5(raw.encode("utf-8")).hexdigest()


def create_xunhupay_checkout(
    env: dict,
    order_id: str,
    reading_id: str,
    plan_info: dict,
    public_base: str,
    is_mobile: bool = True,
) -> dict:
    appid = env["XUNHUPAY_APPID"].strip()
    secret = env["XUNHUPAY_APPSECRET"].strip()
    gateway = (env.get("XUNHUPAY_GATEWAY_URL") or "https://api.xunhupay.com/payment/do.html").strip()

    params = {
        "version": "1.1",
        "appid": appid,
        "trade_order_id": order_id,
        "total_fee": f"{plan_info['amount_cents'] / 100:.2f}",
        "title": plan_info["title"],
        "time": str(int(time.time())),
        "notify_url": f"{public_base}/api/webhooks/xunhupay",
        "return_url": f"{public_base}/?r={reading_id}&order={order_id}",
        "callback_url": f"{public_base}/?r={reading_id}",
        "nonce_str": order_id[-10:],
    }
    # Personal Xunhupay accounts work out-of-the-box via universal `url` cashier without extra WAP whitelist;
    # only send type=WAP if explicitly enabled via XUNHUPAY_USE_WAP=1.
    if is_mobile and (env.get("XUNHUPAY_USE_WAP") or "").strip() == "1":
        params["type"] = "WAP"
        params["wap_url"] = public_base
        params["wap_name"] = "一字触机"

    params["hash"] = _xunhupay_sign(params, secret)
    encoded = urllib.parse.urlencode(params).encode("utf-8")
    req = urllib.request.Request(
        gateway,
        data=encoded,
        method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded", "Referer": public_base},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = json.loads(resp.read().decode("utf-8"))

    if int(body.get("errcode", -1)) != 0:
        raise RuntimeError(body.get("errmsg") or "WeChat payment gateway error")

    return {
        "mode": "redirect" if (is_mobile and body.get("url")) else "wechat_qr",
        "provider": "xunhupay",
        "checkout_url": body.get("url") or "",
        "qr_image_url": body.get("url_qrcode") or "",
        "external_id": str(body.get("openid") or ""),
    }


def query_xunhupay_order(env: dict, order_id: str) -> bool:
    """Actively query Xunhupay order status on return_url redirect to avoid webhook race conditions."""
    appid = (env.get("XUNHUPAY_APPID") or "").strip()
    secret = (env.get("XUNHUPAY_APPSECRET") or "").strip()
    if not appid or not secret or not order_id:
        return False
    query_url = (env.get("XUNHUPAY_QUERY_URL") or "https://api.xunhupay.com/payment/query.html").strip()
    params = {
        "appid": appid,
        "out_trade_order": order_id,
        "time": str(int(time.time())),
        "nonce_str": secrets.token_hex(6) if "secrets" in globals() else order_id[-10:],
    }
    params["hash"] = _xunhupay_sign(params, secret)
    req = urllib.request.Request(
        query_url,
        data=urllib.parse.urlencode(params).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(req, timeout=12) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    data = body.get("data") or {}
    return int(body.get("errcode", -1)) == 0 and data.get("status") == "OD"


def verify_xunhupay_webhook(form_dict: dict, appsecret: str) -> tuple:
    """Verify Xunhupay / 虎皮椒 MD5 callback signature."""
    if not appsecret:
        return (False, "")
    expected = _xunhupay_sign(form_dict, appsecret)
    got = (form_dict.get("hash") or "").strip().lower()
    if not hmac.compare_digest(expected.lower(), got):
        return (False, "")
    if form_dict.get("status") == "OD":
        return (True, form_dict.get("trade_order_id") or "")
    return (False, "")
