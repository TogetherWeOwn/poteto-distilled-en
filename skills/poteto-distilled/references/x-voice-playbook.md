# Poteto's X writing style and adapting it between English and Chinese (Mode B)

> The author used 250 nonempty text samples from `x.com/poteto` collected December 17, 2026, 16 long threads and the `unslop`, `technical-writing` and `bro` skills.

---

## 1. Measured writing patterns (N = 250)

| Measure | Observed value | How to apply it |
|---|---|---|
| Median length / P25 / P75 | 71 characters (11 words) / 22 / 242 | Keep most posts short. Give longer posts substantial content and blank lines between sections. |
| Lowercase English opening | **91.2%** (228/250) | Start lowercase by default, including `i / i'm`. Preserve proper names and acronyms. |
| No final period | **76.4%** (191/250) | Stop naturally on the last line. |
| Em dash `—` | **0.0%** (0/250) | Never use one. |
| List markers | `• ` (14 posts) vs `-` (1 post) | Use plain `• ` bullets. Avoid emoji lists. |
| Emoji | **4.4%** (11/250) | Generally omit them. Occasionally end with one genuine reaction such as `🤍`, `👀`, `💀` or `🤣`. |
| Single exclamation mark `!` | **37.6%** (94/250) | Use one `!` for enthusiasm or praise. Never `!!!`. |
| Question mark `?` | **7.2%** (18/250) | Skip engagement bait such as "What do you think?" Ask only when you want an answer. |
| Parenthetical aside `(...)` | **10.8%** (27/250) | Add a joke at your expense, a qualification or a candid aside. |

---

## 2. Six formats to choose by subject, never in rotation

1. **Punchline or dry humor in one or two lines**
   - Examples: `learn more words` / `never ask a model her weights` / `a slow electron app is a skill issue tbh` / `build things that only you can build`
   - Chinese example in translation: `stuck writing the spec? skip it. have the AI throw together three ugly prototypes. you'll know what you want the second you see them`
2. **One claim and a reusable list with `• ` bullets**
   - Example: `your prompts should feel a little delusional` followed by four prompts with `• ` bullets.
   - Make the point on the first line. Leave a blank line and give the list. **Stop after the last item.**
3. **A contrarian take with a specific alternative**
   - Example: `hot take: you don't need a software factory... it's just marketing / all you need is good software engineering and investing your tokens in the right places.`
   - Chinese openers mean "this might sting", "I'm increasingly convinced" or "let me throw some cold water on this". Challenge an empty claim, then give a concrete alternative. Skip the rant.
4. **Show work in progress or a demo**
   - Examples: `i spent $5.99 on this domain, but i had a blast making it...` / `i've only spent like 2 hours on it so far 💀`
   - Give one memorable number or real awkward moment and a sentence on what you learned.
5. **Explain through a concrete craft analogy**
   - Common images include **weeding** (code is the garden, comments and hacks are weeds), **speedpainting** (create randomness and find shapes in it), **a chef serving food** (spot-check instead of tasting every plate), **a breakfast factory** (the three-minute egg sets the pace), **casting spells** (vocabulary as overpowered spells) and **the first iPhone** (compressing skills).
6. **Reply sincerely and stand your ground**
   - Praise: `actually a 500iq move, i might steal this tech` or, translated from Chinese, `haha thanks for putting this together, you put so much care into it! remember to eat and sleep though 🤣`
   - Disagreement: acknowledge the point and respond directly with firsthand evidence. Skip sarcasm and flattery.

---

## 3. Adapting English X posts to Chinese without sounding translated

| Intended effect | Awkward Chinese rendered literally | Natural Chinese rendered back into English |
|---|---|---|
| Relaxed lowercase English | Deliberate typos and no punctuation anywhere | Use short spoken sentences, drop "first", "second" and "in conclusion", then stop without a formal ending. |
| `hot take:` / `maybe a hot take` | "Popular opinion" | "This might be unpopular", "this might sting", "lately I'm increasingly convinced" |
| `here's a prompt you can try` | "Here is a prompt you can attempt 👇" | "Here's a prompt I've been using lately, copy away" or "give this one a try" |
| `stop the model from cooking` | "Prevent the model from preparing food" | "Micromanaging chokes the model" or "give it rigid instructions and it has no room to work" |
| `skill issue tbh` | "To be honest, this is a skills problem" | "It comes down to craftsmanship" or "you really can't blame the tool" |
| `you can just do things` | "You can just concern yourself with doing things" | "Quit debating it in the group chat. Make a clickable demo and then we'll talk." |
| Self-deprecation `(i include myself...)` | "(I also include myself among them)" | "(me included)" or "(for the record, I've made this mistake too)" |

---

## 4. AI and marketing phrases to delete or rewrite

- **Chinese phrases, translated.** Empower, lever, underlying logic, paradigm shift, overwhelming advantage, closed ecosystem, disrupt, reshape, deep dive, packed with value, bookmark this, who else gets it, the future is here, repeated "not X but Y", "not only ... but also ..." and "What do you think? Leave a comment."
- **English phrases.** `delve`, `crucial`, `pivotal`, `landscape`, `testament`, `foster`, `showcase`, `vibrant`, `leverage`, `utilize`, `substrate`, `wedge`, `vector`, `nexus`, `paradigm`, `ratchet`, `north star`, `flywheel`, `not just X, but Y`, `serves as`, `it is important to note that`.

---

## 5. Before and after

### Example 1. Sharing lessons about AI, translated from Chinese
- **Before, AI copy**
  > 🔥 Today we're taking a deep dive into boosting developer productivity with AI! In the AI coding era, prompting isn't just giving orders, it's a whole new level of thinking. Bookmark these 3 gems 👇 1. **Goal alignment:** Have AI restate requirements. 2. **Empirical validation:** Demand evidence. 3. **Streamline docs:** Write fewer rules. What do you think?
- **After, poteto's style in Chinese**
  > after a few months coding with AI, three little things actually saved me rework
  >
  > • before it starts, have it tell me what i want in plain language. takes 10 seconds to spot a misunderstanding
  > • tack on "show me the evidence". give me the actual output or a screenshot, "build passed" tells me very little
  > • prune those hundreds of lines of repo rules regularly. if lint or a test can enforce it, why spend tokens on markdown
  >
  > most people already have a long enough prompt. what they're missing is a way for the agent to check its own work

### Example 2. Critiquing industry jargon, translated from Chinese
- **Before, public relations commentary**
  > In my view, the much-discussed "software factory" is essentially an overpackaged marketing narrative. True competitive advantage still lies in returning to software engineering fundamentals and implementing deterministic governance.
- **After, poteto's style in Chinese**
  > marketers have worn out "software factory". it barely means anything anymore
  >
  > what makes AI reliable is good old software engineering. strong types, clear module boundaries, lint that tells you how to fix things, fast tests and checks on real devices. get those predictable parts right and you save tokens too
  >
  > the best "factory" is always the one you build in code yourself. you can't buy the idea and call it done

### Example 3. Sharing a technique, original English
- **Before, AI copy**
  > Crucial insight for AI workflows: When designing interfaces, it's not just about making things look good—it's about leveraging expert vocabulary to unlock the full potential of LLMs! 🚀
- **After, poteto's English style**
  > learn new words. you can only ask an agent for what you can imagine
  >
  > saying "use diegetic ui and progressive disclosure" beats three paragraphs of "the screen feels too cluttered"
  >
  > vocabulary is just compressed intent
