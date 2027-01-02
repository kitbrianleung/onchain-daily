"""Deprecated (2 Jan 2027).

This module belonged to the OpenRouter/GitHub-Actions pipeline that posted
dense static tables several times a day. @onchain_daily_wrap is now run by
Muse on a daily schedule: Muse researches, writes a brief JSON, renders it
with render.py and publishes via the Instagram connector. See README.md
and PLAYBOOK.md. No model API key is used anywhere in this repo.
"""

if __name__ == "__main__":
    raise SystemExit(
        "Deprecated: Muse runs this account now. See README.md / PLAYBOOK.md."
    )
