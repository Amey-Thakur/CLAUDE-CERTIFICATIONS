# Developer – Professional notes

Working notes on the CCDV-P blueprint, written from the [exam guide](exam-guide.pdf) rather than from sitting the exam. Where the guide is explicit, this restates it; where it is terse, this says what the objective seems to be reaching for and marks that as inference.

## What makes this exam different

Foundations asks whether you can build on the platform. Professional asks whether you can keep a built thing alive. Almost every objective is phrased as a verb applied to a live system under a constraint: *evaluating* orchestration patterns, *analyzing* trace data, *diagnosing* retrieval failure by stage, *applying* resilience patterns. There is very little that can be answered by recalling what a feature does.

The guide states that Developer – Foundations scope is assumed knowledge. That is worth taking literally: the API mechanics, tool-use loop, and prompt engineering from that exam are the floor, not the material.

## The weighting tells you where to spend time

Domains 1 and 2 carry 37% together, and both are about systems that are already running: orchestration and durable execution on one side, reliability and grounding on the other. The remaining six domains divide 63% between them with none above 12%.

That shape suggests the exam is broad rather than deep. Reading all eight objective lists once is probably worth more than mastering any single domain, because the thin domains still carry 8 to 12% each and a weak one costs more than a strong one gains.

## Distinctions the objectives keep returning to

**Rate limit, safety refusal, context-window stop.** Domain 2 names all three in one sentence about fallbacks. They surface differently at the call site and want different handling: back off, re-route or re-prompt, compact. Conflating them is the classic production bug.

**Agentic search against RAG.** Domain 2 asks for the tradeoff, not a preference. Retrieval failures are to be diagnosed *by stage*, which implies the chunking, embedding, search, rerank and grounding steps are separable and each fails in its own way.

**Offline against online evaluation.** Domain 5 splits them explicitly: golden sets and CI gates on one side, live-traffic sampling and A/B tests on the other. It also asks for metrics matched to task type, so extraction, generation, agentic and retrieval-grounded work are not measured the same way.

**Time to first token against total latency.** Domain 6 names the distinction directly, which usually means an item hinges on it. Streaming helps one and not the other.

**Workflow against agentic.** Domain 1 frames this as a decision made *from production cost, reliability and quality data*, about a system already running. That is a different question from the Foundations version, which is about choosing at design time.

## Security is wider than filtering

Domain 7 is 11% and spans three things that are often treated separately: guardrail architecture, adversarial testing, and enterprise identity. The guide names the OWASP Top 10 for LLM Applications and the NIST AI Risk Management Framework with its Generative AI Profile. Those are the only two external frameworks cited anywhere in the blueprint, which makes them worth at least a skim.

The phrase worth memorizing is the combination it calls high-risk: private data access, untrusted input, and external communication. An agent with all three is an exfiltration path by construction.

## Domain 8 is the unusual one

Agent Fleet Operations for Software Delivery, 10%, has no counterpart in the other four exams. It is about running many coding agents: parallel worktrees, merge strategy, AI code review in shadow mode before it gates merges, unattended and event-driven operation, and organization-wide configuration with MCP allowlists and a sharing quality bar.

This reads as the most recent material in the program and the least likely to be covered by prior experience. If anything on this list is unfamiliar, it is probably the cheapest 10% available.

## What this repository does not have yet

There is no question bank for CCDV-P. The practice set in [practice-questions.md](practice-questions.md) is a first ten; the three timed mock exams that the other four certifications carry have not been written. Until they exist, [the browser practice engine](../guide/quiz.md) and `mock_exam.py` cover the other four papers only.

---

Facts last verified against the official sources on 2026-11-29. These notes are the maintainer's own. Exam facts come from the [official guide](exam-guide.pdf). [Repository index](../README.md)
