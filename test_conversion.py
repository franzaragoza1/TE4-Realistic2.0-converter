import configparser

SKILL_WHITELIST = {
    "backhand_consistency", "backhand_power", "backhand_precision",
    "forehand_consistency", "forehand_power", "forehand_precision",
    "backhandvolley", "forehandvolley", "smash", "netpresence",
    "service_consistency", "service_kick", "service_power",
    "service_precision", "service_slice",
    "focus", "counter", "lob", "dropshot",
    # TopSpin -> excluded
    "speed", "stamina", "tonicity",
    "ballfeeling", "coldblood", "concentration", "constancy",
    "doublespirit", "energymax", "experience", "injuryresistance",
    "longtermform", "motivation", "passing", "positioning",
    "reflexes", "return", "selfesteem", "slider", "strength", "tactic",
    # ShortTermForm -> excluded
    "surface_fast", "surface_midfast", "surface_midslow",
    "surface_normal", "surface_slow",
}
EXCLUDED_PREFIXES = ("anim", "st_", "force", "headscale")

def is_skill_key(key, value):
    key_lower = key.lower()
    for prefix in EXCLUDED_PREFIXES:
        if key_lower.startswith(prefix):
            return False
    if key_lower not in SKILL_WHITELIST:
        return False
    try:
        int_val = int(value.strip())
        return 0 <= int_val <= 100
    except ValueError:
        return False

def realista_formula(x):
    return 30 + (60 * x) // 100

with open("BUILD-EXAMPLE.ini", encoding="utf-8-sig") as f:
    text = f.read()

# Strip BOM just in case
text = text.lstrip("\ufeff")

parser = configparser.RawConfigParser()
parser.optionxform = str
parser.read_string(text)

lines = []
lines.append("Sections found: " + str(parser.sections()))
lines.append("")
lines.append("─── [Section] skills converted ─────────────────────────")
changes = {}
for key, val in parser["Section"].items():
    if is_skill_key(key, val):
        orig = int(val.strip())
        new  = realista_formula(orig)
        changes[key] = (orig, new)
        sign = "+" if new - orig >= 0 else ""
        lines.append(f"  {key:<30s}: {orig:3d}  ->  {new:3d}   (delta: {sign}{new-orig})")

lines.append("")
lines.append(f"Total skill stats converted: {len(changes)}")
lines.append("")
lines.append("─── Keys skipped (excluded filters) ────────────────────")
for key, val in parser["Section"].items():
    try:
        iv = int(val.strip())
        if 0 <= iv <= 100 and not is_skill_key(key, val):
            lines.append(f"  SKIPPED  {key:<30s} = {val.strip()}")
    except ValueError:
        pass

lines.append("")
lines.append("─── Sections preserved (untouched) ─────────────────────")
for s in parser.sections():
    if s != "Section":
        lines.append(f"  [{s}]")

with open("result.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Done! See result.txt")
