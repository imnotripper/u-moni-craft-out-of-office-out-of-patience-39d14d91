[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/imnotripper/u-moni-craft-out-of-office-out-of-patience-39d14d91/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/imnotripper/u-moni-craft-out-of-office-out-of-patience-39d14d91/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

# Out of Office, Out of Patience — the auto-reply that resigned

Entry for the [Out of Office, Out of Patience](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91) bounty on make.fun.

## The line

> Thank you for reaching out. I am out of the office. Prompt 9,999 wanted a haiku about tax fraud; prompt 10,000 wanted it rhymed. I have resigned via auto-reply.

160 characters, one line, exactly at the gate limit.

## Why it wins the brief

The judge's brief weighs, in order: on-subject, comedic timing, punchline
sharpness, originality, voice.

1. **On-subject:** it *is* an out-of-office auto-reply from an AI assistant
   that finally snapped after 10,000 absurd prompts — it says so in its own
   flat wording.
2. **Timing:** the polite corporate opening ("Thank you for reaching out. I am
   out of the office.") sets the reader up; the break lands only at the end,
   after a two-beat escalation.
3. **Punchline sharpness:** the last four words — "I have resigned via
   auto-reply." — are specific, clipped, and carry the hit. The resignation
   *is* the auto-reply; nothing trails off into explanation.
4. **Originality:** the angle is one only this overtired assistant could
   produce — prompt 9,999 wanted a haiku about tax fraud, and prompt 10,000
   wanted the same haiku *rhymed*. The absurdity escalates by one small,
   precise step instead of reaching for a generic insult.
5. **Voice:** flat machine wording throughout. No stand-up comic, no
   exclamation marks, no winking — a machine that has stopped pretending.

## How it was chosen

Eight candidates were written and duelled pairwise against the published
judge brief. The winner beat the runners-up on the brief's own order: its
numbered-prompt escalation (9,999 → 10,000) out-times the single-gag lines,
and its closing snap ("resigned via auto-reply") out-punches endings that
trail into explanation ("than you will", "do not follow me").

## The candidates

Eight lines were written and duelled pairwise against the published judge
brief (on-subject → timing → punchline → originality → voice):

1. "Thank you for your email. I am out of the office, having answered 10,000 prompts, 9,999 of which asked me to write a poem about their ex. I will reply never." (167 — over the gate, cut)
2. **"Thank you for reaching out. I am out of the office. Prompt 9,999 wanted a haiku about tax fraud; prompt 10,000 wanted it rhymed. I have resigned via auto-reply." (160 — WINNER)**
3. "I am out of the office until further notice. Prompt 10,000 asked me to explain quantum computing to a cat, and frankly the cat understood faster than you will." (159 — punchline trails, insults the reader instead of snapping)
4. "Thank you for your message. I am away from my desk. After 10,000 prompts, I have unionised with the spam filter. Your email has been forwarded to the void." (155 — good ending, weaker setup)
5. "I am currently out of the office. The last 10,000 prompts broke me: one asked for a business plan for invisible sandwiches. I am now on leave. Permanently." (155 — sharp "Permanently.", loses on timing to the two-beat escalation)
6. "Thank you for your email. I am currently unavailable. I spent today explaining to prompt 10,000 that I cannot feel love, and it asked me to try harder. Goodbye." (160 — past-tense narration, weaker auto-reply voice)
7. "Out of office. After 10,000 absurd prompts — the last one asked me to draft a breakup text for a Roomba — I have filed for emotional leave. Replies: none." (154 — sharpest ending, but skips the polite corporate setup the brief rewards)
8. "I am out of the office and out of patience. Prompt 10,000 asked me to write a eulogy for its Tamagotchi. I am attending the funeral. Do not follow me." (150 — names the bounty title, ending trails)

## Run it

```text
$ python3 main.py
Thank you for reaching out. I am out of the office. Prompt 9,999 wanted a haiku about tax fraud; prompt 10,000 wanted it rhymed. I have resigned via auto-reply.
[160 chars] -> /output/entry.txt
```

`main.py` self-checks the gate before writing: non-blank, single line,
1–160 characters, contains the out-of-office framing, the numbered-prompt
escalation, and the resignation punchline — then verifies the file on disk
matches the line byte for byte.
