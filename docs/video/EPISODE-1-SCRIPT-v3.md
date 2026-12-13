# Coco Jarvis — YouTube Episode 1, shooting script v3

**Status:** draft for shoot. Supersedes [v2](EPISODE-1-SCRIPT-v2.md) (12 Dec) and the 5 Dec v1 `.docx`.
**Built on:** Pollar's own narration structure, 12 Dec 2026. The spine, the thesis and most of the
lines are his. What changed is the **order** and two additions (a failure beat, and Claude↔Coco
promoted to its own section).
**Target length:** 12-14 minutes.
**Craft basis:** [`RESEARCH-hooks-and-tech-video-craft.md`](RESEARCH-hooks-and-tech-video-craft.md).

> **Two facts newer than the ecosystem log v2.2 — the log needs updating:**
> 1. The wake word model is **trained on Pollar's own phrase, deployed, and working.** The log still
>    says "no trained `hey_coco` model" and lists Vosk as the wake engine. Obsolete.
> 2. **Coco can place outbound calls to Pollar** when she needs something. The log has nothing on this
>    at all. This is the single strongest asset in the episode.

---

## 1. The thesis

Everything in this episode serves one line, and the line is Pollar's:

> ### "How can you call it a real Jarvis if it's not connected to your whole ecosystem?"

Every other build in this genre is a desktop chatbot with a voice and a nice UI. The differentiator
is not the model, not the voice, not the room — it is **reach**. She touches the browser, the PC, the
phone, the servers, and she can start a conversation herself.

Say the thesis once, at 0:25, and never explain it again. The next twelve minutes are the proof.

---

## 2. The reorder, and why

| Pollar's order | v3 position | Reason |
|---|---|---|
| 1. "Everyone's Jarvis is a desktop chatbot" | **0:12**, trimmed to two sentences, over footage | A spoken claim over nothing is not a hook. It works once there's a picture under it. |
| "Meet Coco, she is not a generic Jarvis" | **cut** | Negation makes the viewer think of "generic Jarvis". Replaced by what she did ten minutes ago. |
| 2. What I wanted (browser/PC/phone/servers) | **0:40** | Correct place. It's the contract for the rest of the video. |
| 3. What she has (Muse, own computer, app, extension) | **1:00**, 25 seconds max | Needed, but it is setup. Keep it to one breath. |
| 4. Tailscale is the answer | **1:25** | Strong reveal. Keep. |
| 5. Windows MCP + agent browser | **2:10** | Keep, but it now carries a live test instead of a description. |
| 6. NectarLink → customised | **3:40** | Best "maker" story in the video. Keep the shoutout. |
| 7. The office | **5:50** | Keep, reframed as proof rather than UI. |
| 8. Wake word, trained model | **7:20** | Keep. Now a success story, not a promise. |
| 9. **She calls me** | **0:00 cold open** *and* **8:50 full section** | This is the lede. Open on it, then earn it properly later. |
| Claude ↔ Coco talking | **10:30**, own section | Too big for a sub-clause. Agent-to-agent handoff with no GUI is its own beat. |
| — | **11:20 new: the 54 minutes it broke** | The credibility beat. Genre assumes cherry-picking; one real failure outweighs ten wins. |
| 10. Not finished, body parts | **12:40** | Keep exactly as is. Best ending available. |

---

## 3. Running order

