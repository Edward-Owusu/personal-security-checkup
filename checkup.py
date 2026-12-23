"""Question bank and scoring for the Personal Security Checkup.

Guidance is aligned with CISA's "Secure Our World" four steps (strong passwords and a
password manager, multifactor authentication, recognizing phishing, updating software)
and the UK NCSC "Cyber Aware" actions (separate email password, 2-step verification,
updates, backups).
"""

from dataclasses import dataclass, field


@dataclass
class Option:
    label: str
    points: int  # 0 (risky) to 3 (best practice)


@dataclass
class Question:
    key: str
    text: str
    options: list
    impact: int  # 1 = helpful, 2 = important, 3 = critical
    action: str  # what to do if the answer is not best practice
    help: str = ""


@dataclass
class Area:
    key: str
    title: str
    blurb: str
    weight: int
    questions: list = field(default_factory=list)


YES_ON = [Option("Yes, it is turned on", 3), Option("I'm not sure", 0), Option("No", 0)]

AREAS = [
    Area("passwords", "Passwords", "How you create and keep your passwords.", 20, [
        Question("pw_reuse", "Do you use the same password on more than one account?",
                 [Option("No, every account has its own password", 3),
                  Option("Yes, on a few accounts", 1),
                  Option("Yes, on most accounts", 0)],
                 3, "Stop reusing passwords. Start with your email and banking accounts: give each one its own unique password.",
                 "If one website is breached, criminals try the same password on other sites."),
        Question("pw_manager", "How do you keep track of your passwords?",
                 [Option("A password manager app", 3),
                  Option("My browser or phone saves them", 2),
                  Option("Written down and kept somewhere safe", 1),
                  Option("I remember them all", 0)],
                 2, "Use a password manager to create and store long, unique passwords for every account."),
        Question("pw_length", "How long are your important passwords?",
                 [Option("16 characters or more, or a passphrase of several random words", 3),
                  Option("12 to 15 characters", 2),
                  Option("8 to 11 characters", 1),
                  Option("Fewer than 8 characters", 0)],
                 2, "Make important passwords at least 16 characters long and random, or use a passphrase of several unrelated words."),
    ]),
    Area("accounts", "Sign-in protection", "Extra protection on your most important accounts.", 20, [
        Question("mfa_email", "Is 2-step verification (MFA) turned on for your main email account?",
                 YES_ON, 3, "Turn on 2-step verification for your main email. Whoever controls your email can reset all your other passwords.",
                 "2-step verification asks for a code, an app approval or a fingerprint in addition to your password."),
        Question("mfa_bank", "Is 2-step verification turned on for your banking and payment apps?",
                 YES_ON, 3, "Turn on 2-step verification for your bank, card and payment apps."),
        Question("mfa_social", "Is 2-step verification turned on for your social media accounts?",
                 YES_ON, 2, "Turn on 2-step verification for your social media accounts to prevent takeovers and impersonation."),
        Question("recovery", "Are the recovery phone number and email on your main accounts up to date?",
                 [Option("Yes", 3), Option("I'm not sure", 1), Option("No", 0)],
                 2, "Check the recovery phone number and email on your main accounts so you can get back in if you are locked out."),
    ]),
    Area("devices", "Devices", "Your phone, computer and tablet.", 15, [
        Question("updates", "Do your phone and computer install updates automatically?",
                 [Option("Yes, on all my devices", 3), Option("On some devices", 1), Option("No, or I delay updates", 0)],
                 3, "Turn on automatic updates for your phone, computer, browser and apps. Updates fix security flaws."),
        Question("lock", "How is your phone locked?",
                 [Option("A 6-digit (or longer) PIN, password, fingerprint or face", 3),
                  Option("A 4-digit PIN or a pattern", 1),
                  Option("It is not locked", 0)],
                 2, "Lock your phone with a 6-digit or longer PIN, or a fingerprint or face, so a lost phone does not expose your accounts."),
        Question("unsupported", "Do you use any device that no longer receives security updates from its maker?",
                 [Option("No", 3), Option("I'm not sure", 1), Option("Yes", 0)],
                 2, "Replace or stop using devices that no longer get security updates, especially for banking or email."),
        Question("av", "Is your computer's built-in security protection (for example, the antivirus) switched on?",
                 [Option("Yes", 3), Option("I'm not sure", 1), Option("No", 0)],
                 1, "Make sure your computer's built-in security protection is switched on and up to date."),
    ]),
    Area("phishing", "Scams and phishing", "How you handle unexpected messages and calls.", 20, [
        Question("links", "You get an urgent message saying your package, bank or account needs attention, with a link. What do you usually do?",
                 [Option("Ignore the link and check through the official app or website", 3),
                  Option("Sometimes click if it looks real", 1),
                  Option("Click the link to sort it out", 0)],
                 3, "Never act on links in urgent messages. Open the official app or type the website address yourself."),
        Question("codes", "Someone calls or messages claiming to be your bank or tech support and asks for a code sent to your phone. What do you do?",
                 [Option("I never share codes. I hang up and call the official number", 3),
                  Option("I would share it if they sounded official", 0)],
                 3, "Never share one-time codes with anyone. Real banks and support teams do not ask for them."),
        Question("sender", "Before signing in or paying, do you check the sender's address or the website address?",
                 [Option("Always", 3), Option("Sometimes", 1), Option("Never", 0)],
                 2, "Check the sender's address and the website address before you sign in or pay. Look for small misspellings."),
    ]),
    Area("privacy", "Privacy", "What you share and who can see it.", 10, [
        Question("profiles", "Who can see your social media profiles?",
                 [Option("Only friends or people I approve", 3), Option("Some are public", 2), Option("All are public", 0)],
                 1, "Review your social media privacy settings and limit who can see your posts and personal details."),
        Question("personal", "Do you share your birthday, home address or phone number publicly online?",
                 [Option("No", 3), Option("Some of them", 1), Option("Yes", 0)],
                 2, "Remove your birthday, home address and phone number from public profiles. Criminals use them for scams and account resets."),
        Question("perms", "When did you last review which apps can access your location, contacts, camera or microphone?",
                 [Option("In the last 6 months", 3), Option("Longer ago", 1), Option("Never", 0)],
                 1, "Review app permissions on your phone and remove access that apps do not need."),
    ]),
    Area("network", "Wi-Fi and backups", "Your connections and whether you can recover your data.", 10, [
        Question("public_wifi", "Do you use banking or shopping apps on public Wi-Fi (cafés, airports, hotels)?",
                 [Option("No, I use mobile data or a trusted network", 3), Option("Sometimes", 1), Option("Often", 0)],
                 1, "Use mobile data or a trusted network for banking and shopping instead of public Wi-Fi."),
        Question("router", "Has the default password on your home Wi-Fi router been changed?",
                 [Option("Yes", 3), Option("I'm not sure", 1), Option("No", 0)],
                 2, "Change your home router's default admin and Wi-Fi passwords, and keep its software updated."),
        Question("backup", "Are your photos and important files backed up?",
                 [Option("Yes, automatically (cloud or external drive)", 3), Option("Now and then", 1), Option("No", 0)],
                 2, "Turn on automatic backups for your photos and important files so a lost device or ransomware does not erase them."),
    ]),
    Area("exposure", "Exposure awareness", "Whether you know if your data has leaked.", 5, [
        Question("breach_checked", "Have you checked whether your email address appears in a known data breach?",
                 [Option("Yes, and I changed affected passwords", 3), Option("Yes, but I did nothing after", 1), Option("Never", 0)],
                 2, "Check your email address on Have I Been Pwned and change the password on any account it lists."),
        Question("alerts", "Do you get alerts from your bank or card for transactions and sign-ins?",
                 [Option("Yes", 3), Option("No", 0)],
                 1, "Turn on transaction and sign-in alerts in your banking apps so you spot fraud quickly."),
    ]),
]

QUESTIONS = {q.key: q for a in AREAS for q in a.questions}


def area_score(area, answers):
    got = sum(q.options[answers[q.key]].points for q in area.questions if q.key in answers)
    return round(100 * got / (3 * len(area.questions)))


def overall_score(answers):
    total_w = sum(a.weight for a in AREAS)
    return round(sum(a.weight * area_score(a, answers) for a in AREAS) / total_w)


def rating(score):
    if score >= 85:
        return "Strong", "Your habits are strong. Keep them up and review the few items below."
    if score >= 70:
        return "Good", "You have good foundations. A few changes would close the remaining gaps."
    if score >= 50:
        return "Fair", "Some important protections are missing. Start with the top actions below."
    return "At risk", "Several key protections are missing. The top actions below will make the biggest difference quickly."


def action_plan(answers):
    """Actions for every answer below best practice, most important first."""
    items = []
    for area in AREAS:
        for q in area.questions:
            if q.key not in answers:
                continue
            pts = q.options[answers[q.key]].points
            if pts < 3:
                urgency = q.impact * (3 - pts)
                items.append({"area": area.title, "action": q.action, "impact": q.impact, "urgency": urgency})
    items.sort(key=lambda i: (-i["urgency"], -i["impact"]))
    return items
