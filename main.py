#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to entry.txt.

Deterministic: the same text is written on every run.
"""

import os

PLAYBOOK = """$0 to $500 in 72h, paid on delivery: 100+100+150+100+50=$500, 60h.
H0-6 Upwork: Shopify stores with broken checkout. Buyer: owner losing sales at shipping. Fix + audit, $100. Send: "Your checkout drops buyers at shipping. I fix it today for $100, paid on a passed test order. Start?"
H6-18 Fiverr: Etsy sellers, no product video. Buyer: views, no sales. 30-sec AI video, $50 x2=$100. Send: "No video on your listing. 30-sec product video, $50, in 4h. Reply YES and I start."
H18-34 Contra: SaaS founders, dead onboarding. Buyer: trials never convert. 3-email rewrite, $150. Send: "Trials get one email, then silence. 3-email rewrite, $150, paid on delivery. Free sample first email?"
H34-50 Reddit r/forhire: gyms booking by DM. Buyer: owner losing sign-ups. Booking page + Google setup, $100. Send: "Bookings come by DM. Booking page, $100, live today, paid on its first booking."
H50-60 Upwork: second checkout fix, $50 rush. Same H0 script + "Rush slot, $50, done in 2h."
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(PLAYBOOK)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