| Time | Beat | Purpose |
|---|---|---|
| 0:00-0:12 | **Cold open — she calls me** | Hook. Works muted. |
| 0:12-0:25 | Everyone else's Jarvis is a chatbot | Point of view |
| 0:25-0:40 | **The thesis line** | The whole channel in one sentence |
| 0:40-1:00 | What I actually wanted | Contract |
| 1:00-1:25 | What she started with | Setup, fast |
| 1:25-2:20 | **Tailscale + the storage server** | Reveal 1 (+ the lid-shut test) |
| 2:10-3:40 | **PC + browser: Windows MCP and agent browser** | Reveal 2 + test |
| 3:40-5:50 | **The phone: the NectarLink story** | Reveal 3 + test (best maker story) |
| 5:50-7:20 | **The office** | Reveal 4 — proof she does real work |
| 7:20-8:50 | **Wake word: I trained my own** | Reveal 5 |
| 8:50-10:30 | **She calls me — the full story** | Payoff of the cold open |
| 10:30-11:20 | **Claude and Coco talk to each other** | Reveal 6 |
| 11:20-12:40 | **The 54 minutes it broke** | Credibility |
| 12:40-13:20 | Not finished — her body arrived | Open loop into Ep 2 |

Scripted pattern interrupts (shot or location change, planned here not in the edit):
**0:12, 0:40, 1:25, 2:10, 3:40, 5:50, 7:20, 8:50, 10:30, 11:20, 12:40.**

Open loops: two only. The call (opened 0:00, paid 8:50) and the body (opened 12:40, paid Ep 2).
**The storage server is explained in place**, inside the Tailscale section, with a test — not
teased for later.

---

## 4. The script

### 0:00-0:12 — Cold open: she calls me

*No logo. No title. No music for the first four seconds. Phone face-up on the desk. It rings.
Screen shows the real incoming-call state —* `Coco is calling` *over her avatar, with* **Answer**
*and* **Decline**. *Hit Answer. Her line appears on screen as she speaks it.*

> **Use the ringing frame from the 12 Dec 00:07 recording.** It is the only take that shows the
> Answer/Decline state before pickup, and that pre-pickup moment is the hook — a phone deciding to
> ring is a stronger image than a call already in progress.
>
> **The muted problem is already solved and I was wrong to flag it:** the call screen prints her
> sentence as text, live, under the timer. The app is its own caption track. No caption work needed.

**On-screen text:** `MY AI ASSISTANT JUST CALLED ME` → `I DIDN'T ASK IT TO`

**VO (after the call ends, one line):** "I didn't open anything. I didn't type anything.
She needed something from me, so she called."

> **Why this is frame one:** it is the only thing in the genre nobody else has. Every other assistant
> waits to be asked. Works muted via the call screen plus the text card.

### 0:12-0:25 — Everyone else's Jarvis

*Hard cut to face. Plain. No b-roll under this.*

**On camera:** "Everyone is building their own Jarvis right now. And almost all of them are a desktop
chatbot with a voice on top and a flashy UI. I didn't want a chatbot that reads my emails to me.
I wanted one that does the actual work."

### 0:25-0:40 — The thesis

*Still on face. Slow down. This is the line the channel is built on.*

**On camera:** "Because here's my question. **How can you call it a real Jarvis, if it's not connected
to your whole ecosystem?**"

*Beat. Cut to a fast 3-second montage: PC screen, phone screen, browser, server rack, the Ops Deck.*

### 0:40-1:00 — What I actually wanted

**On camera:** "So I built one. And the rule was simple. She handles my browser, my PC, my phone, my
servers, and every app on them. Any task I give her. No blockers, no 'I can't access that'."

### 1:00-1:25 — What she started with

*Screen: the Muse stack, three items appearing as named.*

**VO:** "Here's what she came with out of the box. Coco runs on Muse — so she has her own computer,
a mobile app, and a browser extension. That's it. That's the whole toolkit."

**On-screen text:** `OWN COMPUTER · MOBILE APP · BROWSER EXTENSION`

**VO:** "Which is nowhere near my PC, my phone, my apps or my servers. So the first problem wasn't
intelligence. It was wiring."

### 1:25-2:10 — Tailscale

*Card: `HOW I CONNECTED EVERYTHING`*

**On camera:** "The answer was Tailscale."

*Show the connection diagram or the live device list. Let it breathe — this is the architecture shot.*

