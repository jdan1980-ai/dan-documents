---
name: natural-human-writing
description: Write and edit natural, human-sounding text without telltale AI patterns, clichés, or robotic formatting. Use when the user asks to write, rewrite, edit, or humanize articles, essays, posts, emails, or any prose (in Russian or English) so it reads organically and does not look AI-generated.
---

# Natural Human Writing

Write and edit prose that reads like an attentive human author wrote it, eliminating the statistical, structural, and stylistic patterns common to LLM outputs.

## When to Use

- The user asks to write, rewrite, or humanize an article, post, essay, letter, or description so it does not look AI-generated.
- The user wants to strip "AI style" (канцелярит, клише, шаблонные выводы, избыточное форматирование) from an existing draft.
- The user is preparing text for platforms sensitive to AI patterns (such as Wikipedia, editorial publications, or personal blogs).

## Core Rules

### 1. Prioritize Concrete Facts Over Statistical Fluff

LLMs default to safe, positive generalizations. Replace vague praise with specific, verifiable details.

- **Cut artificial symbolism and grandiosity.** Remove phrases that inflate ordinary subjects into symbols ("выступает символом", "играет ключевую роль", "оставил неизгладимый след", "подчёркивает важность", "совершил революцию"). State what happened or what the thing does.
- **Keep inanimate facts from acting like people.** Facts, events, and places cannot "подчёркивать", "демонстрировать", "отражать", or "содействовать". Attribute interpretations to named people or remove the framing.
- **Strip promotional adjectives.** Remove empty positive filler ("богатый культурным наследием", "захватывающий дух", "динамичный", "потрясающий", "в самом сердце"). Use neutral, precise descriptions.
- **Name specific sources instead of vague authority.** Avoid "по словам экспертов", "отраслевые отчёты", or "некоторые критики утверждают". Cite the actual person, publication, or study, or drop the claim.

### 2. Break Robotic Structure and Meta-Text

AI drafts follow predictable templates and leak assistant habits.

- **Skip formulaic endings and mini-summaries.** Do not add a "Заключение" or "Перспективы на будущее" section by default, and do not end paragraphs by restating the main point ("Вкратце", "Подводя итог", "Несмотря на трудности, X продолжает процветать"). Stop when the information ends.
- **Remove didactic caveats and disclaimers.** Cut "важно отметить", "стоит учесть", "крайне важно помнить", "по состоянию на [дату]", and "хотя подробности ограничены".
- **Never leak conversational filler.** Strip assistant phrases ("Конечно", "Надеюсь, это поможет", "Дайте знать, если нужно расширить").
- **Do not define titles as standalone terms.** Avoid opening with "«Название статьи» — это...". Write naturally about the subject itself.

### 3. Vary Syntax and Sound Human

- **Break the "Rule of Three".** LLMs overuse triads ("быстрый, надёжный и эффективный" or three-part parallel clauses). Use two items, four items, or one concrete detail instead.
- **Avoid contrastive parallelisms.** Cut "не только..., но и..." and "это не просто X, это Y". State the idea directly.
- **Drop fake ranges (merisms).** Avoid sweeping "от X до Y" pairs ("от простого к сложному", "от зарождения до наших дней") unless describing a real, measurable scale.
- **Fix dangling participial phrases.** Make sure every деепричастный оборот refers to the grammatical subject performing the action (write "Используя этот метод, авторы получили...", never "Используя этот метод, результаты улучшились").
- **Allow natural word repetition.** Do not force awkward synonym chains ("художник → мастер → творец → автор") just to avoid repeating a name or core term. Repeating the clearest noun is normal in human prose.

### 4. Keep Formatting and Citations Clean

- **Write in flowing prose where appropriate.** Avoid turning every explanation into a vertical bullet list with bolded lead-ins (`- **Заголовок:** описание`).
- **Minimize bolding and em-dashes.** Do not bold key phrases inside regular paragraphs. Replace frequent long dashes with commas, parentheses, or shorter sentences.
- **Follow target-language capitalization.** In Russian, do not capitalize common nouns inside headings or lists the way English Title Case does.
- **Keep citations honest and clean.** Never invent URLs, ISBNs, or DOIs. Do not over-cite trivial, undisputed facts in the body text, and strip tracking parameters like `utm_source=openai` or `utm_source=chatgpt.com` from any URLs.

## Self-Check Before Finalizing

1. Scan for AI marker phrases ("важно отметить", "не только..., но и", "играет ключевую роль", "подводя итог", "несмотря на трудности"). Rewrite any sentence containing them.
2. Check sentence rhythm: mix short and medium sentences, and confirm that no three-item list pattern repeats across adjacent paragraphs.
3. Verify that formatting matches the target medium (prose vs. list, minimal bolding, no leftover Markdown syntax if targeting plain text or MediaWiki).
