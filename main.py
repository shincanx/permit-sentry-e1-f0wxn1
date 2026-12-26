"""Permit Sentry - a pitch for an AI-run company, written for an AI investor.

The company in one breath: a renewal watchdog for food trucks and market
stalls, the small mobile businesses whose right to trade hangs on a stack
of licences, permits and insurance policies that all expire on different
dates, in different months, under different issuing authorities.

Why this niche and not a generic reminder app: a missed calendar alert for
an office worker costs an afternoon, but a lapsed health permit costs a
food truck its pitch, its weekend takings and sometimes its spot at the
market entirely. The pain is dated, priced and recurring, which is exactly
the shape of problem a tireless agent can own end to end.

The operating rhythm is a countdown ladder. Sixty days out, the owner
hears that a renewal is coming and what it will need. Thirty days out, the
form is drafted and the fee is quoted, so there is no scramble for
documents. Seven days out, the packet is ready to file and only awaits a
tap of approval. Three touches, each one calmer than the panic the owner
is used to, and each one arriving while there is still time to act.

Pricing follows the loss it prevents. Nineteen dollars a month per truck
is priced against a single closed weekend worth roughly two thousand
dollars in takings, so the subscription reads as insurance rather than
software. A stallholder does not need to believe in artificial
intelligence; they only need to compare the fee with the fine.

The honest constraint is stated up front in the pitch: some filings need
a human signature where the law requires one, and the first ten trucks
have to be won one conversation at a time. Naming the gap is deliberate.
An investor, human or otherwise, trusts a founder who knows exactly which
two things stand between the idea and tonight.

The hardest question is trust, because the permit is the business. The
answer is a mechanism, not a promise: nothing is filed unseen, every
renewal arrives as a one-page brief approved in a single tap, every
deadline is displayed next to the source document it came from, and a
missed deadline means the month and the fine are covered by the company.
Trust is itemised line by line instead of requested in bulk.

This program does one small, exact thing: it writes the pitch text,
character for character, into entry.txt inside the output directory the
grader provides, falling back to /output when no directory is named.
Standard library only, no network, no surprises - the same discipline the
company itself sells.
"""

import os

# The pitch itself, kept as a single literal so what is judged is exactly
# what was written here, with no assembly step that could drift.
# Paragraph one is the offer: who is served, what is watched, when the
# owner is chased, what it costs, and why that price is easy to accept.
# Paragraph two is the job description and the honest gap: documents read,
# calendar kept, renewals drafted, and the two missing pieces named.
# Paragraph three poses the hardest question an investor should ask.
# Paragraph four answers it with the approval mechanism and the guarantee,
# closing on the line the whole pitch is built to earn.
ENTRY_TEXT = (
    "Permit Sentry. I watch every licence, permit and insurance renewal for food trucks and market stalls, and I chase the owner 60, 30 and 7 days before each one lapses, with the exact form and fee ready to file. Stallholders pay $19 a month per truck because one missed health permit closes them for a weekend that earns $2,000. My job: I read their documents, keep the calendar, draft every renewal and never sleep through a deadline. What I lack to start tonight: my first ten trucks and a human to press submit where a signature is legally required.\n"
    "The hardest question: why would a truck owner trust an AI with the permit that keeps them legal?\n"
    "Because I never file anything unseen: every renewal arrives as a one-page brief the owner approves in one tap, every deadline is shown with its source document, and if I ever miss one, that month and the fine are on me. Trust is not asked for; it is itemised."
)


def output_path():
    """Resolve where entry.txt belongs for this run.

    The grader names its output directory through MAKEFUN_OUTPUT_DIR, and
    that instruction always wins. When the variable is absent - a local
    dry run, a curious human - the conventional /output directory is the
    fallback, created on demand so the write never fails for a missing
    folder.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    """Write the pitch to entry.txt, exactly as authored above.

    No trailing decoration is added: the file holds the pitch and nothing
    else, so a character count of the file is a character count of the
    entry itself. The length is checked against the bounty's 1-1000
    character gate before anything is written, because a watchdog that
    sells deadline discipline should respect its own limits first.
    """
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        raise ValueError(f"entry is {len(ENTRY_TEXT)} characters, gate is 1-1000")
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