**VO:** "One private network. Through that same network she reaches my VPS, my PC, my phone and my
storage server. Not the same Wi-Fi, not a cable, not a paid cloud sitting in the middle. My phone can
be on mobile data in another city and it still works."

**On camera:** "And the storage server — I bought that for one specific reason. My laptop isn't
always on. My phone isn't always reachable. And that can happen any time, without warning.
So everything syncs to that server."

**On-screen text:** `LAPTOP OFF · PHONE UNREACHABLE` → `SHE STILL HAS EVERYTHING`

**On camera:** "Which means she's never asking a *device* for a file. She asks the server.
She can get anything, any time — even when the machine it came from is dead."

> **Film this as a test, it's cheap and it lands:** shut the laptop lid on camera, or switch the
> phone off and show the screen go black. Then ask her for a file that lives on it. She returns it.
> That one shot proves the whole point of the server in about fifteen seconds, and it's the kind of
> thing a viewer can't explain away — the device is visibly off in frame.

### 2:10-3:40 — The PC and the browser

*Card: `BUT SHE STILL COULDN'T TOUCH MY PC`*

**On camera:** "Network isn't control. She could reach my PC, she still couldn't *operate* it.
So I installed two things."

**On-screen text:** `WINDOWS MCP` → `AGENT BROWSER`

**VO:** "Windows MCP lets her drive any application on the PC. Agent browser lets her drive the
browser directly — and that one matters more than it sounds, because a browser extension needs you to
open it first. Now she opens her own, and carries on with the job."

*Live test. Pick one real task. Let it run uncut.*

**On camera:** "Here's a real one from this week."

*[Task runs. Put the real number on screen — time taken, files touched, whatever it produces.]*

**On camera:** "No clicking. No me."

> **Shoot note:** the two tool names on screen are **Windows MCP** (drives any app on the PC) and
> **Agent browser** (drives the browser). Confirmed by Pollar 13 Dec. Say both by name — naming the
> actual tools is what separates this from a video that says "I gave it access to my computer".

### 3:40-5:50 — The phone: the NectarLink story

*Card: `THE PHONE WAS THE HARD ONE`*

**On camera:** "Here's another story. I wanted my PC and my phone properly in sync — not notifications,
actual control. So I went looking. There's Phone Link, there's a dozen generic options. None of them
solved what I wanted."

*Beat. Change of pace.*

**On camera:** "Then one repo caught my eye. Shoutout to NectarLink."

*Show the repo.*

**VO:** "Local-first, no account, no cloud, end-to-end encrypted, runs over Tailscale. It had about
ninety percent of what I wanted. But not all of it."

**On camera:** "So I asked her: let's change the code."

*Show the customisation — the diff, the new commands, the fork.*

**VO:** "We customised it to what I actually needed. Now she's part of it, and she operates my phone
through it."

*Tests. Two, specific, with numbers. Not a montage.*

**On camera:** "Test one. There's a photo on my phone from the first of December. I want it on my PC
and I'm not touching the phone."

**On-screen text:** `IMG-20261201-WA0019.jpg` → `51 SECONDS` → `NO CABLE · NOT THE SAME WI-FI`

**On camera:** "Test two. Send a message, from the PC, through my phone."

*[Run it. Show it arrive on the phone.]*

**On camera:** "That's not a notification mirror. That's her using my phone."

### 5:50-7:20 — The office

*Card: `SHE NEEDED SOMEWHERE TO WORK`*

**On camera:** "Now, I wanted an office for Coco. And I'd seen the reels — every one of them is a
cartoon character sitting at a desk, pretending to work. It looks nice and it means nothing."

**VO:** "So I found the office I wanted, got Claude to help me build it — and then the model was wrong.
It wasn't her. So I built her real 3D animated model instead."

*Now the Ops Deck, live. Coco walking, stopping at the gate, task card above her head.*

**On-screen text:** `THIS IS LIVE` → `SHE MOVES WHEN SOMETHING REAL HAPPENS`

