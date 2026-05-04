import re
from urllib.parse import quote
from flask import session, current_app

def normalize_phone_for_whatsapp(phone):
    if not phone:
        return None
    digits = re.sub(r'\D', '', phone)
    if digits.startswith('0') and len(digits) == 10:
        digits = '263' + digits[1:]
    elif digits.startswith('263') and len(digits) == 12:
        digits = digits
    elif len(digits) == 9 and not digits.startswith('0'):
        digits = '263' + digits
    else:
        if not digits.startswith('263'):
            digits = '263' + digits
    return f"+{digits}"

def get_current_currency():
    return session.get('currency', 'USD')

def get_exchange_rate():
    return current_app.config['EXCHANGE_RATE']

def localize_price(price_usd):
    if price_usd is None:
        return "N/A", ""
    currency = get_current_currency()
    if currency == 'ZiG':
        rate = get_exchange_rate()
        converted = price_usd * rate
        return f"{converted:.2f}", "ZiG"
    else:
        return f"{price_usd:.2f}", "USD"

def generate_whatsapp_link(seller_phone, product_title, price_usd):
    normalized = normalize_phone_for_whatsapp(seller_phone)
    if not normalized:
        return None
    message = f"I'm interested in your 'Lokal' listing: {product_title} for  USD"
    encoded_msg = quote(message)
    return f"https://wa.me/{normalized.lstrip('+')}?text={encoded_msg}"

def generate_ecocash_link(merchant_phone, amount_usd, product_title):
    """
    Generate an Ecocash merchant payment request link.
    In production, replace with actual API integration.
    """
    # Ecocash merchant USSD code: *151*2*1*merchant_code*amount#
    # For simplicity, we provide a clickable USSD link that opens dialer
    # Format: tel:*151*2*1*MERCHANTCODE*AMOUNT%23
    merchant_code = "12345"  # Replace with actual merchant code from Ecocash
    amount_zig = amount_usd * get_exchange_rate()
    ussd_link = f"tel:*151*2*1*{merchant_code}*{amount_zig:.0f}%23"
    return ussd_link