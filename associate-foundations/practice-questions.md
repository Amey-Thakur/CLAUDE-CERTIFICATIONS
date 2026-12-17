# Practice questions: Associate – Foundations

Fifty-five original practice questions written for this repository against the public [exam blueprint](README.md#skills-measured), in the official item style: scenario-based, one best answer, distractors that fail the stated constraint. They are unofficial practice aids, not items from the live exam, which is covered by a non-disclosure agreement. Coverage follows the domain weights. For unlimited practice, use [Practice with Claude](../guide/practice.md).

**1. Output Evaluation and Quality Control.** Claude summarizes a vendor contract for you and states that the termination clause requires 60 days' notice, citing section 14.2. You are about to send the summary to your legal team. What should you do first?

- A. Check section 14.2 of the contract and confirm the notice period before sending
- B. Send it, since Claude cited a specific section
- C. Ask Claude how confident it is and send if the confidence is high
- D. Rephrase the summary in more formal language, then send

<details><summary>Answer and rationale</summary>

**A.** Specific-looking citations can be fabricated, and material bound for legal review requires verification against the source document. A specific citation is not evidence of accuracy (B), self-reported confidence is not a reliability signal (C), and rewording does nothing about correctness (D).

</details>

**2. Output Evaluation and Quality Control.** You ask Claude to draft a competitive analysis, and the output presents market share figures for three competitors without sources. The figures look plausible. What is the appropriate handling?

- A. Include the figures, since plausibility is sufficient for internal documents
- B. Verify each figure against a market research source and keep only what checks out, with citations
- C. Delete the figures and note that no market data was available
- D. Ask Claude to regenerate until the numbers stabilize across runs

<details><summary>Answer and rationale</summary>

**B.** Unsourced quantitative claims are a classic hallucination surface; the professional move is verification against an authoritative source, keeping what survives. Plausibility is not accuracy (A), deleting everything discards genuinely verifiable material (C), and consistency across regenerations does not establish truth (D).

</details>

**3. Task Definition and Prompting.** You need Claude to produce a quarterly report from meeting notes, a spreadsheet summary, and last quarter's report. The first attempt misses the required structure and tone. What is the most effective next step?

- A. Retry the identical prompt, since outputs vary between runs
- B. Switch to the most capable model and resend the same prompt
- C. Rewrite the prompt to state the role, the required sections in order, the tone, and attach last quarter's report as a format example
- D. Break the work into forty single-sentence prompts

<details><summary>Answer and rationale</summary>

**C.** Structure, explicit constraints, and an example of the target format are the most effective fixes for a formatting and tone miss. Re-rolling (A) leaves the deficiency in place, a larger model does not learn unstated requirements (B), and over-fragmentation destroys coherence (D).

</details>

**4. Task Definition and Prompting.** A colleague's prompt asks Claude to "analyze our customer feedback and fix the problems." The output is generic. Which revision best applies task decomposition?

- A. Add "be specific and detailed" to the prompt
- B. Ask the same question three times and merge the answers
- C. Paste more feedback into the same prompt
- D. Ask first for a categorized list of complaint themes with counts, then for the top three by frequency, then for a proposed action per theme

<details><summary>Answer and rationale</summary>

**D.** Decomposition turns a vague compound request into a sequence of verifiable steps, each with a concrete output. Vague intensifiers (A) do not add structure, repetition (B) multiplies the vagueness, and more input without more structure (C) usually worsens focus.

</details>

**5. Capability, Model, and Context Selection.** Your team drafts hundreds of short, routine customer replies daily, and cost and speed matter more than nuance. Occasionally a complex escalation needs careful reasoning. What is the sound model strategy?

- A. Use the most capable model for everything to maximize quality
- B. Use the fastest, lowest-cost model for routine replies and switch to a more capable model for the complex escalations
- C. Use the fastest model for everything, including escalations
- D. Alternate models randomly to balance the load

<details><summary>Answer and rationale</summary>

**A** wastes cost and latency budget on routine work; **C** underserves exactly the cases that need depth; **D** matches nothing to anything. **B** aligns model choice with task requirements in both directions, which is the tested judgment.

</details>

**6. Workflow Design and Integration.** Your monthly close process involves collecting figures, drafting a variance commentary, and formatting a board pack. You want Claude to help durably, not just once. What is the strongest approach?

- A. Create a Project with the commentary conventions and prior packs as knowledge, plus instructions for the structure, and run each close inside it
- B. Paste everything into a fresh chat each month and ask for the pack
- C. Ask Claude to do the whole close autonomously, including pulling the figures
- D. Use Claude only for spellchecking the final pack

<details><summary>Answer and rationale</summary>

**A.** Durable, repeated workflows belong in a Project where instructions and knowledge persist and improve. Re-pasting monthly (B) rebuilds context by hand every time, full autonomy over financial figures without review (C) ignores appropriate-use judgment, and spellchecking (D) forfeits the actual value.

</details>

**7. Workflow Design and Integration.** A department head asks whether Claude could handle customer onboarding. Onboarding runs identity checks against an internal system, drafts a welcome pack, answers the customer's setup questions, and credits an opening balance. You are asked for a view before any work starts. What is the right first move?

- A. Say yes and start building immediately, since the drafting and the question-answering are clearly within reach already.
- B. Map the onboarding steps, identify which involve drafting, summarizing, or lookup that Claude does well, and which need human judgment or system access it does not have.
- C. Say no, since onboarding handles customer data and that puts the whole process outside what can reasonably be delegated.
- D. Forward the question to Anthropic support, who can advise on what the product is actually able to do here.

<details><summary>Answer and rationale</summary>

**B.** The Associate's core skill is translating a business ask into a realistic division of labor: where Claude adds value, where humans stay, and what the limits are. Unqualified yes (A) and unqualified no (C) both skip the analysis, and support (D) does not know your process.

</details>

**8. Configuration and Knowledge Management.** Your team's Project answers policy questions from an uploaded handbook. HR publishes a new handbook version. What must happen for the Project to stay trustworthy?

- A. Nothing; Claude will find the new version on its own
- B. Add the new handbook alongside the old one so both are available
- C. Replace the outdated handbook in the Project knowledge and spot-check answers against the new version
- D. Tell users to mention the new version in every prompt

<details><summary>Answer and rationale</summary>

**C.** Project knowledge is maintained, not self-updating; stale sources are a quality defect the configurer owns. Claude does not fetch your internal documents on its own (A), keeping both versions invites contradictory answers (B), and pushing the burden onto every user (D) is not maintenance.

</details>

**9. Responsible Use, Data Protection, and Governance.** You want Claude to analyze churn patterns in an export that includes customer names, emails, and account numbers. Company policy forbids sharing personal data with external tools. What is the correct action?

- A. Upload the file, since churn analysis is an internal purpose
- B. Upload it but instruct Claude to ignore the personal columns
- C. Abandon the analysis
- D. Remove or pseudonymize the identifying columns first, then upload and analyze

<details><summary>Answer and rationale</summary>

**D.** Make the task compliant, then do it: the identifiers are not needed for pattern analysis. Purpose does not override policy (A), an instruction to ignore data is not a control because the data still left the boundary (B), and abandoning the work (C) is unnecessary when anonymization enables it.

</details>

**10. Configuration and Knowledge Management.** A prompt that worked well for weeks now produces off-target answers after your team added many new documents to the Project. What is the best first diagnostic?

- A. Check whether the newly added knowledge is diluting or contradicting the sources the answers should draw from
- B. Rewrite the prompt from scratch
- C. Switch to a larger model
- D. Delete the Project and start over

<details><summary>Answer and rationale</summary>

**A.** The change that coincided with the regression is the first suspect: new knowledge can crowd out or conflict with the relevant sources. Rewriting the prompt (B), upgrading the model (C), or rebuilding everything (D) all treat symptoms before diagnosing the actual change.

</details>

**11. Output Evaluation and Quality Control.** Claude produces a competitor comparison table where one row is marked “data unavailable” and the rest are filled in. A colleague asks you to delete the empty row so the table looks complete. What is the right response?

- A. Delete the row, since an incomplete table undermines confidence
- B. Keep the row and its label, because the gap is itself a finding the reader needs
- C. Fill the row with a reasonable estimate and mark it as approximate
- D. Ask Claude to search harder until every row is populated

<details><summary>Answer and rationale</summary>

**B.** A declared gap is information: it tells the reader where the analysis is thin. Deleting it (A) hides a limitation, an unmarked estimate (C) manufactures data, and pressing the model to fill the cell (D) invites fabrication rather than retrieval.

</details>

**12. Output Evaluation and Quality Control.** Two runs of the same prompt give different figures for the same metric. Which conclusion is supported?

- A. The higher figure is more likely correct because the model found more evidence
- B. The figures should be averaged to reduce variance
- C. Neither figure is established, and the metric must be checked against the source
- D. The prompt is fine and the model needs a longer context window

<details><summary>Answer and rationale</summary>

**C.** Disagreement between runs shows the figure is not grounded in a reliable source, so neither is established. Preferring the larger number (A) is arbitrary, averaging (B) treats two unverified numbers as measurements, and context length (D) is unrelated to whether the figure is true.

</details>

**13. Output Evaluation and Quality Control.** You ask Claude to extract every payment term from a 40-page contract. The output lists four terms, cleanly formatted. What is the first check?

- A. Confirm the formatting is consistent across the four entries
- B. Ask Claude whether it found all of them
- C. Run it again at a higher temperature to surface more terms
- D. Read the contract's payment sections to confirm no term was omitted

<details><summary>Answer and rationale</summary>

**D.** Extraction fails by omission more often than by error, and a tidy output gives no signal about completeness. Formatting (A) is cosmetic, self-report (B) is not evidence, and temperature (C) changes phrasing rather than recall.

</details>

**14. Output Evaluation and Quality Control.** A summary you commissioned states a conclusion that contradicts your own reading of the source. What should you do?

- A. Locate the passage the conclusion rests on and compare it against both readings
- B. Defer to the summary, since the model read the whole document
- C. Defer to your reading and treat the summary as wrong
- D. Ask a colleague which of the two sounds more plausible

<details><summary>Answer and rationale</summary>

**A.** The disagreement is resolvable by returning to the passage in question, which settles it on evidence. Deferring either way (B, C) decides without checking, and canvassing opinion (D) substitutes plausibility for the source.

</details>

**15. Output Evaluation and Quality Control.** Claude produces a well-argued recommendation with no citations, on a topic where you have no expertise. What is the appropriate use of it?

- A. Adopt it, since the reasoning is internally consistent
- B. Treat it as a hypothesis to test against sources before acting
- C. Discard it, because unsourced output has no value
- D. Ask for citations and adopt whatever comes back

<details><summary>Answer and rationale</summary>

**B.** Unsourced reasoning is a starting point, useful for structuring an enquiry but not for deciding. Internal consistency is not accuracy (A), the reasoning may still be useful (C), and citations produced on demand need the same verification as the claim (D).

</details>

**16. Workflow Design and Integration.** A team wants Claude to draft weekly customer health summaries from support tickets, CRM notes, and usage data. Which design detail matters most for the output to stay useful over months?

- A. Choosing the largest available model
- B. Running the summary daily instead of weekly
- C. Defining what a health summary must contain and keeping that definition in one place the team maintains
- D. Letting each team member write their own prompt

<details><summary>Answer and rationale</summary>

**C.** A stable, maintained definition of the deliverable is what keeps output consistent as people and inputs change. Model size (A) does not fix an undefined task, higher frequency (B) multiplies an unclear output, and per-person prompts (D) guarantee drift.

</details>

**17. Workflow Design and Integration.** A monthly reporting process has four tasks left to assign. One drafts the narrative from agreed figures, one reformats last month's report into a new template, one extracts the top five variances from a spreadsheet export, and one decides which underperforming account goes to the executive team. Which is the weakest candidate for delegation to Claude?

- A. Drafting the narrative summary from figures that have already been agreed and will not change afterwards.
- B. Reformatting last month's report into the new template the team adopted at the start of this quarter.
- C. Extracting the top five variances from a spreadsheet export that is produced the same way every month.
- D. Deciding which underperforming account to escalate to the executive team in this month's review.

<details><summary>Answer and rationale</summary>

**D.** The escalation decision carries accountability and depends on relationships and context the model does not hold. Drafting (A), reformatting (B), and extraction (C) are all bounded tasks with checkable output.

</details>

**18. Workflow Design and Integration.** A process works well for one analyst and poorly for three others using the same prompt. What is the most likely cause?

- A. The prompt relies on context the first analyst supplies without noticing
- B. The other three need a more capable model
- C. The task is unsuitable for Claude
- D. The other three are using shorter inputs

<details><summary>Answer and rationale</summary>

**A.** One person succeeding with the same prompt usually means they are contributing unstated context, such as knowing which file to attach or what good looks like. A model change (B) does not supply missing context, the task clearly works (C), and input length (D) is a symptom rather than a cause.

</details>

**19. Workflow Design and Integration.** A workflow that drafts and issues customer credit notes is being automated. The team is deciding whether to keep its approval step. One view is that approval should always remain; another is that it should be dropped once the workflow has run cleanly for a month. When is it appropriate to keep a human approval step?

- A. Always, since any automated action carries risk that someone should be reviewing before it is allowed to take effect.
- B. When the action is hard to reverse or carries external consequences, which is where the check earns what it costs.
- C. Only while the workflow is new, after which the step can be removed once it has run long enough to prove itself.
- D. Never, since an approval step reintroduces exactly the delay that automating the workflow was meant to remove.

<details><summary>Answer and rationale</summary>

**B.** Approval earns its cost where a mistake is expensive or hard to undo. Blanket approval (A) and blanket removal (D) both ignore the specific risk, and a time-based rule (C) removes the check regardless of what the action does.

</details>

**20. Responsible Use, Data Protection, and Governance.** A colleague proposes pasting a customer list into a prompt to draft personalized outreach. What is the correct handling?

- A. Proceed, since the prompt is not stored anywhere permanent
- B. Ask Claude to keep the names confidential
- C. Remove or replace identifying details before drafting, and reattach them afterwards
- D. Proceed but delete the conversation afterwards

<details><summary>Answer and rationale</summary>

**C.** Working on anonymized data and reattaching identifiers afterwards achieves the task without exposing the personal data. Assumptions about storage (A) are not a control, an instruction to the model (B) is not a safeguard, and deleting afterwards (D) does not undo the disclosure.

</details>

**21. Responsible Use, Data Protection, and Governance.** A team adds a line to its system prompt telling the model never to quote a customer's account balance, and it holds throughout testing. A reviewer asks what happens when a customer's own message asks for the balance in an unusual way, and whether repeating the line would make it firmer. Which statement about instructing a model not to do something is accurate?

- A. An instruction in the prompt is an enforceable control, which is why it held throughout the team's testing.
- B. Instructions become enforceable once they are placed in a system prompt rather than in a user message.
- C. Instructions become enforceable if they are repeated several times at different points in the prompt.
- D. An instruction shapes behavior but does not guarantee it, so a control that must hold belongs outside the prompt.

<details><summary>Answer and rationale</summary>

**D.** Prompt instructions influence behavior and are not guarantees, so anything that must hold is enforced in the surrounding system. Placement (B) and repetition (C) change the strength of the steer, not its nature, and treating it as enforcement (A) is the error the question tests.

</details>

**22. Responsible Use, Data Protection, and Governance.** A regulated report drafted with Claude is about to be filed. What is the reviewer accountable for?

- A. The accuracy and compliance of the filed document, regardless of how it was drafted
- B. Confirming that Claude was used according to policy
- C. Confirming the prompt included the relevant regulations
- D. Recording which model version produced the draft

<details><summary>Answer and rationale</summary>

**A.** Accountability sits with the person who files, and the tool used does not transfer it. Policy compliance (B), prompt content (C), and version records (D) are all reasonable practices that do not replace responsibility for the document.

</details>

**23. Responsible Use, Data Protection, and Governance.** A team is settling a disclosure practice. The cases in front of them are an internal summary nobody will act on, a reference letter for a former colleague, an externally published report, and a draft produced under a policy that says nothing about AI at all. When is disclosing that AI assisted a piece of work most clearly warranted?

- A. Whenever any AI tool touched the work at any stage, since consistency is what makes a disclosure practice credible.
- B. When the audience's judgment of the work depends on how it was produced.
- C. Only when the output is published externally, since that is the setting where provenance can actually be checked.
- D. Only when a written policy requires it, since practice should follow what the organization has already agreed.

<details><summary>Answer and rationale</summary>

**B.** Disclosure matters where provenance would change how a reader weighs the work. A universal rule (A) makes the signal meaningless, and confining it to external publication (C) or written policy (D) misses internal cases where it genuinely matters.

</details>

**24. Task Definition and Prompting.** A prompt produces output that is accurate but consistently too long. What is the most reliable fix?

- A. Add “be concise” to the prompt
- B. Ask for a summary of the output afterwards
- C. State the limit in concrete terms, such as a word count or a number of bullet points
- D. Use a smaller model

<details><summary>Answer and rationale</summary>

**C.** Concrete limits are checkable and reproducible in a way that adjectives are not. “Be concise” (A) is interpreted differently each run, summarizing afterwards (B) adds a step and a second failure point, and a smaller model (D) trades accuracy for brevity.

</details>

**25. Task Definition and Prompting.** You need output in a specific structure every time so it can be pasted into a template. What is the most effective technique?

- A. Describing the structure in prose at the end of the prompt
- B. Asking for the output to be well organized
- C. Requesting the output twice and taking the better one
- D. Providing a filled example of the exact structure you want

<details><summary>Answer and rationale</summary>

**D.** An example specifies the target unambiguously and is the strongest available signal for format. Prose description (A) leaves room for interpretation, a vague request (B) leaves more, and generating twice (C) does not define the target at all.

</details>

**26. Task Definition and Prompting.** A long prompt with many rules produces output that follows some rules and ignores others. What should you try first?

- A. Separating the task into stages so each output is checked before the next
- B. Repeating the ignored rules in capitals
- C. Moving all the rules to the top of the prompt
- D. Adding a rule that says all rules must be followed

<details><summary>Answer and rationale</summary>

**A.** Splitting the work reduces how much must hold at once and gives a checkpoint between stages. Emphasis (B), ordering (C), and a meta-rule (D) all leave the same load in a single step.

</details>

**27. Task Definition and Prompting.** A prompt asks Claude to review a supplier contract. Successive versions have added the word thorough, attached three similar contracts for comparison, and asked for the output as a numbered list. The reviews still pass over the clauses the legal team cares about. Which detail most improves the prompt?

- A. Stating that the review should be thorough, so that nothing in the contract is passed over lightly.
- B. Stating what the review is for and what would count as a problem, so the model knows what it is looking for.
- C. Attaching several similar contracts for comparison, so the model can see what ordinary terms look like.
- D. Asking for the review as a numbered list, so that each finding is separated and can be worked through in turn.

<details><summary>Answer and rationale</summary>

**B.** Purpose and criteria tell the model what to look for, which is what a review depends on. Thoroughness (A) is unmeasurable, extra documents (C) add noise without criteria, and formatting (D) shapes presentation rather than substance.

</details>

**28. Capability, Model, and Context Selection.** A task involves reading a 200-page report once and answering a single question. Which consideration should lead the choice?

- A. The cheapest model available, since the task runs once
- B. Whether the model supports the fastest response time
- C. Whether the model can hold and reason over the whole document reliably
- D. Whether the task can be split across several small models

<details><summary>Answer and rationale</summary>

**C.** The binding constraint is reliable comprehension across a long document, which is what the choice must satisfy. Cost (A) and speed (B) matter only among models that can do the task, and splitting (D) risks losing the cross-document reasoning the question needs.

</details>

**29. Capability, Model, and Context Selection.** A team is choosing between working in a Claude Project and building an API integration. The work is a quarterly competitive review: a handful of analysts reading sources, trying angles, and revising as they learn, with the result going into a slide deck by hand afterwards. When does a Project make more sense than an integration?

- A. When the volume is high and predictable, so that the same work runs through at a steady and known rate.
- B. When the output must be inserted into another system automatically as soon as it has been produced.
- C. When the task must run on a schedule, without anyone being present to start it off each time.
- D. When the work is exploratory and done by people rather than systems.

<details><summary>Answer and rationale</summary>

**D.** Projects suit human, iterative work where the context is curated and reused by people. High volume (A), programmatic handoff (B), and scheduling (C) all describe system integration, which is what the API is for.

</details>

**30. Capability, Model, and Context Selection.** A team asks whether to move to a larger model because outputs are inconsistent. What should be established first?

- A. Whether the inconsistency comes from the prompt and the inputs rather than the model
- B. The cost difference between the two models
- C. Whether the larger model is available in their region
- D. How much faster the current model is

<details><summary>Answer and rationale</summary>

**A.** Inconsistency usually traces to an underspecified task or variable inputs, which a larger model does not fix. Cost (B), availability (C), and speed (D) are inputs to a decision that has not yet been shown to be the right one.

</details>

**31. Configuration and Knowledge Management.** A Project supports a recurring risk review. Candidates for its knowledge include today's specific question, the methodology every review follows, a preferred length for one particular report, and a document being looked at only this week. What belongs in the Project's knowledge rather than in an individual prompt?

- A. The specific question being asked today, so that the Project opens with the task already in view.
- B. Material that every conversation in the Project should be able to draw on.
- C. The preferred output length for one report, so that the formatting does not have to be restated each time.
- D. A one-off document being reviewed this week, so that it is available without attaching it again to each message.

<details><summary>Answer and rationale</summary>

**B.** Project knowledge holds what recurs, so each conversation starts from the same base. Today's question (A), a single formatting preference (C), and a one-off document (D) all belong in the prompt that needs them.

</details>

**32. Configuration and Knowledge Management.** A project's answers have grown vaguer as more documents were added. What is the likely cause?

- A. The model version changed
- B. The project has too few documents to ground answers
- C. The knowledge now holds overlapping or outdated material competing with the right sources
- D. The prompts have become too specific

<details><summary>Answer and rationale</summary>

**C.** Accumulated, unmaintained knowledge dilutes retrieval, and the symptom is exactly this drift toward vagueness. A version change (A) is unrelated to what was added, and both too few documents (B) and overly specific prompts (D) contradict the described trend.

</details>

**33. Configuration and Knowledge Management.** A Project's knowledge was curated six months ago from a policy site that has changed twice since. The answers it produces remain plausible and are occasionally wrong in ways nobody has yet noticed. The team is deciding on a maintenance practice. How should project knowledge be treated as the underlying material changes?

- A. It updates automatically from the source systems it was originally drawn from, so no maintenance is needed.
- B. It only needs review at the point when the answers it produces turn out to be visibly wrong.
- C. It should be rebuilt from scratch each quarter, so that nothing stale is able to survive for long.
- D. It must be maintained deliberately, because it does not update itself.

<details><summary>Answer and rationale</summary>

**D.** Project knowledge is a curated copy and stays as accurate as the person maintaining it. It does not sync (A), waiting for visible errors (B) means acting after the damage, and periodic rebuilds (C) are wasteful and still unscheduled against real change.

</details>

**34. Output Evaluation and Quality Control.** A workflow that has run reliably for months begins returning off-target output. What is the first diagnostic step?

- A. Establish what changed: the inputs, the configuration, or the knowledge
- B. Rewrite the prompt from scratch
- C. Switch to a different model
- D. Increase the amount of context supplied

<details><summary>Answer and rationale</summary>

**A.** A working system that degrades points to a change, and identifying it is faster and safer than rebuilding. Rewriting (B), switching models (C), and adding context (D) all alter the system before the cause is known.

</details>

**35. Workflow Design and Integration.** Output quality is acceptable but the process takes too long to be worth using. What should be examined first?

- A. Whether a faster model would meet the quality bar
- B. Whether the slow part is the model or the human steps around it
- C. Whether the prompt can be shortened
- D. Whether the task should be abandoned

<details><summary>Answer and rationale</summary>

**B.** Locating the actual delay comes before optimizing anything, and in practice the surrounding steps often dominate. Changing the model (A) or the prompt (C) assumes the model is the bottleneck, and abandoning (D) discards a process that already produces acceptable output.

</details>

**36. Responsible Use, Data Protection, and Governance.** A team wants to install a third-party Skill from outside your organization to reformat client deliverables. It would run against documents that include client names and commercial terms. How should this be classified?

- A. Appropriate, because reformatting is a low-risk clerical task
- B. Inappropriate, because no third-party Skill may touch client material
- C. Appropriate with safeguards, once what the Skill can access and send has been established and the material has been limited accordingly
- D. Appropriate, provided the team deletes the documents afterwards

<details><summary>Answer and rationale</summary>

**C.** The task itself is benign and the exposure is not, so the question is what the Skill can reach and where anything it reads can go, which is a thing to establish rather than assume. Once that is known the material can be scoped to match, which is what the middle classification exists for. Judging it on the task alone (A) ignores the data. A blanket prohibition (B) is a policy this scenario does not state and would rule out a usable control. Deleting afterwards (D) does not affect what was exposed in the meantime.

</details>

**37. Responsible Use, Data Protection, and Governance.** You need statistics from a spreadsheet of employee records. The analysis requires the file itself, since the calculation runs over the rows. The file includes names, salaries, and home addresses. What is the appropriate way to proceed?

- A. Upload the file as it is, since the analysis needs the real rows
- B. Describe the spreadsheet in the prompt and ask for the statistics
- C. Remove the columns the calculation does not use, then upload
- D. Upload it in a chat with memory turned off

<details><summary>Answer and rationale</summary>

**C.** What the calculation needs is the columns it operates on, and nothing obliges the rest to travel with them: salaries may be required where names and addresses are not, and dropping those reduces the exposure without changing the result. Uploading as-is (A) sends identifying detail the task never asked for. Describing the file (B) cannot produce statistics over rows the model has not got. Turning off memory (D) governs retention between conversations and not what is sent in this one.

</details>

**38. Responsible Use, Data Protection, and Governance.** Your policy requires that AI-assisted client advice be reviewed by a named person before it is sent. Reviewing a quarter's work, you find most advice was reviewed, and the unreviewed items all came from two people who say they did not know the requirement applied to drafts. What distinguishes the right corrective action here?

- A. Tighten the policy, since it evidently permits too much
- B. This is a training gap rather than a policy gap, so the fix is making the requirement known and checkable at the point of sending
- C. Remove the review requirement, since most work passed anyway
- D. Treat it as individual misconduct by the two people involved

<details><summary>Answer and rationale</summary>

**B.** The policy said the right thing and two people did not know it reached their drafts, which is a failure of communication rather than of drafting, and rewriting the text (A) does not reach anyone who had not read it. The distinction matters because the two call for different work: a policy gap is closed by changing the rule, a training gap by making the rule known where the decision is made. Dropping the requirement (C) treats a compliance rate as evidence the control is unnecessary. Misconduct (D) does not fit people acting on an understanding nobody corrected.

</details>

**39. Workflow Design and Integration.** A workflow drafts supplier letters and sends them automatically. Most are fine; a few each month are wrong in ways the recipient notices. The team wants to keep the automation. Where does a check belong?

- A. After sending, reviewing a sample each week
- B. Before sending, on the cases the workflow can identify as unusual, with the rest going straight out
- C. Before sending, on every letter
- D. In the prompt, instructing Claude to be careful with unusual cases

<details><summary>Answer and rationale</summary>

**B.** The value of the automation is that routine work does not wait for a person, and the risk sits in the minority of cases that differ. Routing only those for review keeps the speed and puts attention where the errors are. A weekly sample (A) finds mistakes after the recipient has them. Reviewing everything (C) removes the benefit the team wants to keep. An instruction (D) asks the model to police the failure it is having.

</details>

**40. Workflow Design and Integration.** A manager claims a new Claude-assisted process saves the team a day a week. Nobody measured the old process. What should be done before the claim is repeated?

- A. Survey the team on how much time they feel they save
- B. Establish what the task actually took and what it takes now, on comparable work, before stating a saving
- C. Count the number of Claude requests the team makes
- D. Compare the output quality before and after

<details><summary>Answer and rationale</summary>

**B.** A saving is a difference, and without a measured starting point there is no difference to report, only an impression. Measuring comparable work on both sides is what turns the claim into something that survives a question from finance. A survey (A) records impressions, which are systematically generous about new tools. Request volume (C) measures usage. Quality (D) matters and is a different claim.

</details>

**41. Workflow Design and Integration.** The documents feeding a workflow arrive from six teams in six formats, and the step that reads them fails unpredictably. What is the most effective place to intervene?

- A. Make the prompt more tolerant of variation
- B. Normalize the input to a known shape before the model sees it, and reject what cannot be normalized
- C. Retry the step when it fails
- D. Use a more capable model for that step

<details><summary>Answer and rationale</summary>

**B.** The instability comes from the inputs, so the cheapest reliable fix is upstream: convert to one shape and fail loudly on what does not convert, so the failure is visible and attributable instead of random. A more tolerant prompt (A) absorbs some variation and hides the rest as quiet errors. A retry (C) repeats the same input. A better model (D) raises the cost of coping with a problem that should not reach it.

</details>

**42. Responsible Use, Data Protection, and Governance.** Your team keeps every Claude-assisted draft and the prompt behind it, indefinitely, "in case we need it". What should the governance position be?

- A. Keep everything, since storage is cheap
- B. Retain for a defined period tied to why the record is needed, then dispose of it, and say so in the policy
- C. Keep only the final approved output
- D. Keep prompts but not outputs

<details><summary>Answer and rationale</summary>

**B.** Retention is a decision that has to be justified by a purpose and bounded by it, because material kept without a reason is material to be disclosed, breached or misread later. Keeping everything (A) treats a liability as free. Keeping only the final output (C) loses the provenance that review depends on. Keeping prompts alone (D) retains the customer data in the input and discards the record of what was produced from it.

</details>

**43. Responsible Use, Data Protection, and Governance.** A Claude-assisted analysis contains a material error and is acted on. Leadership asks who is accountable. What is the correct answer in a well-governed process?

- A. The tool, since the error originated in the model
- B. The named person who reviewed and approved the output for use
- C. The team that wrote the prompt
- D. Nobody, because the process was followed

<details><summary>Answer and rationale</summary>

**B.** Accountability attaches to the human decision to rely on the work, which is why review must be by a named person rather than a step. Blaming the tool (A) is not available to an organization that chose to use it. The prompt authors (C) built the instrument. "The process was followed" (D) describes a process that permits an unaccountable output, which is the finding rather than the defense.

</details>

**44. Task Definition and Prompting.** You need output in an unusual format and your careful description of it keeps producing near misses. What usually works better?

- A. Describing the format in more detail
- B. Showing a short, complete example of the output you want
- C. Asking the model to confirm it understands the format first
- D. Breaking the format description into numbered rules

<details><summary>Answer and rationale</summary>

**B.** An example settles in one glance the things prose keeps leaving ambiguous: spacing, ordering, how an empty field looks, how far a heading nests. More description (A) and more rules (D) add length to a specification the model is already interpreting slightly differently. Asking for confirmation (C) produces agreement rather than compliance.

</details>

**45. Task Definition and Prompting.** A prompt asks Claude to summarize a report and, in the same instruction, to identify commercial risks in it. The summaries are good and the risks are thin. What should you try?

- A. Emphasize the risk instruction
- B. Split it into two prompts, each with one job, and combine the results
- C. Ask for the risks first and the summary second
- D. Provide more context about the business

<details><summary>Answer and rationale</summary>

**B.** Two tasks of different kinds in one request compete, and the one that is easier to satisfy tends to win. Separating them gives each the whole of the model's attention and makes each independently checkable. Emphasis (A) shifts the balance without removing the competition. Reordering (C) may help slightly and leaves the structure intact. More context (D) helps a model that lacks information, not one that is dividing effort.

</details>

**46. Task Definition and Prompting.** A prompt extracts five fields from supplier documents. When a document genuinely lacks a field, the output contains a plausible value. What belongs in the prompt?

- A. A warning not to make things up
- B. An explicit instruction for the missing case, naming what to output when a field is absent
- C. A request to flag low confidence
- D. A larger model

<details><summary>Answer and rationale</summary>

**B.** The prompt as written asks for five fields and does not say what a missing one looks like, so the model supplies something that fits. Defining the absent case, and the exact token to use for it, makes "not present" a valid answer rather than a failure to comply. A warning (A) is general where the problem is specific. A confidence flag (C) adds a signal that still accompanies an invented value. A larger model (D) invents more convincingly.

</details>

**47. Capability, Model, and Context Selection.** You need an answer about one clause in a 300-page contract, and you have the file. What is the better approach?

- A. Paste the whole contract into the prompt
- B. Locate the relevant sections and provide those, with enough surrounding text to keep them meaningful
- C. Summarize the contract first, then ask about the clause
- D. Ask the question without the document

<details><summary>Answer and rationale</summary>

**B.** A focused question is answered best by focused evidence: the relevant passages plus their context fit comfortably, cost little, and leave no room for the model to be distracted by 299 irrelevant pages. The whole document (A) works and spends heavily on every unrelated question. Summarizing first (C) answers from a summary that was never built to preserve this clause. Asking without it (D) invites a general answer about contracts of this kind.

</details>

**48. Capability, Model, and Context Selection.** Four colleagues each maintain their own version of the same instructions for a recurring task, and the outputs differ noticeably between them. What is the appropriate fix?

- A. Ask everyone to use the best-performing version
- B. Keep one shared, versioned set of instructions that the task always uses, and change it in one place
- C. Train everyone on prompt writing
- D. Have each person review the others' prompts

<details><summary>Answer and rationale</summary>

**B.** Divergent outputs from the same nominal task are a configuration problem, and the fix is a single definition the work actually draws on, so an improvement reaches everyone and a regression is found once. Adopting the best version today (A) leaves four copies that drift again by next quarter. Training (C) raises the floor without unifying anything. Peer review (D) is four people maintaining four prompts more carefully.

</details>

**49. Capability, Model, and Context Selection.** A task asks Claude to work through a multi-step comparison before answering, and accuracy matters more than speed. Another asks it to reformat a list. What distinguishes how you should approach them?

- A. Both should be given as much reasoning room as possible
- B. The comparison benefits from room to reason; the reformatting does not, and giving it the same treatment buys nothing but time and cost
- C. Both should be kept as short as possible
- D. The reformatting should use the more capable model to avoid mistakes

<details><summary>Answer and rationale</summary>

**B.** Deliberation pays where there are steps that can go wrong and intermediate conclusions to get right. A mechanical transformation has neither, so additional reasoning adds latency and expense without changing the answer. Treating both generously (A) or both minimally (C) applies one setting to two different problems. Reaching for more capability on the reformatting (D) is the same mistake in a different currency.

</details>

**50. Output Evaluation and Quality Control.** A support team sends Claude-assisted replies to customers. One recent reply stated a warranty period that was wrong, read perfectly well, and was sent after a quick check of its tone. The team wants a practice that would have caught it before it went out. Which best reduces the risk of sharing an inaccurate output with a customer?

- A. Reading the output for tone before sending, so that anything reading oddly is caught and looked at a second time.
- B. Sending it with a note that AI assisted in the drafting, so the customer knows what weight to give it.
- C. Verifying the claims that would cause harm if wrong, then having a second person review anything customer-facing.
- D. Using the largest available model, which is wrong less often on factual questions of the kind customers ask.

<details><summary>Answer and rationale</summary>

**C.** Verification of consequential claims plus human review for customer-facing material. Model size is not a control.

</details>

**51. Configuration and Knowledge Management.** Your prompt worked well last month and now returns weaker results after your team added twelve documents to the Project's knowledge. What is the first thing to investigate?

- A. Whether the new documents are diluting or contradicting the sources the answers should use
- B. Whether the model changed
- C. Whether colleagues are using different browsers
- D. Whether the prompt should be longer

<details><summary>Answer and rationale</summary>

**A.** Diagnose the change that coincided with the regression before rewriting anything.

</details>

**52. Output Evaluation and Quality Control.** A user reports that Claude gave a wrong answer, but you cannot reproduce it. What is the most useful next step?

- A. Assume the user made an error
- B. Obtain the exact prompt, inputs, and configuration they used
- C. Increase the model size for everyone
- D. Add a warning to the interface

<details><summary>Answer and rationale</summary>

**B.** Reproduction depends on the exact conditions, and gathering them is the only way to diagnose. Dismissing the report (A) discards the signal, and a model change (C) or a warning (D) acts before the cause is known.

</details>

**53. Capability, Model, and Context Selection.** Output quality varies between runs of an identical prompt on identical input. What does this indicate?

- A. The system is broken
- B. The temperature must be zero for all tasks
- C. Some variation is expected, and the task needs constraints tight enough that the variation does not matter
- D. The input must be shortened

<details><summary>Answer and rationale</summary>

**C.** Generation is not deterministic, so the design must tolerate variation within acceptable bounds. Treating it as breakage (A) misreads normal behavior, a universal temperature rule (B) is too blunt, and input length (D) is unrelated.

</details>

**54. Output Evaluation and Quality Control.** Someone reports that Claude is wrong about a fact that it stated correctly last week. What is the most useful first question?

- A. Which model did you use
- B. How long was the conversation
- C. What exactly did you ask, and what did it reply
- D. Have you tried again

<details><summary>Answer and rationale</summary>

**C.** The exact exchange is what makes the claim examinable. Model (A), length (B), and retrying (D) may matter later but none of them establishes what happened.

</details>

**55. Configuration and Knowledge Management.** A previously reliable prompt now returns shorter answers than before. What is worth checking first?

- A. Whether the model is deprecated
- B. Whether the input or the instructions changed, including anything added to the project
- C. Whether the network is slow
- D. Whether the account has hit a limit

<details><summary>Answer and rationale</summary>

**B.** A behavioral change points to a change in inputs or configuration. Deprecation (A), network (C), and limits (D) produce errors rather than shorter answers.

</details>

---

These questions are the maintainer's original work for self-assessment. [Study guide](README.md) · [Study notes](notes.md) · [Mock exam](mock-exam-1.md) · [Repository index](../README.md)
