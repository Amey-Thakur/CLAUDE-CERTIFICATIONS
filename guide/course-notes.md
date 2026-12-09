# Course notes

What I took away from each of the 29 courses I have taken, and which exam domains it serves where it serves one. These are working notes, not summaries of the course material: enough to decide what to take, in what order, and what to watch for while taking it. Enrollment links and certificates are in [Anthropic courses](courses.md).

## How the courses map to the exams

```mermaid
flowchart LR
    C101[Claude 101 and Platform 101] --> ASSOC[Associate]
    FLU[AI Fluency family] --> ASSOC
    COW[Claude Cowork] --> ASSOC
    API[Building with the Claude API] --> DEV[Developer]
    MCP[MCP: intro and advanced] --> DEV
    CC[Claude Code 101 and In Action] --> DEV
    SKILLS[Agent skills and subagents] --> DEV
    API & MCP & CC & SKILLS --> ARCHF[Architect Foundations]
    CLOUD[Bedrock and Vertex AI] --> ARCHP[Architect Professional]
    ARCHF -. recommended order .-> ARCHP
```

## Claude platform

**Claude 101.** The orientation course. Take it first even if you have used Claude for months, because it names things precisely: Projects, Artifacts, research mode, and where each fits. The Associate exam's Product and Model Selection domain is largely this vocabulary applied to scenarios. Watch for the sections on when *not* to reach for a feature.

**Claude Platform 101.** Wider than Claude 101: how the products relate and where the platform boundaries sit. Useful for Associate candidates who need to explain Claude to stakeholders, and worth an hour for Architect candidates who have only ever seen the API.

**Claude Code 101.** The mechanics: installing, running, and working in a session. Short. If you already use Claude Code daily, skim it and go to Claude Code in Action instead.

**Claude Code in Action.** The one that changes how you work. It covers steering long sessions, configuration, automation, and verification, which is precisely the Architect Foundations domain on Claude Code configuration and workflows. Take it with a real repository open and configure as you go; the material rewards doing rather than watching.

**Introduction to Claude Cowork.** The task loop, plugins and skills, and how to steer multi-step work responsibly. Most relevant to Associate candidates and to anyone whose day job is documents and research rather than code.

**Introduction to Claude Tag.** Eleven lessons and a quiz on Claude Tag, which puts Claude inside a team's Slack workspace. It covers where to hand it work, which of a DM, a private channel and a public channel each suit, how to correct it so the correction holds for everyone in the channel rather than for you alone, and how to give it a standing job that runs on a schedule or as a reply it offers without being tagged. Written for the person using it in their channels rather than the admin installing it, who is sent to a separate setup guide. Nothing in it is examined. Marked beta, and it issues a badge and no certificate.

## Developer and integration

**Building with the Claude API.** The core Developer course and the highest-value hour on this list, because Applications and integration is a third of that exam. Pay closest attention to the parts you would otherwise skim: streaming, batch versus realtime, prompt caching, and error handling. Those are exam-heavy and easy to assume you already know.

**Tool use with the Messages API.** Assumes tool use already runs in your code and fixes it one failure at a time across eight lessons: Claude choosing the wrong tool, the backend rejecting a call, a response that stalls, and input tokens that grow with every tool result. Each lesson works one problem through a fictional consultancy, and you write no code on the page, so the value comes from applying each fix to your own tools afterwards. It does not teach the first round trip, and it sends you to Claude Platform 101 if you have never written the loop by hand. The subject sits inside the Developer exam's Applications and integration domain, but the course is not listed in any prep path. A graded quiz issues a badge, and there is no certificate.

