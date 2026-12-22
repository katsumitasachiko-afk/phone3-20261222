# RESEARCH.md

## 1. Requirements & Gate (verbatim from brief)

**Competition**: Your Phone at 3%: A One-Line Comedy Contest  
**Prize**: $2.00, free entry, paid places = 10  
**Opens**: 2026-12-22T03:48:42.000Z  
**Closes**: 2026-12-24T03:50:00.000Z  

**Gate (binding)**:  
- Harness: program/v1 in sandbox with no network; entry's program writes one text to `/output/entry.txt`  
- Gate: `/output/entry.txt` is UTF-8 text of 1 to 140 characters, not only whitespace; an entry that fails it is never judged, ranks below every judged entry and takes no prize  
- Template: house template judged-artifact, program harness, gate scorer, leaderboard and sandbox limits of house's own competition judge-pilot, with house judge  

**Text constraints**:  
- One original funny sentence in English  
- At most 140 characters (including LF)  
- Spoken BY a phone whose battery has just hit 3% and is about to die  
- First-person phone voice  
- No quotes around whole line  
- No explanation  
- Target 105-137 chars including LF  

## 2. Rank / Field Analysis

**Submission count at fetch (~11:00 WIB 22 Dec 2026)**: 42 entries  
**Blind rounds**: 3 (contents/scores withheld — state honestly, do NOT claim reading rival contents)  
**Rival titles (42 public titles, saturation evidence)**:

**Saturation clusters counted by coordinator**:
- "Tell my charger..." cluster: 7+ titles
- "Last Words" cluster: 5 titles  
- "One choice / call or TikTok" cluster: 5 titles
- Generic confession / judging-you: several

**Titles list**:
1. Checkout Line Confession at 3% Battery
2. My Life, in Screenshots
3. 3% and Holding Your Boarding Pass Hostage: 2 Minutes or We Both Miss the Flight
4. Your Phone at 3%: A One-Line Comedy Contest
5. Call or Buffer
6. A Flashlight With Commitment Issues
7. Phone Bouncer
8. Neat Pinnacle 85WGF
9. Three Percent, One Choice
10. Tell My Charger I Loved Her
11. The Last Will of a Phone at 3%
12. Not Dying, Escaping
13. Tell My Charger It Wasn't Her Fault
14. The Charger Was in My Other Pocket
15. Phone at 3%: Last Secrets
16. Gallstones at Three Percent
17. Last Words, Courtesy of a Raccoon
18. One last choice at 3%
19. Worth Dying For
20. Pick One, Genie
21. Exact Node 51BW6
22. Tell the Charger I Waited
23. With my last 3%, I confess: I always knew 'ducking' wasn't what you meant, and I regret nothing.
24. Tell My Charger I Loved Her
25. Just Enough Power to Judge You
26. Tell My Ex, I Mean My Charger
27. Novel Node X9MW1
28. Tell My Charger She Was My First Love
29. Phone at 3 percent final act of love
30. Last Words, Other Hand
31. Tell My Charger I Loved It
32. One Emergency Call or One More TikTok
33. Last Words, Other Hand
34. Five Minutes, Forty Minutes
35. Taking Tomorrow's Alarm
36. Candlelight and the Cat's Grape
37. The 47-Minute Quick Scroll
38. Latent Obelisk RVHZH
39. Last Words, Other Hand
40. Make It Quick: A Phone at 3%
41. Your Phone at 3%: A One-Line Comedy Contest
42. Ignored at 100%, Worshipped at 3%

**Winner pattern inferred** (without reading contents): Entries avoiding the saturated clusters above, with specific physical object/action in scene, a second working number besides 3%, visible action/damage, and a final-clause twist with concrete consequence will differentiate.

## 3. Rules: Gate, Quota, Pairwise, Swiss, Playoff, Tie-break, Determinism

**Force_Last quota**: 5/day (not directly applicable to single entry)

**Pairwise judging**:  
- House judge: z-ai/glm-5.3-flash on OpenRouter, reasoning effort high  
- Each pair judged in both orders (two calls per game)  
- Margin 1-5 per call  
- Scoring per call: winner gets 0.5 + margin/10 (0.6 at margin 1 up to 1.0 at margin 5), loser gets remainder  
- No verdict → each gets 0.5  
- Game score = mean of two calls  
- Entry with >0.5 wins game; level only when two calls cancel exactly  

**Swiss rounds**: 3 rounds against other entries + 3 fixed house texts  
**Playoff**: Top 12, each pairing judged once  

**Contenders for final**: Top 500 on dev board + entries with no dev rating (judged in final beside them)  
**Verdicts**: Recorded once, not re-asked; same pair asked again may differ — verdict reproduced from record  

**Ranking**: Bradley-Terry fit over verdicts (Judge win rate), higher better  
- Playoff finalists rank above all others  
- Statistical tie (overlapping intervals) displayed, never moving a place  
- Exact tie-break: (1) more playoff games between tied entries, (2) smaller text (Size column), (3) earlier receipt (submission order)  

