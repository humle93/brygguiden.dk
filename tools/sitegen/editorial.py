"""Stop internal guides and likely transcripts before importing public copy."""
import html
import re
import unicodedata
from urllib.parse import unquote

INTERNAL = frozenset("""wordpress-app-kode
soegeord-i-command-center
indholdsmaskinen
site-kit-og-search-console
adsense-forbindelse
partner-ads-og-affiliate
affiliate-netvaerk
billedguide-ai
dag-90-beslutning""".split())

CHAT = re.compile(
    r"(?im)^\s*(?:[-#>* ]*)?(?:du sagde|chatgpt(?: sagde| said)?|you said|"
    r"bruger|user|assistant|gemini(?: said| sagde)?|claude|assistent)\s*[:：]"
    r"|(?:skal jeg også|vil du have,? at jeg) (?:(?:skrive|lave|udarbejde|oprette|generere)r?)\b"
    r"|data-message-author-role\s*="
)


def reason(slug, *fields):
    key = unquote(str(slug)).lower().strip().strip("/").split("/")[-1]
    if re.sub(r"-[0-9]+$", "", key) in INTERNAL:
        return "intern driftsguide"
    for field in fields:
        raw = unicodedata.normalize("NFKC", html.unescape(str(field)))
        text = re.sub(r"</?(?:p|div|br|h[1-6]|li)\b[^>]*>", "\n", raw, flags=re.I)
        text = re.sub(r"<[^>]*>|[\u200b-\u200d\ufeff]", "", text)
        if CHAT.search(text) or "data-message-author-role=" in raw.lower():
            return "mulig chatdialog"
    return None