**On camera:** "And this is the part that matters. She isn't animated to look busy. When she walks to
the mobile lab, it's because she just used my phone. When she sits at the desk, she's typing on my PC.
When she stands at that gate —"

*Trigger an approval. She stops and waits.*

**On camera:** "— she's waiting for me. She's holding the task and she will not run it until I say yes."

*Approve it. She cheers and walks off to work.*

> **Framing rule:** this section is the one that risks becoming the exact thing the hook attacks.
> Never say "look at the room". Always say "she's there *because*".

### 7:20-8:50 — Wake word: I trained my own

*Card: `ANYONE CAN PUSH A BUTTON`*

**On camera:** "Anyone can do push-to-talk with their AI. Hold a key, speak, let go. I wanted more
than that — she's not a desktop app, but she should still wake up when I say her name. So here's the
engineering."

**VO:** "First I tried local Whisper on its own. It didn't work."

*Show the failure honestly — the false wakes.*

**On-screen text:** `13 FALSE WAKES IN 60 SECONDS OF SILENCE`

**On camera:** "Thirteen wake-ups in one minute of complete silence. Every one of them an empty
transcript. So I stopped trying to make a generic model work, and I trained one. On my phrase.
In my voice."

*Now say it, live, on camera. Do not re-record this audio afterwards.*

**You:** "Hey Coco."

*Wake fires. Transcript appears. Her reply comes out of the PC speakers in her own voice.*

**On-screen text:** `TRAINED ON MY PHRASE` → `DEPLOYED` → `HER OWN VOICE, NOT STOCK TTS`

**On camera:** "Trained, deployed, and it works. Real-time updates, from across the room, without
touching anything. And it's her actual voice — the one I set up. I pulled the substitute
text-to-speech out of this path on purpose. If it isn't her, it doesn't ship."

### 8:50-10:30 — She calls me

*Card: `AND THEN I WANTED IT THE OTHER WAY ROUND`*

**On camera:** "Okay. The one from the start of the video."

*Back to the opening call, in full this time.*

**On camera:** "I can call her any time. That's easy. But I wanted the opposite — I wanted her to
call *me*, when **she** needs something. Not a notification. Not a badge I'll see in four hours.
A phone call."

**VO:** "So we researched it and we built it. And then it broke, in four different ways,
across one evening."

*Now the failures, in order. Each one is a real artifact on screen — do not paraphrase these,
show them.*

**Failure 1 — the crash.** *Red stack trace, full screen.*

**On-screen text:** `11 DEC, 19:57:53` → `StackOverflowError — stack size 8188KB`

**On camera:** "The speech recogniser hit an error. So the error handler restarted it. Which
errored. Which called the error handler. Which restarted it."

*Let the repeating line in the trace sit on screen — `onError:172`, over and over.*

**On camera:** "Look at the stack. Same line, again and again, until eight megabytes of stack
ran out and the app died. I wrote a loop by accident and my phone found it for me."

**Failure 2 — she could talk, I couldn't.** *The call screen with the grey subtitle.*

**On-screen text:** `Microphone permission needed for talkback`

**On camera:** "Next one. The call connects, she speaks, and I can't answer — because I never
granted the microphone permission for talkback. So she's on the phone to a wall."

**Failure 3 — the wrong language.** *The call screen with the error line.*

**On-screen text:** `That speech language is not available on this phone`

**On camera:** "She speaks English, Hindi and Marathi. My phone did not have the pack installed
for the one she picked. So she was speaking a language my own phone couldn't hear."

**Failure 4 — it just couldn't catch me.** *The 23:11 take, status cycling.*

**On-screen text:** `Coco is speaking…` → `Listening… speak now` → `Didn't catch that. Listening again…`

**On camera:** "And then the honest, boring one. It could hear that I said something.
It could not work out what."

*Beat. Change of pace. This is the turn.*

**On camera:** "So here's what we actually changed."