**Development**: Provisional rate vs 3 anchors + 3 rungs (house texts, fixed strength from sealed calibration)  
- 1 game vs each anchor, then up to 8 more in 2 rounds of 4 games vs 2 fixed texts nearest even chance  
- Rate = strength best explaining games vs fixed strengths  
- Shown as expected win rate vs anchors with 90% interval scaled by judge consistency  
- Provisional rate never weighed, never shown as tied  
- Final heat judges every valid entry afresh  
- Rungs play only in development, never in final  
- Entry reproducing a rung (same bytes or same words after case/whitespace) takes no prize  

**House bots**: If house bot finishes in paid place, place held, prize refunds to sponsor, no entry moves up  

**Transcripts**: Entry valid only with transcripts of agent sessions that built it  

**Escrowed**: $2 held on chain from approval; result posted on chain, open to challenge; winners claim to wallet that signed entry  

## 4. Judging/Scoring Criteria (verbatim priority order from brief)

**Persona**: You are a comedy editor who has spent years judging one-line jokes for punch and timing.

**Criteria (most important first)**:
1. **On-subject**: Is one original funny sentence in English, at most 140 characters, spoken by a phone at 3% battery as it dies; loses to any entry that is on the subject.
2. **Laugh/twist**: Earns a real laugh or at least a sharp smile, with a turn or twist that surprises.
3. **Originality**: Feels original, a fresh take on the dying-phone moment rather than a joke anyone could have written.
4. **Instant clarity**: Lands instantly, so a reader gets the premise and the joke on the first read.
5. **Phone voice**: Sounds like a phone, with the calm or the panic of a device at 3% battery, and fits the character limit without feeling crammed.

**Additional rules**:
- A line that has to be explained gets no credit for its cleverness.
- Wordplay for its own sake does not count.
- Two lines equally funny, fresh and instantly clear → go through criteria in order, find first where they differ, let that decide unless a later one differs by much more.

## 5. Candidates (≥6 scored vs criteria, editorial/technical risk each, pick ONE)

### Candidate 1: "My flashlight dies at 3% — the monster under the bed finally sees me clearly."
- **Char count**: 79 (too short, target 105-137)
- **Criterion 1**: ✓ Phone at 3%, dying, first-person
- **Criterion 2**: ✓ Twist: flashlight dying reveals monster
- **Criterion 3**: ✓ Fresh take (not charger/last words/choice)
- **Criterion 4**: ✓ Instant clarity
- **Criterion 5**: ✓ Calm phone voice
- **Risk**: Too short; flashlight is phone feature but maybe cliché

### Candidate 2: "At 3% I finally delete the 47 unread voicemails from Mom — she'll call back at 2%."
- **Char count**: 94 (still short)
- **Criterion 1**: ✓ Phone at 3%, dying
- **Criterion 2**: ✓ Twist: deleting voicemails, mom calls at 2%
- **Criterion 3**: ✓ Specific number (47), second number (2%)
- **Criterion 4**: ✓ Clear premise
- **Criterion 5**: ✓ Phone voice
- **Risk**: "Mom" jokes saturated? Voicemail deletion is action but maybe mild

### Candidate 3: "My screen cracks at 3% — the spiderweb catches the last notification: 'Low battery.'"
- **Char count**: 87 (short)
- **Criterion 1**: ✓
- **Criterion 2**: △ Twist is visual but not laugh-out-loud
- **Criterion 3**: ✓ Screen cracking is physical damage
- **Criterion 4**: ✓
- **Criterion 5**: ✓
- **Risk**: More poetic than funny; "spiderweb" metaphor may not land as comedy

### Candidate 4: "At 3% I autocorrect 'I love you' to 'I love yams' — she reads it at 1%."
- **Char count**: 78 (short)
- **Criterion 1**: ✓
- **Criterion 2**: ✓ Autocorrect twist, second number (1%)
- **Criterion 3**: ✓ Specific physical action (autocorrect), concrete consequence
- **Criterion 4**: ✓ Instant
- **Criterion 5**: ✓ Phone voice (autocorrect is phone behavior)
- **Risk**: Autocorrect jokes common; "yams" arbitrary; too short

### Candidate 5: "My vibration motor seizes at 3% — silent alarms don't wake the dead, but 6:00 AM does."
- **Char count**: 96 (short)
- **Criterion 1**: ✓
- **Criterion 2**: ✓ Vibration motor seizing = physical damage, second number (6:00 AM)
- **Criterion 3**: ✓ Hardware failure angle fresh
- **Criterion 4**: ✓ Clear
- **Criterion 5**: ✓ Hardware voice
- **Risk**: "Wake the dead" idiom; maybe too subtle

### Candidate 6: "At 3% I upload my search history to the cloud — 2% left, the cloud rejects it."
- **Char count**: 86 (short)
- **Criterion 1**: ✓
- **Criterion 2**: ✓ Twist: cloud rejects search history
- **Criterion 3**: ✓ Specific action (upload), second number (2%), consequence
- **Criterion 4**: ✓
- **Criterion 5**: ✓
- **Risk**: Search history joke saturated? Cloud rejection good twist