**Introduction to evals.** Four lessons on building a graded eval over your own cases, so a model and a prompt are chosen from evidence rather than impression and keep being checked after release. The newest course in the catalog and the first devoted to evaluation, which is a named domain in both Architect blueprints and becomes a 10% domain on Developer – Foundations [from 7 December](program-changes.md#december-7-three-exams-are-rewritten), up from 2.6%. It stays with prompts that run as a single call to the Messages API, so it does not cover evaluating agents or measuring latency; Claude Platform 101 is the stated prerequisite. The code is Python plus one GitHub Actions workflow. Not listed as prep for any exam, which makes it easy to miss and worth the hour anyway. A graded quiz issues a badge and there is no certificate.

**Introduction to Model Context Protocol.** Builds a server and a client in Python from nothing, which is the fastest way to make MCP concrete. Both Architect exams test MCP judgment (tool descriptions, error shapes, when a server is the right unit of reuse) and that judgment is difficult to fake without having built one.

**Model Context Protocol: Advanced Topics.** Sampling, notifications, file system access, and transports. Skip it for the Associate exam. Take it for Architect Professional, where integration and protocol selection carry the most weight.

**Introduction to agent skills.** Skills are instructions, not code, and this course draws that line clearly. The distinction between a Skill, a custom tool, and an MCP server is a repeated exam theme; this is where it clicks.

**Introduction to subagents.** Short and important. Subagents exist to delegate and to isolate context, and context isolation is the answer to several Architect Foundations reliability questions. Take it right after the MCP intro.

## Deployment platforms

**Claude with Amazon Bedrock.** Originally built as an accreditation for AWS, so it is more rigorous than a platform tour. Take it if your customers run on AWS, or for Architect Professional where deployment platform choice is part of solution design.

**Claude on Google Cloud.** The same ground on Vertex AI. Take whichever matches your work; take both only if you advise across clouds.

**Deploying Claude Enterprise with Confidence.** Not a platform course, despite sitting in this section. It is the five organization-wide decisions behind an Enterprise rollout: structure and identity, access, governance, spend, and visibility. No exam tests any of it. Take it if you are the person who will be asked how a deployment gets governed and paid for, and skip it if you are studying rather than rolling out. It issues a badge and no certificate.

## AI Fluency

**AI Fluency: Framework & Foundations.** The framework the whole family builds on: collaborating with AI effectively, efficiently, ethically, and safely. It reads as soft material and is not. The Associate exam's two heaviest domains, output evaluation and governance, are this framework applied under pressure.

**AI Capabilities and Limitations.** Where models fail and why. This is the intellectual backbone of every question that asks you to verify a claim, spot a hallucination, or decide something needs human review. If you take only one AI Fluency course before the Associate exam, take this one after the framework.

**AI Fluency for Builders.** The framework for people shipping AI features. Useful bridge material if you are moving from the Associate track toward Developer.

**AI Fluency for educators**, **for pK-12 Educators**, **for students**, **for nonprofits**, **for Small Businesses**, and **for Creative Work.** Six role-specific editions of the same framework. Take the one matching your context; they do not stack, and taking several adds repetition rather than depth.

**AI Fluency for pK-12 Train the Trainer.** Not another edition of the framework but a workshop kit for running sessions with colleagues, built with the American Federation of Teachers. Worth taking only if you are going to deliver the material to other people; if you just want the framework for yourself, take the pK-12 Educators edition instead. Nothing in it is examined, and it is one of two courses in the catalog that issue neither a certificate nor a badge.

**AI Fluency for Scientists (beta).** The framework applied to research work: getting help with sensitive data without exposing it, asking for answers you can check against the code, keeping assumptions and sources visible, and handing off a whole workflow then testing whether the result can be trusted. The last of those is the part worth taking even if you never go near a laboratory, because it is the same question the Associate exam asks about evaluating an output you did not produce yourself. Nothing in it is examined. Marked beta, and like the pK-12 Train the Trainer kit it issues neither a certificate nor a badge, so the only record of taking it is this page.

**Teaching AI Fluency.** For teaching and assessing the framework in instructor-led settings. Outside exam scope, valuable if you train others, and the clearest sign that you have genuinely absorbed the framework is being able to teach it.

**Building Effective Human Agent Teams (Beta).** Five lessons and a quiz on moving a team from single-player AI to multiplayer: how the work changes, how a multiplayer agent differs from a chatbot, the team norms that support one, and four principles for healthy human-agent teams. Written for the person leading the team rather than the one building the agent, which makes it the odd one out on this page. Nothing in it is examined. Take it if you are accountable for how a team adopts this rather than for what it ships. Marked Beta, and it issues a badge and no certificate.

## How I would sequence them

Everyone: Claude 101, then AI Fluency: Framework & Foundations, then AI Capabilities and Limitations.

Associate candidates stop there and add Claude Cowork plus the role-specific AI Fluency edition that matches their work.

Developer and Architect candidates continue: Building with the Claude API, Introduction to MCP, Claude Code 101, Claude Code in Action, agent skills, subagents. Architect Professional candidates add MCP Advanced Topics and the cloud course matching their platform.

Neither Deploying Claude Enterprise with Confidence nor Building Effective Human Agent Teams belongs in that order. Neither is exam preparation, and both are worth taking when the work calls for them rather than when a paper does.

The [prep paths on Partner Academy](learning-paths.md#certification-prep-courses) sequence these officially per exam; this is the order I would use if I were starting again.

---

Facts last verified against the official sources on 2026-12-09. These notes are the maintainer's own. Course facts come from the [official catalog](courses.md). [Repository index](../README.md)
