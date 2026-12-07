import os

NEW_NAME = "Gaming With Pranto"
NEW_NAME_UPPER = "GAMING WITH PRANTO"
NEW_BOT_PREFIX = "Pranto"
NEW_LOGO = "/assets/logo.png"
NEW_TG_URL = "https://t.me/Gaming_With_Pranto"
NEW_TG_USER = "@Gaming_With_Pranto"

FILES = [
    "templates/login.html",
    "templates/dashboard.html",
    "templates/index.html",
    "templates/admin.html",
    "app.py",
    "br_engine.py",
    "guest_generator.py",
]

HTML_REPLACEMENTS = [
    ("https://i.postimg.cc/KzJq5JMr/channels4-profile.jpg", NEW_LOGO),
    ("https://ibb.co.com/pvM1tKGV", NEW_LOGO),
    ("https://t.me/rexofficial_owner", NEW_TG_URL),
    ("@rexofficial_owner", NEW_TG_USER),
    ("https://t.me/rexshadmanapi", NEW_TG_URL),
    ("REX-SHADMAN-Squad-", "Gaming-With-Pranto-Squad-"),
    ("REX SHADMAN • ADMINISTRATION", f"{NEW_NAME_UPPER} • ADMINISTRATION"),
    ("REX SHADMAN ADMIN", f"{NEW_NAME} Admin"),
    ("REX ADMIN", f"{NEW_NAME} Admin"),
    ("REX SHADMAN", NEW_NAME),
    ("REX CLAN", NEW_NAME),
    ("REX ROYAL SQUAD", f"{NEW_NAME} Squad"),
    ('alt="REX"', f'alt="{NEW_NAME}"'),
    ("REX12FREE", "PRANTO12FREE"),
    ("GWP12FREE", "PRANTO12FREE"),
    ("REX-XXXXXXXX", "PRANTO-XXXXXXXX"),
    ("GWP-XXXXXXXX", "PRANTO-XXXXXXXX"),
]

PY_REPLACEMENTS = [
    (
        'return "REX" + str(uid_str)[-7:].translate(sup)',
        f'return "{NEW_BOT_PREFIX}" + str(uid_str)[-6:].translate(sup)',
    ),
    (
        'return "GW_PRANTO" + str(uid_str)[-3:].translate(sup)',
        f'return "{NEW_BOT_PREFIX}" + str(uid_str)[-6:].translate(sup)',
    ),
    (
        'def generate_random_name(prefix: str = "REX") -> str:\n'
        '    clean_pfx = (prefix or "REX").strip().rstrip("_")\n'
        '    sup = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")\n'
        '    suffix = "".join([str(__import__("random").randint(0,9)) for _ in range(7)]).translate(sup)\n'
        '    return f"{clean_pfx}{suffix}"',
        f'def generate_random_name(prefix: str = "{NEW_BOT_PREFIX}") -> str:\n'
        f'    clean_pfx = (prefix or "{NEW_BOT_PREFIX}").strip().rstrip("_")\n'
        '    sup = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")\n'
        '    sfx_len = max(2, min(7, 12 - len(clean_pfx)))\n'
        '    suffix = "".join([str(__import__("random").randint(0,9)) for _ in range(sfx_len)]).translate(sup)\n'
        '    return f"{clean_pfx}{suffix}"',
    ),
    (
        '    sfx = \'\'.join(random.choices(string.ascii_lowercase + string.digits, k=4))\n'
        '    tag = GEN_NAME_PREFIX.strip().rstrip("_")   # "REX"\n'
        '    candidates = [\n'
        '        f"{tag}_{sfx}",      # REX1e47   direct ye (server accept karta hai)\n'
        '        f"{tag}{sfx}",       # REX1e47   (fallback)\n'
        '        f"{tag}_{sfx}",        # fallback (proven)\n'
        '    ]',
        '    tag = GEN_NAME_PREFIX.strip().rstrip("_")\n'
        '    sfx_len = max(2, min(4, 12 - len(tag)))\n'
        '    sfx = \'\'.join(random.choices(string.ascii_lowercase + string.digits, k=sfx_len))\n'
        '    candidates = [\n'
        '        f"{tag}_{sfx[:max(1, 11 - len(tag))]}",\n'
        '        f"{tag}{sfx}",\n'
        '    ]',
    ),
    ('PASSWORD_PREFIX = "REX"', f'PASSWORD_PREFIX = "{NEW_BOT_PREFIX}"'),
    ('PASSWORD_PREFIX = "GW_PRANTO"', f'PASSWORD_PREFIX = "{NEW_BOT_PREFIX}"'),
    ('NICK_PREFIX = "REX"', f'NICK_PREFIX = "{NEW_BOT_PREFIX}"'),
    ('NICK_PREFIX = "GW_PRANTO"', f'NICK_PREFIX = "{NEW_BOT_PREFIX}"'),
    ('GEN_NAME_PREFIX = "REX"', f'GEN_NAME_PREFIX = "{NEW_BOT_PREFIX}"'),
    ('GEN_NAME_PREFIX = "GW_PRANTO"', f'GEN_NAME_PREFIX = "{NEW_BOT_PREFIX}"'),
    ('prefix: str = "REX"', f'prefix: str = "{NEW_BOT_PREFIX}"'),
    ('prefix: str = "GW_PRANTO"', f'prefix: str = "{NEW_BOT_PREFIX}"'),
    ('prefix="REX"', f'prefix="{NEW_BOT_PREFIX}"'),
    ('prefix="GW_PRANTO"', f'prefix="{NEW_BOT_PREFIX}"'),
    ('(prefix or "REX")', f'(prefix or "{NEW_BOT_PREFIX}")'),
    ('(prefix or "GW_PRANTO")', f'(prefix or "{NEW_BOT_PREFIX}")'),
    ('password_prefix: str = "REX"', f'password_prefix: str = "{NEW_BOT_PREFIX}"'),
    ('password_prefix: str = "GW_PRANTO"', f'password_prefix: str = "{NEW_BOT_PREFIX}"'),
    ('create_four_accounts(region, clan_id, count, "REX")', f'create_four_accounts(region, clan_id, count, "{NEW_BOT_PREFIX}")'),
    ('create_four_accounts(region, clan_id, count, "GW_PRANTO")', f'create_four_accounts(region, clan_id, count, "{NEW_BOT_PREFIX}")'),
    ('create_four_accounts(region, guild_id, count, "REX"', f'create_four_accounts(region, guild_id, count, "{NEW_BOT_PREFIX}"'),
    ('create_four_accounts(region, guild_id, count, "GW_PRANTO"', f'create_four_accounts(region, guild_id, count, "{NEW_BOT_PREFIX}"'),
    ('"app": "REX GLORY PRO"', f'"app": "{NEW_NAME}"'),
    ("REX GLORY PRO", NEW_NAME),
    ("REX BR RANK GLORY", f"{NEW_NAME} BR RANK GLORY"),
]

base_dir = os.path.dirname(os.path.abspath(__file__))

for rel_path in FILES:
    full_path = os.path.join(base_dir, rel_path)
    if not os.path.exists(full_path):
        print(f"[SKIP] Not found: {rel_path}")
        continue
    with open(full_path, "r", encoding="utf-8") as f:
        content = f.read()
    rules = HTML_REPLACEMENTS if rel_path.endswith(".html") else PY_REPLACEMENTS
    updated = content
    for old, new in rules:
        updated = updated.replace(old, new)
    if updated != content:
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(updated)
        print(f"[OK] Updated: {rel_path}")
    else:
        print(f"[NO CHANGE] {rel_path}")