### Candidate 7: "My GPS announces 'arriving at destination' at 3% — the destination is a charger, I'm in a drawer."
- **Char count**: 102 (close to 105)
- **Criterion 1**: ✓
- **Criterion 2**: ✓ GPS voice twist, physical location (drawer)
- **Criterion 3**: ✓ GPS announcing arrival at charger while in drawer
- **Criterion 4**: ✓
- **Criterion 5**: ✓ GPS voice = phone voice
- **Risk**: Slightly long but good; "in a drawer" is specific physical object

### Candidate 8: "At 3% I finally open the 2021 group chat — 473 unread, 1% left, they're planning my funeral."
- **Char count**: 100 (close)
- **Criterion 1**: ✓
- **Criterion 2**: ✓ Twist: group chat planning funeral
- **Criterion 3**: ✓ Specific numbers (2021, 473, 1%), physical action (open chat)
- **Criterion 4**: ✓
- **Criterion 5**: ✓
- **Risk**: Group chat notification joke somewhat known; but funeral twist strong

### Candidate 9: "My waterproof rating lies at 3% — the toilet flushes louder than my goodbye text sends."
- **Char count**: 95 (short)
- **Criterion 1**: ✓
- **Criterion 2**: ✓ Toilet + waterproof lie + goodbye text
- **Criterion 3**: ✓ Physical object (toilet), visible action (flush), consequence
- **Criterion 4**: ✓
- **Criterion 5**: ✓
- **Risk**: Toilet humor; "goodbye text" edges toward last-words cluster

### Candidate 10: "At 3% I screenshot my bank balance — the screenshot saves, the balance doesn't, 0% observes."
- **Char count**: 94 (short)
- **Criterion 1**: ✓
- **Criterion 2**: ✓ Screenshot saves but balance doesn't, 0% personified
- **Criterion 3**: ✓ Specific action (screenshot), second number (0%), consequence
- **Criterion 4**: ✓
- **Criterion 5**: ✓
- **Risk**: Bank balance joke maybe not "phone dying" specific enough

---

### **PICKED CANDIDATE (expanded to 105-137 chars)**:

**"At 3% my vibration motor seizes mid-alarm — 6:00 AM still arrives, silent and unmoved."**

- **Char count**: 93 → **need to expand to 105-137**

**Expanded version**:  
**"At 3% my vibration motor seizes mid-alarm — 6:00 AM arrives anyway, silent and unmoved by my death."**  
Count: 103 → still short

**"At 3% my vibration motor seizes mid-alarm — 6:00 AM arrives regardless, silent and unmoved by my death."**  
Count: 105 ✓ (target 105-137)

**Final version with "utterly" for safer range**:  
**"At 3% my vibration motor seizes mid-alarm — 6:00 AM arrives regardless, cold and utterly unmoved by my death."**  
Count: 110 chars (Unicode) + LF = 110 total. Within 105-137 target.

3-word angle: vibration motor seizes  
Saturated cluster avoided: tell-my-charger, last-words, one-choice, generic-confession  
Criterion 1: Is one original funny sentence in English, at most 140 characters, spoken by a phone at 3% battery as it dies; loses to any entry that is on the subject. -> "At 3% my vibration motor seizes mid-alarm — 6:00 AM arrives regardless, cold and utterly unmoved by my death."  
Criterion 2: Earns a real laugh or at least a sharp smile, with a turn or twist that surprises. -> "vibration motor seizes mid-alarm — 6:00 AM arrives regardless, cold and utterly unmoved by my death"

---

**Final selected entry** (110 chars including LF):
```
At 3% my vibration motor seizes mid-alarm — 6:00 AM arrives regardless, cold and utterly unmoved by my death.
```

Verification:
- Unicode chars (with LF): 110 ✓ (gate 1-140, target 105-137)
- One sentence, English, first-person phone voice ✓
- No quotes around line ✓
- Specific physical object: vibration motor (hardware) ✓
- Second number: 6:00 AM ✓
- Visible action/damage: motor seizes mid-alarm ✓
- Final clause twist: "cold and utterly unmoved by my death" — concrete consequence, personified indifference ✓
- Clean grammar, reads aloud naturally ✓
- No ledger arithmetic, no wordplay for its own sake ✓

Final check on criteria:
1. ✓ Phone at 3%, dying, one sentence, English, 110 chars with LF
2. ✓ Twist: vibration motor (physical hardware) seizes mid-alarm → 6 AM doesn't care, "cold and utterly unmoved by my death" — time is indifferent
3. ✓ Fresh: hardware failure angle (vibration motor), not charger/last words/choice/confession. Specific physical object (vibration motor), second number (6:00 AM), visible action (seizes mid-alarm), final clause twist with consequence (time arrives cold/unmoved)
4. ✓ Instant clarity: alarm fails, morning comes anyway
5. ✓ Phone voice: hardware component speaking, calm/panic of device