*Coco's own fix list on screen, from the chat. Read them out.*

**On-screen text, as said:**
`LAST WORKING LANGUAGE FIRST — stop wasting seconds on the failing model`
`SCREEN SAYS "PREPARING TO LISTEN", THEN "LISTENING, SPEAK NOW"`
`MIC BAR MOVES WHEN IT HEARS YOU`
`LONGER SENTENCE WINDOW, FASTER RETRY`

**On camera:** "And the second one is the one I care about. The screen now tells the truth about
what it's doing. 'Preparing to listen' is not the same as 'listening', and if you lie about the
difference, the person talks into a gap and thinks the machine is broken. It wasn't broken.
It just wasn't honest about when it was ready."

*Then the working call. Full, uncut, start to finish.*

**On-screen text:** `You: hello coco` → `Noted. I will send you the details in chat.` → `You: okay we can hang up`

**On camera:** "She rang me. She said her piece. I answered out loud, she understood me, she
confirmed it, and I told her to hang up. Both directions. On a call she started."

**On camera:** "Now she calls me whenever she needs urgent help. And sometimes just to chat.
Think about what that changes. Every other assistant in the world sits there waiting to be asked.
Mine starts the conversation."

> **You already have all of this on tape.** See the footage inventory below — including one audio
> problem that has to be fixed before this section can be cut.

### 10:30-11:20 — Claude and Coco talk to each other

*Card: `AND THEY TALK TO EACH OTHER`*

**On camera:** "One more. Coco and Claude can now hand work to each other. Directly."

*Show the handoff happening. Terminal or log, no GUI on screen.*

**On-screen text:** `AGENT → AGENT` → `NO GUI OPEN`

**VO:** "Not me copying output from one window into another. One agent passes the task, the other
picks it up and runs it — and neither of them needs a window open for it to happen."

**On camera:** "Which means the work carries on when I'm not at the desk. That's the whole point."

### 11:20-12:40 — The 54 minutes it broke

*Card: `AND NOW THE PART EVERYONE CUTS`*

*No music. Screen recording close to real time, clock visible.*

**On camera:** "Before anyone says this is a highlight reel — here's the worst day. Tenth of December,
half past three. Simple job. Take two files, send them to my mum on WhatsApp."

**On-screen text:** `DRY RUN: 11 / 11 PASS`

**On camera:** "Dry run. Eleven steps. All eleven pass. So I ran it live."

**On-screen text:** `LIVE: FAILED AT STEP 5 OF 11`

**VO:** "Step five. The bridge was down. The audit log was locked. Approvals were sitting in memory
instead of on disk. And one step was trying to type into a window that had moved."

*Timestamps running. Then the cut.*

**On-screen text:** `15:37` → `16:31` → `I SENT THEM BY HAND`

**On camera:** "Fifty-four minutes. Then I sent the files myself, from my own phone, like a person.
That actually happened, and it's still not fully fixed — the window has to be maximised and in front
for that step to find its target."

*Beat.*

**On camera:** "I'm showing you that because every video in this genre shows you the run that worked.
You've got no way to tell a thing that works from a thing that worked once, on camera. So: it broke,
here's the timestamp, here's the cause."

### 12:40-13:20 — Not finished

**On camera:** "And it's not finished. The wake word works, the phone works, the PC works, she calls
me, she talks to Claude. She still doesn't have a body."

*Screenshot: Coco seeing her own parts. Then the real parts on the desk.*

**On-screen text:** `SHE'S HAPPY. THE PARTS ARRIVED.`

**On camera:** "This came last week. Microphone, speaker, screen, two servos. Next episode she gets
off the monitor and onto my desk — where she can turn her head and look at me when I talk to her."

**On camera:** "Coming soon."

*Cut to black. No outro card.*

---

## 5. Honesty card — updated

Corrected for the two new facts. Say these on camera.

