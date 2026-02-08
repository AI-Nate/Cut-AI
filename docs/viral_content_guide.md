# Viral Short-Form Video Content Guide

## Purpose

This document defines the characteristics, frameworks, and selection criteria for identifying clips from longer video recordings that have the highest potential to go viral on short-form platforms (YouTube Shorts, TikTok, LinkedIn, X/Twitter). It is designed to be used as a reference for AI prompts that analyze transcripts and select highlight clips.

---

## Table of Contents

1. [Why Content Goes Viral: Core Frameworks](#1-why-content-goes-viral-core-frameworks)
2. [Platform-Specific Characteristics](#2-platform-specific-characteristics)
3. [The Anatomy of a Viral Short-Form Clip](#3-the-anatomy-of-a-viral-short-form-clip)
4. [Viral Content Archetypes for Educational/Tech Content](#4-viral-content-archetypes-for-educationaltech-content)
5. [Hook Patterns That Stop the Scroll](#5-hook-patterns-that-stop-the-scroll)
6. [Emotional Triggers and Psychological Drivers](#6-emotional-triggers-and-psychological-drivers)
7. [What to Extract from Longer Recordings](#7-what-to-extract-from-longer-recordings)
8. [What to Avoid](#8-what-to-avoid)
9. [Scoring Rubric for Clip Selection](#9-scoring-rubric-for-clip-selection)
10. [AI Prompt Integration Guide](#10-ai-prompt-integration-guide)

---

## 1. Why Content Goes Viral: Core Frameworks

### 1.1 Jonah Berger's STEPPS Framework (from "Contagious")

The most widely validated academic framework for viral sharing. Content goes viral when it triggers one or more of these six principles:

| Principle | Description | Example in Tech/Edu Content |
|-----------|-------------|----------------------------|
| **Social Currency** | Makes the sharer look smart, informed, or "in the know" | "Most developers don't know this shortcut..." |
| **Triggers** | Connects to everyday cues that keep content top-of-mind | Relating a concept to something people encounter daily (email, meetings, coffee) |
| **Emotion** | Evokes high-arousal emotions (awe, excitement, anxiety, anger) | "This AI tool just replaced 3 weeks of my work in 10 minutes" |
| **Public** | Visible and easy to imitate; creates social proof | Showing a workflow others can immediately copy |
| **Practical Value** | Useful, actionable, saves time or money | Step-by-step tutorial, keyboard shortcut, tool recommendation |
| **Stories** | Wrapped in a narrative that carries the message | "I was about to give up on my startup, then I discovered..." |

### 1.2 Brendan Kane's Hook Point Framework

The core premise: you have **3 seconds** to earn attention. The "Hook Point" is the pattern interrupt that stops someone from scrolling past your content. Effective hooks use one or more of:

- **Contrarian statements** that challenge conventional wisdom
- **Curiosity gaps** that create an itch to know more
- **Specificity** that signals insider knowledge (numbers, names, exact steps)
- **Identity triggers** that make the viewer think "this is for me"

### 1.3 The Shareability Equation

```
Viral Potential = (Emotional Intensity x Practical Value x Identity Relevance)
                  / (Cognitive Load x Time to Payoff)
```

Content goes viral when the numerator is high (strong emotions, useful, speaks to who I am) and the denominator is low (easy to understand, fast payoff).

---

## 2. Platform-Specific Characteristics

### 2.1 YouTube Shorts (up to 60 seconds)

- **Algorithm priority**: Watch-through rate (% of viewers who watch to the end) is the #1 ranking signal
- **What works**: High-value tutorials, "did you know" facts, before/after transformations, tool demos
- **Ideal length**: 30-58 seconds (leave room under the 60s limit)
- **Key metric**: Re-watches. Content that people loop or re-watch gets boosted
- **Audience**: Broad tech-curious audience, skews toward discovery

### 2.2 TikTok (up to 10 minutes, but short wins)

- **Algorithm priority**: Completion rate + shares + saves. The algorithm tests content on small audiences first, then expands
- **What works**: Personality-driven teaching, hot takes, "stitch" and "duet" friendly content, trend-aware framing
- **Ideal length**: 15-90 seconds for maximum viral potential
- **Key metric**: Shares and saves signal deep value to the algorithm
- **Audience**: Younger, values authenticity and personality over polish

### 2.3 LinkedIn (native video, up to 10 minutes)

- **Algorithm priority**: Dwell time (how long people stop scrolling on your post) + comments
- **What works**: Professional insights, career lessons, industry analysis, "here's what I learned" stories, contrarian business takes
- **Ideal length**: 30-90 seconds for clips; accompany with strong text post
- **Key metric**: Comments, especially long-form replies. LinkedIn heavily rewards posts that generate discussion
- **Audience**: Professionals, decision-makers. Values credibility, experience, and actionable business insight

### 2.4 X/Twitter (native video, up to 2:20 or longer for premium)

- **Algorithm priority**: Replies, retweets, quote tweets, bookmarks
- **What works**: Hot takes, controversial opinions, concise expertise, "thread-worthy" moments that prompt people to add commentary
- **Ideal length**: 30-90 seconds; shorter is better for retweet velocity
- **Key metric**: Quote tweets (people adding their own take) and bookmarks (people saving for later)
- **Audience**: Tech-savvy, values novelty, wit, and strong opinions. Highly conversational culture

### 2.5 Universal Cross-Platform Principles

- **First 3 seconds decide everything**: The hook must work with or without audio (many users scroll with sound off)
- **Subtitles are mandatory**: 85% of social media video is watched without sound
- **Standalone value**: The clip must make complete sense without any prior context
- **Single clear takeaway**: One idea, one clip. Never try to teach two things
- **Loop-friendly endings**: The best clips feel complete but leave you wanting to re-watch

---

## 3. The Anatomy of a Viral Short-Form Clip

### 3.1 Three-Act Structure (even in 60 seconds)

```
[HOOK: 0-3 seconds]    --> Pattern interrupt. Stop the scroll.
[TENSION: 3-40 seconds] --> Build curiosity, deliver value, create stakes.
[PAYOFF: final 5-15 sec] --> Satisfying conclusion, surprising insight, or call to action.
```

### 3.2 The Hook (First 3 Seconds)

The single most important element. A viral clip hook does one of the following:

1. **Makes a bold claim**: "This one trick saves me 4 hours every week"
2. **Asks a provocative question**: "Why are senior developers mass-quitting React?"
3. **Presents a paradox**: "The best code is the code you never write"
4. **Promises transformation**: "Before this tool, I spent 3 days on deployments. Now it takes 3 minutes"
5. **Creates urgency**: "This API is about to change everything, and nobody is talking about it"
6. **Leverages controversy**: "Unpopular opinion: you don't need to learn DSA to be a great developer"
7. **Uses pattern interrupts**: Unexpected statement, dramatic pause, or visual change

### 3.3 The Body (Value Delivery)

- **Specificity wins**: "Use Cmd+Shift+P then type 'transform'" beats "there's a shortcut for this"
- **Show, don't tell**: Demonstrations and screen recordings outperform talking heads
- **Escalating value**: Each sentence should be more interesting than the last
- **Conversational tone**: Speak like you're telling a smart friend, not lecturing a class
- **Concrete examples**: Real tools, real numbers, real results

### 3.4 The Payoff (Last 5-15 Seconds)

- **Satisfying resolution**: Deliver on the promise made in the hook
- **Memorable one-liner**: End with a quotable takeaway
- **Implied next step**: Leave the viewer wanting to try it themselves
- **Open loop (optional)**: "But the real game-changer is..." (drives to full video or follow)

---

## 4. Viral Content Archetypes for Educational/Tech Content

These are the recurring patterns that consistently go viral in the tech/education space. When selecting clips from a longer recording, look for moments that fit one or more of these archetypes:

### 4.1 "The Aha Moment" (Highest viral potential)
- A concept clicks in a new way
- A connection is made between two seemingly unrelated ideas
- The speaker simplifies something complex into an elegant explanation
- **Signal in transcript**: "The way I think about it is...", "It's actually really simple...", "The key insight is..."

### 4.2 "The Hidden Shortcut"
- A tool, technique, or workflow that saves significant time
- Something most people don't know but should
- **Signal in transcript**: "Most people don't realize...", "Here's what I actually do...", "The trick is...", specific tool names, keyboard shortcuts

### 4.3 "The Contrarian Take"
- Challenges conventional wisdom in the field
- Goes against what is commonly taught or believed
- **Signal in transcript**: "Actually, I think the opposite...", "Everyone says X but...", "Unpopular opinion...", "I stopped doing X and here's what happened"

### 4.4 "The Real-World Story"
- Personal experience with concrete results
- Failure-to-success narrative arc
- Behind-the-scenes of building something real
- **Signal in transcript**: "When I was building...", "We tried X and it failed...", "The real story is...", specific numbers/metrics

### 4.5 "The Framework"
- Gives a mental model or framework for thinking about a problem
- Breaks a complex topic into 3-5 clear steps
- **Signal in transcript**: "Step one...", "There are three types of...", "The framework I use is...", numbered lists

### 4.6 "The Demo/Transformation"
- Before/after demonstration of a tool or technique
- Live coding or building something in real-time
- Visual proof that something works
- **Signal in transcript**: "Let me show you...", "Watch what happens when...", "Here's the result...", screen share references

### 4.7 "The Prediction/Trend"
- Forward-looking statements about where technology is heading
- Hot take on industry trends
- **Signal in transcript**: "In the next 2 years...", "This is going to change...", "The future of X is...", "Everyone will be using..."

### 4.8 "The Mistake/Warning"
- Common mistakes and how to avoid them
- "I wish I knew this when..." moments
- **Signal in transcript**: "The biggest mistake...", "Don't do this...", "I wasted X hours because...", "If I could go back..."

---

## 5. Hook Patterns That Stop the Scroll

When evaluating transcript segments, look for these natural hook patterns. The presence of a strong opening line dramatically increases viral potential.

### 5.1 Tier 1: Strongest Hooks (almost always stop the scroll)

| Hook Type | Pattern | Example |
|-----------|---------|---------|
| **Number + Bold Claim** | "[Specific number] [surprising result]" | "I built a full SaaS app in 47 minutes using AI" |
| **Myth Busting** | "Stop [doing common thing]" | "Stop writing unit tests by hand" |
| **Insider Secret** | "The [thing] nobody talks about" | "The VS Code setting nobody talks about" |
| **Before/After** | "I went from [bad state] to [good state]" | "I went from 200 lines of boilerplate to 3 lines" |
| **Urgency** | "[Thing] is about to change everything" | "This new AI model is about to change how we deploy" |

### 5.2 Tier 2: Strong Hooks (high scroll-stop rate)

| Hook Type | Pattern | Example |
|-----------|---------|---------|
| **Question** | "Why do [experts] always [surprising behavior]?" | "Why do senior engineers avoid microservices?" |
| **Contradiction** | "[Common belief] is actually wrong" | "Clean code is actually wrong and here's why" |
| **Specificity** | "The exact [process] I use to [result]" | "The exact prompt I use to generate entire backends" |
| **Social Proof** | "[Impressive entity] uses [surprising thing]" | "Google's internal teams don't use Kubernetes the way you think" |
| **Identity** | "If you're a [identity], you need [this]" | "If you're a solo developer, you need this AI workflow" |

### 5.3 Tier 3: Good Hooks (effective with strong delivery)

| Hook Type | Pattern | Example |
|-----------|---------|---------|
| **Hot Take** | "Unpopular opinion: [contrarian view]" | "Unpopular opinion: TypeScript slows you down" |
| **Curiosity Gap** | "I found something [intriguing adjective]" | "I found something weird in the React source code" |
| **Challenge** | "Try this and tell me [result]" | "Try this prompt and tell me it doesn't blow your mind" |
| **Comparison** | "[Thing A] vs [Thing B]: the truth" | "Cursor vs Claude Code: the truth nobody will tell you" |

---

## 6. Emotional Triggers and Psychological Drivers

### 6.1 High-Arousal Emotions (Drive Sharing)

Research by Jonah Berger and Katherine Milkman (University of Pennsylvania) found that **high-arousal emotions** -- both positive and negative -- drive viral sharing far more than low-arousal emotions.

**Positive high-arousal (most effective for educational content):**
- **Awe / Wonder**: "I can't believe this is possible" -- when a demo or result exceeds expectations
- **Excitement / Inspiration**: "I need to try this right now" -- when content unlocks new possibilities
- **Amusement / Delight**: "That's so clever" -- when an elegant solution or witty explanation lands

**Negative high-arousal (use carefully in tech content):**
- **Anxiety / FOMO**: "Am I falling behind?" -- when content reveals a skill gap or emerging trend
- **Outrage / Frustration**: "This is broken and nobody is fixing it" -- when content calls out industry problems
- **Surprise / Shock**: "Wait, that actually works?" -- when results defy expectations

**Low-arousal emotions to AVOID (suppress sharing):**
- Sadness, contentment, relaxation, boredom -- these do not drive action

### 6.2 The "Social Currency" Effect

People share content that makes them look:
- **Smart**: "I knew about this before everyone else"
- **Helpful**: "My followers need to see this"
- **Connected**: "I'm part of this community/trend"
- **Successful**: "This is how I work/think"

Content that allows the sharer to gain status by sharing it has dramatically higher viral potential.

### 6.3 The "Practical Value" Effect

In tech/educational content specifically, the **"I need to save this"** reaction is the strongest viral signal. Content that viewers bookmark, save, or send to a colleague taps into:
- **Utility**: "This will save me hours"
- **Reference value**: "I'll need this exact workflow later"
- **Teaching value**: "My team needs to see this"

---

## 7. What to Extract from Longer Recordings

### 7.1 High-Potential Segment Types (Ranked by Viral Potential)

**Tier 1: Almost Always Viral-Worthy**

1. **The "Mind-Blown" Moment**: Speaker reveals something that surprises even experienced practitioners. Look for: gasps, "wow", audience reactions, "I didn't expect that", dramatic pauses after a reveal.

2. **The Killer Demo**: A live demonstration where the result is visually impressive or surprisingly fast. Look for: before/after comparisons, "watch this", real-time building, immediate visible results.

3. **The Quotable Insight**: A single sentence or short passage that distills complex wisdom into a memorable, shareable statement. Look for: deliberate pacing, rhetorical structure, metaphors, analogies.

4. **The Contrarian Argument**: Speaker makes a case against conventional wisdom with compelling evidence. Look for: "actually", "the truth is", "everyone thinks X but", debate-style structure.

**Tier 2: High Potential with Good Editing**

5. **The Step-by-Step Walkthrough**: Clear, sequential instructions for accomplishing something specific. Look for: numbered steps, "first...then...finally", tool-specific instructions.

6. **The War Story**: Personal anecdote about building, failing, or learning something the hard way. Look for: narrative arc (setup-conflict-resolution), specific details, emotional language.

7. **The Trend Prediction**: Forward-looking statement about technology, industry, or career implications. Look for: "in the future", "this will", "within X years", confidence language.

8. **The Tool/Resource Recommendation**: Specific recommendation with context on why and how to use it. Look for: product names, URLs, "I use X for Y", comparison language.

**Tier 3: Situationally Viral**

9. **The Debate/Disagreement**: Two speakers respectfully disagreeing on a topic. Look for: "I actually disagree", "but what about", back-and-forth exchanges.

10. **The Audience Interaction**: A great question from the audience followed by an insightful answer. Look for: question-answer structure, "great question", elaborated responses.

### 7.2 Transcript Signals for High-Value Segments

When scanning a transcript, these linguistic signals indicate potentially viral moments:

**Strong positive signals:**
- Superlatives: "the most important", "the biggest mistake", "the best way"
- Specificity: exact numbers, tool names, file paths, code snippets
- Contrast language: "instead of X, do Y", "not A but B", "before/after"
- Emotional markers: "I love this", "this blew my mind", "game-changer"
- Audience reactions: laughter, applause, "wow", "oh interesting"
- Framework language: "three things", "the key principle", "rule of thumb"
- Story openers: "let me tell you about", "when I was at [company]", "last week I"
- Revelation language: "here's the thing", "what most people miss", "the secret is"

**Weak/negative signals:**
- Filler: "um", "uh", "so basically", "you know what I mean"
- Meta-commentary: "let me share my screen", "can you see this", "sorry about that"
- Administrative: "let's take a break", "any questions so far", "before we move on"
- Repetition: same point being made multiple ways without new information
- Low-energy delivery: trailing off, uncertain language, excessive hedging

---

## 8. What to Avoid

### 8.1 Content That Kills Virality

- **Inside jokes or references** that require prior context to understand
- **Jargon-heavy segments** without explanation (alienates broader audience)
- **Rambling or unfocused** sections where the speaker searches for their point
- **Technical difficulties**: screen sharing issues, audio problems, "can you hear me"
- **Promotional segments**: course plugs, sponsor reads, CTA-heavy moments
- **Greetings and goodbyes**: "welcome everyone", "thanks for joining", "see you next time"
- **Q&A back-and-forth** where the question is unclear or the answer meanders
- **Slides-only content** with no personality, storytelling, or demonstration
- **Recaps/summaries** of what was already covered
- **Scheduling/logistics**: "next week we'll cover", "office hours are on Thursday"

### 8.2 Structural Red Flags

- Segment starts mid-sentence or mid-thought (no clean entry point)
- Segment ends without resolution (no payoff, no takeaway)
- Speaker references visuals that won't be available in the clip ("as you can see on slide 4")
- Multiple topic changes within the segment (no single clear theme)
- Segment depends on a previous segment to make sense ("as I said earlier...")

---

## 9. Scoring Rubric for Clip Selection

Use this rubric to score each potential clip on a 0-100 scale. Clips scoring 70+ are worth extracting. Clips scoring 85+ are strong viral candidates.

### 9.1 Primary Criteria (60 points max)

| Criterion | Weight | 0 (Poor) | 5 (Average) | 10 (Excellent) |
|-----------|--------|-----------|--------------|-----------------|
| **Hook Strength** | x2 (20 pts) | No clear opening hook; starts mid-thought | Decent opening but generic | Immediately compelling; fits Tier 1 or 2 hook pattern |
| **Standalone Clarity** | x2 (20 pts) | Requires extensive prior context | Mostly self-contained with minor gaps | Fully self-contained; any viewer can follow |
| **Actionable Value** | x2 (20 pts) | Abstract or theoretical only | Some practical value | Viewer can immediately apply the insight |

### 9.2 Secondary Criteria (40 points max)

| Criterion | Weight | 0 (Poor) | 5 (Average) | 10 (Excellent) |
|-----------|--------|-----------|--------------|-----------------|
| **Emotional Intensity** | x1 (10 pts) | Flat, informational delivery | Some energy or passion | High-arousal emotion; awe, excitement, or surprise |
| **Shareability** | x1 (10 pts) | No reason to share | Useful to some | "I need to send this to someone" reaction |
| **Quotability** | x1 (10 pts) | No memorable phrases | One decent line | Multiple quotable, tweetable statements |
| **Content Archetype Fit** | x1 (10 pts) | Doesn't fit any archetype | Loosely fits one archetype | Strongly fits a Tier 1 archetype |

### 9.3 Score Interpretation

| Score | Recommendation |
|-------|---------------|
| 90-100 | **Must-clip**: Exceptional viral potential. Prioritize for all platforms. |
| 80-89 | **Strong clip**: High viral potential. Include in batch. |
| 70-79 | **Good clip**: Solid content, may need light editing for maximum impact. |
| 60-69 | **Borderline**: Only clip if you need more content. Consider trimming. |
| Below 60 | **Skip**: Low viral potential. Do not extract. |

---

## 10. AI Prompt Integration Guide

### 10.1 How to Use This Guide in the Cut-AI Prompt

The selection criteria above should inform the Gemini prompt in `config.py`. Here is how each section maps to prompt instructions:

| Guide Section | Prompt Application |
|---------------|-------------------|
| Section 4 (Archetypes) | Tell the AI to classify each highlight into one of the 8 archetypes |
| Section 5 (Hook Patterns) | Tell the AI to evaluate the first 1-2 sentences against hook tiers |
| Section 7 (Transcript Signals) | Tell the AI to look for specific linguistic markers |
| Section 8 (What to Avoid) | Tell the AI to filter out segments matching avoidance criteria |
| Section 9 (Scoring Rubric) | Tell the AI to score each candidate segment before selecting |

### 10.2 Recommended Prompt Additions

When building or refining the highlight extraction prompt, include:

**Viral potential assessment for each highlight:**
```
"viral_score": 0-100,
"viral_archetype": "aha_moment" | "hidden_shortcut" | "contrarian_take" | "real_world_story" | "framework" | "demo_transformation" | "prediction" | "mistake_warning",
"hook_tier": 1 | 2 | 3,
"hook_text": "The exact opening sentence that serves as the hook",
"emotional_trigger": "awe" | "excitement" | "curiosity" | "fomo" | "surprise" | "amusement",
"shareability_reason": "Why someone would share this clip",
"target_platform": "youtube_shorts" | "tiktok" | "linkedin" | "twitter" | "all"
```

### 10.3 Platform-Optimized Selection

When selecting clips for specific platforms, weight these criteria:

| Platform | Prioritize | De-prioritize |
|----------|-----------|---------------|
| **YouTube Shorts** | Demos, tutorials, "did you know", visual transformations | Pure talking-head opinion |
| **TikTok** | Personality, hot takes, trend-aware framing, humor | Dry/corporate tone, jargon-heavy |
| **LinkedIn** | Professional insights, frameworks, career advice, data-backed claims | Memes, overly casual tone, entertainment-first |
| **X/Twitter** | Contrarian takes, quotable one-liners, debate-sparking opinions | Long explanations, step-by-step tutorials |

### 10.4 Clip Length Optimization by Platform

| Platform | Optimal Length | Maximum Length | Notes |
|----------|---------------|----------------|-------|
| YouTube Shorts | 30-58 sec | 60 sec | Must be under 60s; aim for 45-55s |
| TikTok | 15-60 sec | 90 sec | Shorter = higher completion rate = more distribution |
| LinkedIn | 30-90 sec | 2 min | Can go longer if content is high-value |
| X/Twitter | 30-60 sec | 2:20 | Brevity is king; one point per clip |
| Multi-platform | 45-60 sec | 60 sec | Safe range that works everywhere |

---

## Quick Reference: The Viral Clip Checklist

Before finalizing any clip selection, confirm these five requirements:

- [ ] **Hook in first 3 seconds**: Does the clip open with a compelling statement, question, or claim?
- [ ] **Standalone**: Can a stranger understand this clip with zero context?
- [ ] **Single takeaway**: Is there exactly one clear idea or insight?
- [ ] **Emotional trigger**: Does the clip evoke a high-arousal emotion (awe, excitement, curiosity, surprise)?
- [ ] **Shareable**: Would someone send this to a colleague or friend? Would sharing it make them look smart?

If any of these five are missing, the clip is unlikely to go viral regardless of how good the content is.

---

## Sources and Frameworks Referenced

- Jonah Berger, "Contagious: Why Things Catch On" (2013) -- STEPPS framework
- Jonah Berger and Katherine Milkman, "What Makes Online Content Viral?" (Journal of Marketing Research, 2012)
- Brendan Kane, "Hook Point: How to Stand Out in a 3-Second World" (2020)
- Platform-specific algorithm documentation and creator guides from YouTube, TikTok, LinkedIn, and X
- Analysis of viral tech/educational content patterns across platforms (2023-2025 trends)
- Creator economy research from Hootsuite, Sprout Social, Buffer, and HubSpot annual reports