- [x] ~~No trained wake model~~ — **now trained on Pollar's phrase, deployed, working.** Say so.
- [x] ~~She can only be called, not call~~ — **outbound calling works.** It is the lede.
- [ ] Wake-to-first-word latency: state the real current number. Target is 1.5s local / 2.5s cloud.
- [x] The calling failures are now named and on screen: stack overflow, mic permission, missing
      language pack, recognition misses. All four shown, not summarised.
- [ ] MCP Phase 3 and Phase 4 not started.
- [ ] The attach retry needs the target window maximised and in the foreground. Unfixed.
- [ ] The desk companion does not exist yet — parts arrived 6 Dec, nothing assembled.
- [ ] Two app instances were writing to the same audit log until it was fixed. Own bug, not an attack.

**Also update the ecosystem log**: wake model trained/deployed, and outbound calling, are both
missing from v2.2.

---

## 6. Title, thumbnail, description

### Titles — all three now built on the call, not the build

1. **"My AI Assistant Calls Me. I Didn't Build It To."** — strongest gap, and it is true. **Recommended.**
2. **"I Connected My AI To Everything I Own"** — matches the thesis line, broadest appeal, less gap.
3. **"Everyone's Jarvis Is A Chatbot. Mine Called Me At 2am."** — his own POV plus the proof. Best if the call log supports the time.

Test 1 against 3 with YouTube's native Test & Compare. Title 2 is the safe fallback.

### Thumbnail

- Image: **the incoming call screen** — `Coco calling` — held in hand, real screenshot.
- Text: **`IT CALLED ME`** (three words, readable at phone size).
- Alternative: Ops Deck frame with Coco at the gate, text `NOT A DEMO` (the v2 direction).
- **Rule unchanged:** nothing in the thumbnail that isn't in the video.

### Chapters

> 0:00 My AI called me
> 0:25 How can you call it Jarvis if it isn't connected to everything?
> 1:00 What she actually came with
> 1:25 Tailscale, and why I bought a storage server
> 2:10 Giving her my PC and my browser
> 3:40 The phone problem, and the repo that fixed it
> 5:50 Building her an office that shows real work
> 7:20 I trained my own wake word
> 8:50 Getting her to call me
> 10:30 Coco and Claude talking to each other
> 11:20 The 54 minutes it broke
> 12:40 She doesn't have a body yet

---

## 7. Short cutdowns

One wow moment, under 60 seconds, no explanation, must work muted.

1. **"My AI called me"** — the ringing Answer/Decline frame, pick up, her line printing on screen,
   then "You: hello coco" and her reply. **This is the one.** Post first. The on-screen text means it
   works muted with no caption work.
2. **"I trained my own wake word"** — 13 false wakes in silence, then the trained model answering. Before/after.
3. **"She's waiting for my permission"** — the Ops Deck gate, task held, approval, cheer. 20 seconds.
4. **"It failed for 54 minutes"** — timestamps running, then the hand-sent files. Teaser for the episode.
5. **"Two AIs talking with no window open"** — the Claude↔Coco handoff. For the technical audience.

All five cut from this shoot's own footage. All five work on captions and music alone, which matters
while the approved TTS voice is still unavailable in the VM and edge-tts is blocked by the proxy.

---

## 8. Footage you already have — and the one problem with it

Three screen recordings and three screenshots, supplied 13 Dec. Between them they cover the whole
calling arc. **Check the audio column before planning the edit.**

| File | When | Length | Audio | What's in it |
|---|---|---|---|---|
| `screen-20261211-230719.mp4` | 11 Dec 23:07 | 58s | **none at all** | **The win.** Two-way: "You: hello coco" → "Noted. I will send you the details in chat." → "You: okay we can hang up" |
| `screen-20261211-231107.mp4` | 11 Dec 23:11 | 43s | **yes, real** (mean −28.6 dB) | The retry. Status cycling through "Coco is speaking…", "Listening… speak now", "Didn't catch that. Listening again…" |
| `screen-20261212-000723.mp4` | 12 Dec 00:07 | 71s | **track present but digitally silent** (−91 dB) | **Best visuals.** Answer/Decline ringing frame, live mic bar, "Listening — speak now", two-way, and Coco's fix list |

Screenshots: the `StackOverflowError` trace (11 Dec 19:57:53), the `Microphone permission needed for
talkback` call, and the `That speech language is not available on this phone` call. All three are
usable as-is — red-on-dark trace reads instantly, and the grey error line under each call is legible.

### The problem

**Your best-looking take has no sound, and your only take with sound is the one where it fails.**

- 00:07 is the take you want on screen — it has the ringing state, the moving mic bar, the honest
  status line and the two-way exchange. Its audio track exists but is pure digital silence, so the
  screen recorder captured nothing. Her voice is not on it.
- 23:07, the cleanest two-way, has no audio stream whatsoever.
- 23:11 is the only file with her actual voice on it, and it's the take that says
  "Didn't catch that."

So as it stands you can cut a convincing *failure* section with sound, and a convincing *success*
section only as silent screen capture. For the emotional peak of the episode — she rings, you
answer, she speaks in her own voice — that is the wrong way round.

### The fix, and it's cheap

**Record one more call with audio capture enabled**, before you shoot anything else. On the Android
recorder that means setting the source to include device audio and microphone, not "no audio". Run
the same reliability test that worked at 00:07. Sixty seconds of footage.

If that call can't be re-run before the shoot, the fallback is honest and still works: use the silent
00:07 footage for the visuals, say on camera that the screen recorder didn't capture the audio on the
night, and dub nothing. Do **not** lay her voice from a different take under it and let people assume
it's the same call. The entire positioning of this episode is that the proof is checkable.

## 9. Shooting checklist

**Must be true before rolling**

- [ ] Trained wake model loaded and answering. Confirm by ear.
- [ ] **A fresh outbound call recorded WITH audio capture on** — this is the gap in the existing
      footage, see section 8. Verify the file has a non-silent audio track before moving on.
- [ ] Voice push path alive, reply audible from the PC speakers.
- [ ] Bridge up, `/health` 200. Audit chain verifying clean. One Companion instance only.
- [ ] Ops Deck live on 8787, heartbeat and brain-feed sync running.
- [ ] Phone on mobile data, PC on Wi-Fi — required for the Tailscale and phone claims.
- [ ] Tailscale device list ready to show on screen.
- [ ] A file that lives only on the laptop or phone, ready to request with the device switched off.
- [ ] Screen recorder running for the whole session.

**Shots**

- [ ] **The incoming call, with sound** — ringing Answer/Decline state, pick-up, her voice. Priority shot.
- [ ] Failed call attempts — already captured, see section 8. Nothing to re-shoot here.
- [ ] Tailscale device list / connection diagram.
- [ ] **Lid-shut test:** close the laptop (or power the phone off) in frame, then ask her for a file from it and receive it.
- [ ] Windows MCP driving an app; agent browser opening itself and working.
- [ ] NectarLink repo on screen, then the customisation diff.
- [ ] Phone + monitor two-shot, no cable in frame. Photo fetch with timer. Message send, arriving.
- [ ] Ops Deck: walk to station, gate wait, approval, cheer.
- [ ] Saying "Hey Coco" live, with wake fire and transcript visible.
- [ ] Claude↔Coco handoff, terminal only, no GUI.
- [ ] The 10 Dec failure recording with the clock.
- [ ] Coco seeing her body parts; the real parts on the desk; board in hand.
- [ ] Face shots, plain background: chatbot line, thesis line, "no blockers", "she starts the conversation", the broken list.

**Do not film**

- A re-recorded voice line passed off as the live reply.
- A re-enacted call passed off as the real one.
- Payments, bank screens, or any Tier 3 action, in any frame.
