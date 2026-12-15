# **Agentic AI Hackathon 2.0: Official Problem Statement**

## **Overview**

Build an agent that remembers. Every team must give its agent persistent, graph-based memory with **Cognee** and build the project with a coding agent tracked by **Entire**, so you can show what your agent learned and how your team's decisions shaped the project.

**Event:** Tuesday, December 15, 2026 · 9:30 AM – 7:00 PM PST

**Location:** AWS Builder Loft, 525 Market St, 2nd Floor, San Francisco, CA

**Theme:** Agents With Memory, Powered by Cognee and Entire

### **Problem Statement**

**Build an agent that remembers.** Pick one task that gets easier when your agent remembers something from last time. Give it two small sources of information and use Cognee to recall what it needs. In your demo, start a fresh conversation and show one answer or action that depends on what the agent learned earlier.

**Build with Entire.** As you build, Entire links your coding-agent sessions to your commits. Pick one decision your team made and open its checkpoint. Show us what you tried, what you learned, and how that changed the project. For a stretch goal, give that checkpoint to your app so it can answer a question about its own development.

## **Core Challenge**

Design and build an agentic application where Cognee is the memory layer and Entire links your coding-agent sessions to your commits as you build.

**Cognee: the agent's memory**

* **Knowledge graph memory:** Ingest data in any format (text, PDFs, docs, chat logs, code, tickets) and let Cognee build a knowledge graph plus vector index from it, so your agent can find information by meaning and by relationship.  
* **Four core operations:** `remember` (store and build the graph), `recall` (query memory, auto-routed to the best search strategy), `improve` (refine memory from feedback) and `forget` (remove data).  
* **Session \+ long-term memory:** Use `session_id` for fast per-conversation memory that syncs into the permanent graph in the background, so the agent remembers across restarts.  
* **Cognee MCP server:** Expose memory as MCP tools so any MCP client (Claude, Cursor, OpenAI Agents SDK, LangGraph, custom) can read and write it at runtime.  
* **Ontology grounding and isolation:** Ground the graph in your domain's ontology and keep users or tenants separated.

**Build with Entire**

* **Linked checkpoints:** When you commit work your coding agent did in a tracked session, Entire creates a checkpoint linked to that commit.  
* **Clean history:** Entire never adds commits to your branch. Checkpoints live as Git refs under `refs/entire/checkpoints/` and are pushed with your code.  
* **Explain, search, resume:** `entire checkpoint explain <id>` shows the scoped prompts and files behind a checkpoint; add `--full` to read the full parsed transcript. `entire search "<query>" --compact` finds matching records and snippets, and `entire session resume` picks up where a session stopped.  
* **Trails and review agents:** On a Trail with the relevant project review agents configured, those agents score the change for risk, drift and security and raise findings you can act on.  
* **Works with the agent you already use:** Claude Code, Codex, Cursor, Copilot CLI, OpenCode, Gemini CLI, Factory AI Droid and more.

## **Mandatory Requirements**

Every submission must meet all five to qualify for judging.

1. **Two small sources in Cognee:** Load at least two distinct sources of information into Cognee, such as an incident note and a support ticket, or a design doc and a chat log. Keep them small and use sample data.  
2. **Runtime recall:** Your agent must call Cognee (`recall`/`search`, the SDK, the API server or the Cognee MCP server) while it runs. Answers pre-computed once and hard-coded into the app do not count.  
3. **Memory across a fresh start:** In your demo, start a fresh conversation (or restart the app) and show one answer or action that depends on what the agent learned earlier. Memory that only lives in the current context window does not count.  
4. **Built with Entire, with one decision checkpoint:** Get your repo onto Entire and run `entire enable` before your first coding-agent change; a template repo with an existing commit is fine. Push your checkpoints with your code. In your demo, pick one decision your team made, open its checkpoint, and show what you tried, what you learned, and how that changed the project.  
5. **Load-bearing integration:** Memory must be central to the product. If your app works the same with Cognee removed, it will be disqualified.

## **Bonus Criteria (Extra Points)**

* **Your app explains its own development (stretch goal):** Give your decision checkpoint to your app, as its `entire checkpoint explain` excerpt plus the checkpoint ID loaded into Cognee, so it can answer a question about how it was built.  
* **Memory that learns:** Use `improve` or a feedback loop so the graph gets better from user corrections, ratings or outcomes during the demo.  
* **Cognee MCP server:** Your agent reads and writes memory through the Cognee MCP server rather than only the Python SDK.  
* **Ontology grounding:** You supply a domain ontology so the graph uses your business's real entities and relations instead of generic ones.  
* **Multi-agent shared memory:** Two or more agents read and write the same Cognee graph, with user or tenant isolation where it matters.  
* **Agent actions, not just answers:** Your agent takes real actions (creates a ticket, opens a PR, sends a message, updates a record) based on what it recalls.  
* **Entire Trails and review agents:** Open a Trail on your repo with the relevant project review agents configured, and act on at least one finding.  
* **Visible memory:** Your UI shows the knowledge graph or the memory behind an answer, so users can see why the agent said what it said.  
* **Secure the App**: Use Snyk (see information below) to scan your agent’s repository for Security Vulnerabilities, and fix those to score more points.

## **Problem Tracks**

Pick one track. Every track uses the same mandatory stack; the table shows where Cognee and Entire carry the most weight in each.

| Track | The bottleneck | What to build with Cognee | How Entire fits |
| ----- | ----- | ----- | ----- |
| 1\. Codebase Brain | Engineers lose hours asking "why is this code like this?" and digging through old PRs and Slack. | A graph of the repo, PRs, design docs and decisions. The agent answers why-questions with sources. | Ingest Entire checkpoints so the agent knows the prompts and reasoning behind each commit. |
| 2\. Persistent Personal Agent | Assistants forget your preferences, projects and past requests every session. | Session plus long-term memory per user. The agent learns preferences and improves from feedback. | Build with Entire; show how memory features were developed and iterated through checkpoints. |
| 3\. Multi-Agent Teams With Shared Memory | Multiple agents duplicate work and contradict each other because they share no context. | One Cognee graph several agents read and write, with isolation per user or tenant. | Each agent's coding session is tracked; use `entire session resume` to hand work between agents and people. |
| 4\. AI Code Review and Governance | Reviewers can't see why AI-written code was written, so risky changes slip through. | A graph of past incidents, review comments, standards and decisions the reviewer agent checks against. | Use `entire checkpoint explain`, Trails and review agents as the input the reviewer reasons over. |
| 5\. Company Brain | Answers are scattered across docs, tickets, chats and wikis, and new hires ask the same questions. | An ontology-grounded graph across at least two internal sources. The agent answers and takes actions. | Build with Entire; bonus if the brain also learns from the team's own coding sessions. |
| 6\. Developer Onboarding Copilot | New developers take weeks to ramp on a codebase and its unwritten rules. | A graph of code, docs and past sessions. The agent builds a personalised ramp-up path and remembers progress. | Past Entire sessions show newcomers how senior engineers actually work in this repo. |
| 7\. Open Innovation | Any workflow where an agent fails because it forgets context. | Cognee as the long-term memory for your own original agent. | Build with Entire; the more your product uses its session data, the better. |

## **Project Ideas by Track**

These are starting points. Teams may take an idea as written, remix it, or bring their own.

**Track 1: Codebase Brain**

* **WhyBot:** A Slack or CLI bot that answers "why does this function retry three times?" by recalling the Entire checkpoint, the prompt that produced it and the linked design doc.  
* **Decision Ledger:** Automatically extracts architecture decisions from Entire sessions and PRs into a Cognee graph, then warns when a new change contradicts an earlier decision.  
* **Dead-End Detector:** Before a developer starts a task, the agent recalls approaches already tried and abandoned in past sessions.

**Track 2: Persistent Personal Agent**

* **Chief of Staff Agent:** Remembers your projects, people and commitments across email and meeting notes, and drafts follow-ups that reference past context.  
* **Research Companion:** Reads papers and articles with you over weeks, links concepts across them in a graph, and recalls what you concluded last time.  
* **Learning Tutor:** Remembers what a student already knows and where they struggled, and uses `improve` to adapt explanations from feedback.

**Track 3: Multi-Agent Teams With Shared Memory**

* **Agent Standup:** A planner, coder and tester agent share one Cognee graph of tasks, findings and blockers, and post a daily standup from it.  
* **Support Swarm:** Triage, research and reply agents share memory of each customer, so no agent asks a question another already answered.  
* **Hand-off Desk:** A human starts a task in a coding agent, the agent stops, and another agent resumes it using `entire session resume` plus Cognee context.

**Track 4: AI Code Review and Governance**

* **Context-Aware Reviewer:** Reads `entire checkpoint explain` for each PR, compares the agent's stated intent with the diff, and flags mismatches.  
* **Incident Memory Guard:** Remembers past outages and their root causes, and blocks or flags PRs that reintroduce the same pattern.  
* **Policy Copilot:** Grounds team coding standards in an ontology and explains each review finding with the rule and precedent behind it.

Teams in this track get a prepared repo with a working Trail, the relevant project review agents configured, and one sample finding to start from.

**Track 5: Company Brain**

* **Ops Knowledge Agent:** Connects runbooks, tickets and incident chats into a graph and answers on-call questions with linked sources.  
* **Sales Memory:** Remembers every customer conversation, objection and commitment, and preps reps before calls.  
* **Policy Navigator:** Turns HR, legal or compliance docs into a graph and answers questions with the exact clause and related policies.

**Track 6: Developer Onboarding Copilot**

* **Ramp Plan Generator:** Builds a first-week plan from the repo graph and the newcomer's background, and tracks progress across sessions.  
* **Replay a Senior:** Lets a new hire replay how a senior engineer solved a real task, step by step, from Entire checkpoints.  
* **Ask-the-Repo Mentor:** Answers onboarding questions and remembers which ones each person already asked.

**Track 7: Open Innovation**

* Any agent where memory is the difference between a demo and a product: healthcare admin, legal research, event operations, recruiting, personal finance tracking, education and more.

## **How to Use Cognee**

Cognee is an open-source AI memory platform: it turns your data into a knowledge graph plus vector index that your agent can recall from across sessions. Docs: [docs.cognee.ai](https://docs.cognee.ai) · Code: [github.com/topoteretes/cognee](https://github.com/topoteretes/cognee)

**Success check:** load your two sample files, quit, rerun only the ask step, and get an answer grounded in that sample data. That restart is exactly what judges will look for.

**1\. Set up a Python environment**

```sh
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install cognee
```

**2\. Check the install (no API key needed)**

```sh
cognee-cli demo
```

This runs against a bundled graph, so you can confirm Cognee works before you configure a provider.

**3\. Configure one provider (OpenAI)**

Create a `.env` file in your project root:

```sh
LLM_PROVIDER="openai"
LLM_API_KEY="sk-..."
```

Other providers are supported; see the LLM provider docs on [docs.cognee.ai](https://docs.cognee.ai). Never commit `.env` to your public repo.

**4\. One script, two commands: load and ask**

Save as `memory_app.py`. It loads every file in `data/` (the starter repo's incident note and support ticket):

```py
import asyncio
import pathlib
import sys

import cognee

DATASET = "starter"


async def load():
    for path in sorted(pathlib.Path("data").glob("*")):
        text = path.read_text()
        await cognee.remember(f"Source: {path.name}\n\n{text}", dataset_name=DATASET)
        print(f"Loaded {path.name}")
    print("Done. You can quit now; memory is stored on disk.")


async def ask(question):
    results = await cognee.recall(question)
    for result in results:
        print(result)


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "load":
        asyncio.run(load())
    elif command == "ask":
        asyncio.run(ask(" ".join(sys.argv[2:])))
    else:
        print('Usage: python memory_app.py load | ask "your question"')
```

**5\. Prove the restart**

```sh
python memory_app.py load
# quit, open a new terminal, activate the venv again, then:
python memory_app.py ask "What caused the incident and which ticket is related?"
```

The answer should name details that appear only in your sample files. If it does, your agent has memory that survives a fresh start; build your product on top of that.

**Going further:** `cognee-cli -ui` opens a local UI to explore the graph. The Cognee MCP server (`docker run -e TRANSPORT_MODE=http --env-file ./.env -p 8000:8000 --rm -it cognee/cognee-mcp:main`) exposes memory to any MCP client. Use `improve` to refine memory from feedback and `forget` to remove data.

**Tips for the sprint**

* Keep one dataset per memory domain (for example `docs`, `tickets`, `checkpoints`) so you can show which source an answer came from.  
* Get the success check passing in the first hour, before you build any UI.  
* Show the graph or the source behind an answer in your demo.

## **How to Build with Entire**

Entire links your coding-agent sessions to your commits, so your team can show how its decisions were made. Get the current installer from [entire.com](https://entire.com/); installation and mirroring instructions are in the Entire docs. 

- Discord: [https\://discord.gg/TCARa2vMv](https://discord.gg/TCARa2vMv)   
- Lizzie (please take swag at the table in the back corner): [https\://www\.linkedin.com/in/elsiegle/](https://www.linkedin.com/in/elsiegle/) \+ [https\://www\.x.com/lizziepika](https://www.x.com/lizziepika) \+ [lizzie@entire.io](mailto:lizzie@entire.io)  
- Entire Graph: [https\://github.com/entireio/entire-graph](https://github.com/entireio/entire-graph)   
- Entire events: [https\://luma.com/entire](https://luma.com/entire)   
- If you need more credits, DM or email me\! 

**1\. Start from the starter repo (the Cognee one, or just make your own repo on Entire or mirror one from GitHub)**

Organizers provide a public GitHub starter repo with a README and two tiny sample files in `data/`: a short incident note and a support ticket. Use it as a template for your team's own public repo. It already has a commit, which is fine: what matters is enabling Entire before your first coding-agent change.

**2\. Connect your repo to Entire**

The repository owner does this once per team:

1. Install the **Entire GitHub App** for your repo.  
2. Run `entire login`.  
3. Run `entire repo mirror add` to mirror the GitHub repo on Entire.  
4. Clone it through Entire: `entire repo clone gh/<owner>/<repo>`.  
5. Inside the clone, run `entire enable` and select your coding agent.  
6. Run `entire status` to confirm the session is tracked.

Teammates clone with the same `entire repo clone` command and run `entire enable` in their own clone.

**3\. Make one checkpoint in the first 15 minutes**

1. Ask your coding agent to make a small change using the sample files, for example a script that prints the incident note's title.  
2. Commit the change.  
3. Run `entire checkpoint list` and find the new checkpoint.  
4. Inspect it with `entire checkpoint explain <id>`; add `--full` to read the full parsed transcript.  
5. Push, then have a teammate open the pushed checkpoint on Entire.

If any step fails, flag a mentor right away; this check runs during the kickoff walkthrough so access problems surface while mentors are in the room.

**4\. Mind what you publish**

Your submission repo is public, and checkpoints include prompts and transcripts. Use sample data only, and inspect what each session captured (`entire checkpoint explain <id> --full`) before you push.

**Commands you will use today**

| Command | What it does |
| ----- | ----- |
| `entire status` | Shows current sessions and where checkpoints will upload |
| `entire checkpoint list` | Lists checkpoints on this branch |
| `entire checkpoint explain <id>` | Shows the scoped prompts and files behind a checkpoint (`--full` for the full parsed transcript) |
| `entire search "<query>" --compact` | Finds matching records and snippets, handy for locating a checkpoint ID |
| `entire session resume <branch>` | Restores a branch's sessions in your coding agent |
| `entire trail create` / `entire trail show` | Opens a Trail for a change and shows findings from its configured review agents |

**Tips for the sprint**

* Commit small and often: each commit of tracked agent work gets its own linked checkpoint.  
* When your team makes a real decision (an approach dropped, a design changed), note the checkpoint ID. That is your demo story.  
* Two teammates can run separate agent sessions in separate Git worktrees without conflicts.

## **How Cognee and Entire Work Together**

The stretch goal closes the loop: one real checkpoint from your build becomes a second identifiable source in your agent's memory, next to the incident note.

1. **Pick one known checkpoint.** Choose the checkpoint behind the decision you will demo. If you need to find its ID, `entire search "<query>" --compact` returns matching records and snippets, or use `entire checkpoint list`.  
2. **Inspect its explanation.** Run `entire checkpoint explain <id>` (add `--full` for the full parsed transcript) and read what it shows.  
3. **Save the relevant excerpt with its ID.** Copy the part that explains the decision into a file in `data/`, starting with the checkpoint ID so the source is traceable.  
4. **Load it alongside the incident note.** Rerun the Cognee load step so the excerpt sits in memory with your other sample data.  
5. **Ask about your own development.** Restart and run the ask step with a question only that checkpoint can answer.

```sh
entire checkpoint explain <id>
# copy the relevant excerpt into data/checkpoint_<id>.md, with the ID on the first line
python memory_app.py load
# fresh terminal:
python memory_app.py ask "Why did we change how retries work, and which checkpoint shows it?"
```

For a WhyBot-style project, this gives the agent two identifiable sources (the incident note and the checkpoint excerpt) and an answer your team can check against the checkpoint itself.

## **How to Use Snyk**

**1\. Sign up for a free account**

Sign up for a free Snyk account at [tinyurl.com/snykhackathon](https://tinyurl.com/snykhackathon). For best results, sign up using your GitHub account.

**2\. Enable Snyk Code (SAST)**

Log in to Snyk, navigate to Settings, and enable **Snyk Code (SAST)** to scan your source code for security vulnerabilities.

![][image1]![][image2]

**3\. Identify and fix security vulnerabilities (code and open source)**

Use either the Snyk CLI or the Snyk integration with an agentic tool (recommended) to scan and fix issues across open-source dependencies (SCA) and custom code (SAST):

* **Using Snyk MCP Integration with Agentic code tools:** Follow the instructions on [https\://docs.snyk.io/agent-security/agentic-security-with-snyk-studio/quickstart-guides](https://docs.snyk.io/agent-security/agentic-security-with-snyk-studio/quickstart-guides) to connect the Snyk MCP server to your Agentic tool (Claude Code, Codex, Cursor, etc) to automatically inspect your code for security issues, and propose security fixes directly.

**Note**: Once the integration is done, you can write a prompt on your agentic tool saying for example, "Scan for security vulnerabilities on my code and 3rd party libraries using Snyk, and use the context returned by Snyk to fix those vulnerabilities"

## **Judging Criteria**

Judges score each project on five weighted criteria; projects where memory feels bolted on will be scored down.

| Criterion | Weight | What judges look for |
| ----- | ----- | ----- |
| Depth of Cognee integration | 25% | Graph memory that is load-bearing, recalled at runtime and persistent across sessions |
| Technical execution | 25% | A working demo, clean architecture, sensible error handling |
| Real-world impact | 20% | A real bottleneck solved, with a clear user and measurable time saved |
| Use of Entire | 15% | A clear decision story from a real checkpoint: what you tried, what you learned, what changed; extra credit for giving that checkpoint to your app or using a Trail |
| Demo and storytelling | 10% | A clear before-and-after, visible memory, a tight live demo |
| Security | 5% | Code is free of security vulnerabilities. Judges can use [https\://github.com/javiergarza-snyk/app-security-score](https://github.com/javiergarza-snyk/app-security-score) to get a security score on a GitHub repo   |

## **Schedule and Submission**

Submissions close at 4:30 PM PST; the Top 5 demo live from 6:00 PM.

| Time (PST) | What happens |
| ----- | ----- |
| 9:30 AM | Check-in and breakfast (physical government photo ID required) |
| 10:00 AM | Kickoff, problem statement walkthrough, Cognee and Entire talks, and a live first-checkpoint check with every team |
| 10:30 AM | Hacking begins |
| 1:00 PM | Lunch and mentor office hours |
| 4:30 PM | Submission deadline |
| 4:45 PM | Judging rounds at team tables |
| 6:00 PM | Top 5 finalist demos on stage |
| 6:45 PM | Winners announced and networking |
| 7:00 PM | Event ends |

**Pre-hack setup checklist**

* ☐ Set up a Python virtual environment, install Cognee, and run `cognee-cli demo`.  
* ☐ Add one provider configuration to `.env` and pass the Cognee success check (load, quit, ask).  
* ☐ Install the Entire CLI from [entire.com](https://entire.com/) and run `entire login`.  
* ☐ Install and sign in to a supported coding agent (Claude Code, Codex, Cursor, Copilot CLI, OpenCode or similar).  
* ☐ Create your team repo from the Cognee starter repo, install the Entire GitHub App, mirror it, clone it with `entire repo clone`, and run `entire enable` before your first coding-agent change.  
* ☐ Make, push and open one checkpoint in the first 15 minutes of hacking.

**What to submit (by 4:30 PM PST)**

* **Working prototype:** A live URL or a local demo ready to present on stage.  
* **Source code:** A public GitHub repo mirrored on Entire OR a native Entire repo with checkpoints pushed. Sample data only.  
* **Project summary:** The problem solved, the track, your data sources and Cognee datasets, how the agent uses memory at runtime, how you used Entire, and any bonus criteria implemented.  
* **Checkpoint highlight:** The ID of the decision checkpoint from your demo, so judges can run `entire checkpoint explain` on it.  
* **Pitch deck or demo video:** Optional, recommended if you reach the Top 5\.

**Loft policy:** All guests must be 18+ and show a valid physical government-issued photo ID at check-in. Scooters and bikes are not permitted, and there is no on-site parking.

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAALUAAAFWCAYAAAAv9NwxAAA0C0lEQVR4Xu2deVRV253n31/dXd3V3VWrs3pYK6lKpWpVdWWlujrJWp1UV6WT7kol1emspJJ6vnnw+XwqCs6oOKGIioqAKAqOKOIIiLMgCIKiggIyqDiLI4Pz9Mb8+n5/x308d9+R67kKm99Z67POPvuMl/s5++xz2b+9X/vs08/pVdPc3EYyyeTW9Jou2KtApJbJzUmklsm4SaSWybhJpJbJuEmklsm4SaSWybhJpO4nU8HWHXqWz/T555/rWUGnixcu61m9YjJG6r9P6qYTFz+nnLLH9Hvv3dRX29Nfje/k+ZYjT+m/DLnF6c+/JPrd75xb9d5p+rQUuuCRqbSkgt58Y7C+OuD01puf6Fn2NDIugZbnrKNbtzopd81Gj9xf6Jv4ncrKqvSsXjEZIfXdx1/RjuNP7eXfpt6x8zcdfkINl6wSaOWBx/SNmA4qrntKMSvu0R9+dJPau7+k2w+/oqefW1afvvYFpe58RMfOPS+1Klo+o5Tih3TVs62aDp76jNJ3P7KXezKlLVyuZ4U1PXr0mGpr6+3leSmZPG9qOkU3b3bwui+//JLq6hro9OmzvO7AgWq6cf2WLfW9e/epbP9B+xiYBn4Y57mprc+P/cvLLVm/+OILKiraTUeO1NnbPnjwkHbs2MfnU1Ljug5VH6WLF6/Y273KyQipMX0rroMlPXnluYzvZt7lOST9k9gOTvsrqbFP14OvOP3PC60bImvfc2Eznsk7eeMDnte0fUb3HlsS/HRWNz36tOfF/LChk6it7YKeHXIaNnQ8vfduDF2+1G7nDY+JZ7GuXLlKb7z+MV29ep0GvD6I102aOIvnkPrJk6c0Z04Gi+uc9uwp81rGBJmHfDKW0zg2ljHFDIvnOd8cz6ROT8vmeXHxXp6/6skYqdV0seNL+o+Db1Hn/a/o57Nv09uL7tpgCiX1/O0PeV595jP67Ivf0e76T+mLZw7kVT2xEp4pqeAh/XV8Jy3cGVlpvWtnGYsd6YSqwsAPYzmdPCvNzn9jgFUl2bWzlLq7b9OdO9bnhuQj4ybbJbhzysxc4bV8+/YdGj1qKhVv22PnxY+fwfPCgp12HqSG3EkzF3iePssY7PuqJyOkLj35KUusJpTQeJr6qx70VGqsO/qsKqKkbrvxvM75L965QWcdy+FOkZTUjQ3NdP++9bTApEpIf1LfvXuPVq7Is/NR/0aJi5IeVQjnpEpkTF999RWVlBygFE/VZnZyup2/NGs1z1HSqwlSo9qC6khvmoyQGtMv593m6sffTO2i5ELrSxvmqTf//gc36S9Gd3K9GBPq2N+b2MWl7/9K7KatHrmDSY3p22M76V+9e4MGpFml0Fee7K99fIv+YOBNr9I73CnSOjUmiIbqx6SJSbR1i/WLhj+pMTlfDlUaJemgj0bZ+ZhQF0ZJjKrL6FFT7HzIjf1iR0y08/LWbeG8lLmL7OpH9rJcevutIV7bvcrJGKkxffm8sLYn/LKhTw+fPq8DQ9BwJjwJRq65by/jSYAXzFcxoTQNZ5rrKFXDmZ488b1B9VIdk7/t9Hr6q5yMkjpa0+Dse1xtcb489uYJJejQIeP07H4zidQyGTeJ1DIZN4nUMhk3idQyGTeJ1DIZN4nUMhk3hZQa//kKRWtLm89+PUGklsnNKSypi4tLWFx/YB3Q9+sJIrVMbk5hSe0siVMX5HitV2Lr+/UEkVomN6ewpVYyi9Qy9fYpbKkxx7JILVNvnyKW2lnPdkNqQXCLXiO1nicIkRK21Opl0fnSqJZFaqE3EZbUzlJZB+tEaqE3EVJqJW0w9H16ikgtuElIqV8GIrXgJiK1YBwitWAcIrVgHCK1YBwitWAcIrVgHCK1YBws9e3bd+nB/Uc+K3WO1zX55CnC2T8QIrXgJix1wqQUGj0qkTNuXO+ka1dv2hucOnWOGhtaOZ27ejN13Orm9KdPP6OW5jM0aeJcvim6Oqz89ivXqa3tor2/3lbEHyK14CYsdem+gzRn9mLOmDRhDi3KWEWVFUd4eXZyJmUvy6OnTz5lqa9cvk7dXXfo3NnLtG9PBY0dPZPzqqtreftZSRk0b24Wp/PWFVHWklyfk+qI1IKbvLZnVzmtWJ5PGekruZQu2LqHVyzKWM3zuXOW0JYtu6ip8RRLjbzMzDUsO9KJ01N5Dqkb6q0SXXHl0jUaNzaJbwj9xE5EasFNXps+LZWOHD7BFG8r8ZIaVYxTLWe5enGysdWWOnbEVLu6kjQzg+eQ+uGDx3St/SZ1dd7mfZbn5NPt7rt0/dotnxM7EakFNwn568fjR0998lDFaDjR4pMPcCM49/G3v45ILbhJSKlfBiK14CYitWAcIrVgHCK1YBwitWAcIrVgHCK1YBwitWAcIrVgHEZL3Vjfwm1a4sfPplUrN/qsfxHQclF1xRYuly5e5XnB1t1080anz3q3QIOzC+evcPri+Xa6cb2D09E+b2/BaKnjYqfyv/S3byulUSMTX6jNt87du/cJjcH0/GCMHTOT55cvXQvZyOtF2LWjzL7hRgyfQkuz1nI62uftLRgr9f17D2lh6nJ7ubv7DrcuRFoN67FrZ5mnFE/m9PixsyhmWAKvj/ek0aQW+Vu37GYZkB4zegbP95dUcdsXpNG+fPSoGQyW16zaTAcrj9LwmMn8hFDHRGtHpM+fu0JbNu+iWze7OB+tGGOGJniV+mj+iwZjyFNCKtCYDG3YsQ7HUZ8Hn2NyQgp/zvhx1mcqLi7huWp8ps6LzzN1ynwaGTfNPi9kRxrXA5CHNvL4XGiROT9laVjteHoDxkrd2nqWtheXeuVNiJ/Nc3x5aDmIkhvpw4eO25JifdrCFfwIX56znkVWUuOLh/Cp87O9tgePHj7mGwOSQ2xUd7D9xAnWOYEqqXWp0UR33doCu5EY9unuuk1LFq/hp43zM0BqXDeOD9mam85wtQINyXA9uAkDldROqTPSV/Fx8HmwDq0s89dv83yOJ7bU5furqfnkaU7PnJHGN6TzWnorxkp97+4DltOZh+AHzJ0ypnhKUMzRVFblx3pEQLUldX4O5ymp1TFQ8ulSO9Mb8ou5pIZEUxLm2fm61JC5sHAv56E6g5sBafWEQfXGeVyA4I15c5dyKVtWdoib985IXEgzE9MYCByO1Due3fDqb4I29bgxkcZx1PkQ5IEbK3f1lj5TdTFWaoAvHm28kW71nGNb0T5OO0VByYfSCe2+VT4e5XjUKjlCSY3IH+cIC6hmZGVZET/paSvtfF1qSKT2w/HKPCUj0sGkPn36PM9T5mSxsEWemwIBHMhT0kUiNdrRq9A73CSYn3l2LvVEa3pWavd2jJb6eG0T1wVRhXDWTZ2i4LGPUhWlq8qHVBATpVcoqfHrAuYKlPAn6pr5cY2oIBxLxXwiFhTBFs7qB6oREC951iL7moJJjV9zsD1uBvy6gzzUj7HdYs87w53b9/h9AuF5ELW8/DDXix8/ehJUajAqbrqnVJ5mV9OePH5q1+1L9lZ6XUdvxmipwwFfGr5sfJH48vX1/QU8qVav3EQ7d+z3uZH6GiGlxhu0E+eIAvqgRpHyKqXGLxl48UN14eKFdp/1/QmU9FMmz6PaYyd91vUlQkqNu1bJjLSaq3w37upXKbVgHmFJrUpnp8gqD8svWmKL1IKbhCW1qno4S2qI7Cy99f16gkgtuElYUjtRgxc58/R9eopILbhJSKn10bicec4XxxdBpBbcJKTUqqrhr/qhqiVA368niNSCm4QltfNFUUmtRFYltr5fTxCpBTcJS2pVzdBLaiW0SC30JsKSWn9R1PNEaqE3EVLql4FILbiJSC0YR7+UOtyfIUeNnExvDBhMq1bm8wgJ+no3SUl53kpPeDGMlhovs05U3V8t69s7iR9vhUCBrs5uGvhhHKfRhPN4XSPVHq3n5SePP6V9ew9QddVRr2FFQGHBLiorq7K3w/rG+mZeLi+vpm1Fu+1tRWr3MFrqQIQqqSEuSmg9HyTNTKWYYfH04QextDx7LT24/5AGvD6I5sxOp7fe/IROHLdauG3euI2WZK6k4TET+HjYbtjQ8VRaWklX26/zcXKWreXtsL1I7R5GS61KZPxC41wOVVJDOoiKdMetLnrv3RgGyzMSF9D+/QcZ5CmpsW7Thm00JWE2FRftoaFDxtnb5eSs4+2cNxOiSrYX7+V98SQQqd1DpPYDglg/eH8EpxEihb4yxo6Zxsvjxk737Jtl45Qape7kSclcAg/+eIy9DeR1Sn269SzNn7eYtm7eLlJHAaOl1gkmss7Ztou0rXA3h0Y1NrTQoIGjOB9VjLL9VVyaz0vJ9Cv1zRsdXIqju4I7d+5xCJdT6vz8Qrp1s5Mj2rHv1fYbIrWLGC21Xiqr/4SGKqkVidPm0bvvDPPUocfzSx/ydhTv4/o0JMeLnj+pkW6ob6K33xpC7783nAN7nVJ3ekpmrMOxsW/tsXqR2kVeQ7ClnhkuR480MHp+T4mW1DrhiCz0fVhqRByjA5PpUxfQrRtdHF2NRyP6v6g4UMNBqYhYRucu6D0I26L/CYTSJ05fyHF+mYtWcycs+NkKJSKilbOz8/gkhQXWMHaBeFlSC/0DW2qE9qv+I9BZCkbBRQ9B6MKqsvIoj2ILqdGLDyTFKLh56wopb22h3Z/FutwCW2osYyxz9BmhOkYMhEgtuIktNTpHOXPmAmfiBQd9yUFI9DOBzlEQYQyp0ZcE+qDD4KHoKwO9CqEnJNQbMXdKDdBZjH5SHZFacBO/UgMIjPm5tkssK0a21aVGjz3oK6Ot7SLPVcctTqmd6UCI1IKbRPXXj717KrijRj1fR6QW3CSqUofbH7RILbhJVKUOF5FacBORWjAOkVowDpFaMA6RWjAOkVowDpE6BGoclEhAW2y0zdbzhejSL6QuLu55P9rx42dwdAoa8L/5xmBuHqpvE4pLF9q5rbSe31vZtbPUJ68vYrTUqv00pMay3hFPsKao06emcAN/Z17HrU5uLz1//mKqrKjhPAQNoL11S8sZqjlUx3mIPkfMItpII5QLeZhnZiznmwWld/2JJm5PjfCvQR+N9DpPXt5WjpxJnD6fBn4Yy3kTJyRxHli5Ip/zqiqP8Hk+GhjHzRMQnDDkk3EcbYMbEdsgYmf7NmsEMLTxxrnRthuBxSquEpE9uL5pU+ZS4dadHFiM+MrkWWl0/Zp3MHFfwGiplcR6fjicaj3L0SsIzVJ5s5OfD8WGGETM33j9Yzp96hyn09OyeY4A24Me4ZTUkEkFEiAQ9/ChWpZ1z+4yzoM8znND/uZmaySsUSOn8DwudhI3GkNXDbgZ8N/ad94eam+/YsV6DuadOyeD83CTgUBSI44SeQgrU+dVJfXMGal2nrrGvoTRUiteRG4AAVF6QkxnfCJCspRYYMTwiXSk5jgtXmSN36ikzl6WSylzvSNbUJI6j+Vcl5GRQ7EjJrJk48dZXTUgztG5DW4aROA483B9ra3P/5Z4YgSSWkXhqGh24Kx+pKZmeW7qYT7dPvQFjJZaVTtCVTV0jtc2eASdYC8vTF3qKQUXcmiWvq1T6o35RSxk/bNuEpTURQW77BhHlJ7nzl5iAdU4hTpYhxhJpFVJiiqPWo8bB8G7qvRHvCTO+cH7w7n6gDy84KLPkSkJc2jjhiLOC1dqVD8w5wFW05b5XF9vx3ip9RIaX6YTfR/FjetW8CzqnOj6AJ3R4JGvYgshCLZzSg1UjCJw1qnR+Q32VR3YoAREvR3nQL3aeYy9e8u5np4waZZd5dm6ZQdviz5H1LkxYi6uD9UPSAzwVMA1TZxgBW6gTjwrKY2vGTdcMKkRQY+S/cL5K3wMdOCjv1f0BYyWGqjSOhLwk5z+pWLATIw5qG8bDgi+0PMgmJ4H/P0U6C/v7p37YeWFMwQzblpEzyN97+59/qz6Nn2BsKV2/mqg0LeJlGhKLfQ/wpZar5OqR7ueHwkiteAmQaV21jt1eZXUbpTYIrXgJhFLjXzVKcyLii1SC24SsdRORGqhNyFSC8YhUgvGIVILxiFSC8YhUgvGEbbU+F1a/YSno7aJFJFacJOwpY4mIrXgJkGlBnp7D3/o+/SUlyU1njZ6XjRBpAzaQSNCRV8XLuE0RBK8CSn1y+BlSI0nDm7AcJ88CHdytorDoEP6Nk5U2JOzoT2ahSKqBWPD6NsH49LFdrtF34L5S3zWC8HpF1JDZlVKYx5OiT0yLoGDAjCiApYRAKDWQWCM/QL5sIyBjRB7iKaaF85d5jzEKyKuEAOHNja22G2gESSAAZKcNwxCtw5V13K6u+sOxyGqxvlqXEaMxYhAAAxCirbdyEOUC8K7ag7XeTUT3bOn/IWeDn0d46X2J3CwX3IUkPrK5WvcuB7LSmpEl0BKpNFwH9EhSKvIFMiujpG2cCnPEcQKSSG2ii5XsYrOeMSd2619MXy0KvHVAEefDB7LbZzRvnvwoNGct2bNJl4+f+4Sx0oir6/HF7qB8VL7E9hfng6kxhwCY4BQJTVCqFTcHkrspiZrSJFwpN68qdheh64XurpucxpVjS2edYhawbI/qSG/2lfFQEJqladG6F2fV0AFnpsNIV5qXX9DpA6AkhogDAuDgiLtDG5FtQJhX0iHIzViFVW1wxmrqOIRg0mNkCx1XAyFh7kuNaolfT2+0A1E6gA4pUaMogpyTZiYzEG4qE9jSGe1zaSJs3geTGr0y4EqC0K4UI1BAC3mELjq4FFalG5dF/r7WL1qA6eV1IgZxLjm+/ZV2FUiXWrM0ZUCQrJQVXG+B/QnjJYa8uo/PyrCETsYendk/uIHA6HHKvrb198oDP6280dfji90A5YagaQdt7pD/ibafiU6XWhFS2r1z6NA6NsLZsBSY2SuvbsPULfnxaXVIxgEx09ZN653ct8UZ89adb5Tz3oiwht880nrjR00NrTyHKPf1hw+wSUK1ocaP1ERLal1ROT+gS317ORMSp61iB+rFRVH+EXj4oV2+yerhhMtNH2a9XMRBgvFC1Lt0UZau2Yr5x3xyIzfWHFjdHV087iLt252+ZzQHy9LaqF/YEu9Ynk+S4xlSI15Y32LvWHxthKWGnU9jH6LsRWx3ZzZz3sOUlIjnZ62kod71k/oD5FacBOv6ofKVFIDjD+u5FQlNYQeM3oGV1FQVcF69Z83DBLa7amjT5o4194+FCK14CYhf/1A/fjxI+tNGlUUlY8eOP2l1Vs7qjHhvq2L1IKbhJRagbYHep5biNSCm4QtdTQRqQU3EakF4xCpBeMQqQXjEKkF4xCpBeMwXuri4uddO6iwrnAbNKG9M4ak0PN1VFiXW2AIuHCHesMQc3peOKimtKppa7iocDX8bXCd+vregPFSO5uYQmi9Caq+vROMV4gRqvR8HTTq1/NeBAQLOAcuCsbLllqN+YimreH+c+1lY6zUqiQO1m46lNQQBl9cYcEuXkYT3bYzFzidn1/Ig2lioCIMSYdRsfwNzgkwKBEiV3CDxMUm8HiLaPSPtjIIu8KYjBivUQ0qNGb0VB6+TrXZxgBDiGlEhDuWEWI2I3E+D+6pS43/6CJwN2vxKnsQUVwrAhZwDIzCizxdakTNYJAkBDQsz7bGjlSDjyLuESFsGGAJ142YyHNtF+124bgGBCc4PzMGRMJATLh2hJghD3McG58vmjeESO0nH6DPDnx5SOOLRHCsP6mRViU1qiqITlHHUDGJahg4BN6qxvtz5mTQiuV5nMYXjP5BIBpiF50lNQbx3L//IIOI9caGFltIoEsN2VUaVRicG4OVqjyEpqHdvC41rkedB58DsZcqmNc6ltW2R5XUSmocy99nRpwk5icbW+1zYfi7kpIKe9toIVL7yQf4UjCGIUBJvHTJ6pBS+xucE3MldWN9s929AUamhdQYDxGioF8Rf1KjBHcOIooIdOcwd7rUelUI+zvjG3EOjN6lS42RdZ3n8Tf4KNCl7vRcr7/PbEt98pR9LjxFEF+JIGJ/kT1uYbzUmOv16FB1apRSzkcpSlf1ZS7NWk0PHzziR7WSGjGFmK/N3cwj1aJagUd/Z4fVnjyY1Lg58DhGSYgvHwEYqIaomEdUaRCviK4QspfmcqmO7bEdRtzVpUa/IBAf14xSGTcJqgDYH32IqIFCdamxD/ovQRsfdL6D8yDYGC+DeGqtehYziWNi7qx+4DPjKeT8zLrUOA5Kfnx+jKWOJ47zut3EeKlVOhD6fgD1Sozz7cxTg3xiWGUIj0E7ldSVBw5zHdLf4JwgmNQo6ZKTrcE78eXXHqvnei+qDFiHbVG/Rsc6KjAXg3ci0BZy6FIDVB8gn+pAB2KhtyjcmKouq0sNUDLj2tUApmrwUbwLqPo9Bj9FXdspNT4zzuf8zLrUSOOGw+dcs3qjzzW7ibFSA71UdhJIaKHvY7TUQv+kx1IHe2xHikgtuElYUquXLdXBuvOfGG4ILlILbhJSaiU0RNbXBfsFoSeI1IKbhJRaF1r/3Rfr/AnfE0RqwU3Cktq5rEvtb5ueIlILbhJUalV/duaJ1EJvJ6TU+ougLjkQqYXeRFCpgV4y65IDkVroTYSUWv+Fwym1+mVE36eniNSCm4SUWn7SE/oaIaVWQGolsVsyK0RqwU3ClhqoF0d/9eoXQaQW3KRHUkcLkVpwE5FaMA6RWjAOkVowDpFaMA6RWjAOkVowDh+pMQSwnhdtRGrBTXykLizY47NRtBGpBTfxKzX6hli5YgMPFor0zBlpnMb68WOtTlYw7Nzdu/d5SLrpU62B5/PWFVHWklyvUbzCQaQW3MSv1Jg7B/c8cbzZTjulLti6m+LHJ3MaPfug8xNst2plzzorEakFN/ErNUa+RQmNYZqRxlDNSGM9SmwMCJo4PZXOnLngkXo2D9cMqZfn5HN/czHDEnxOFAyRWnATH6kV+uCewbpeRc+XKq0GEu0JIrXgJgGlfpmI1IKbGC01qlLqRba05KDP+kjBz55rVm3mNDprRJVL3+ZFwYu66sta6BlGSx07fAoVFe6lzEWrXQ1qAGfPXuQ5jru/pMpn/YsiUkeOsVKjnj929Ew6ffq8Vz5eaFXkDmRH3q4dZTRm9AyKHTGVrly+zvtlpK+01u0so4vn27k/aLwUIx8dhueu3kzVVbV8HOTXHDpOFQdqeB+8KOOlWZ3z/LkrFD92Fk2flkpbt1jd5GK/qVPm08i4afYNt3nTDk4jb/SoGV5SH6w8SsNjJvO51Is43nOwfczQBJqZaHWs3nTyNG+HX6Fwffi8C+Yt4/3UebDfCM8NHxc7jeLHJXPe9uJSSpqZzst1tSe9/mZ9DWOlBqPipvMXWXXwmOfF9wnnFRXto4b6Vtqzq5zX3bjewRJA1Nu379K6tQUBpUZVBr/NK6mxXpXUyFuUscrOO1HXbF9H6b6D/LMn0rh5sC22yUhfxWkIr9YtTLV62cf/BpxSo7qDn0pxs06cMJvzDlXXsYwqjhSy4kaxfo16yjcRPq+SGZ+5sb6Ff3rFEwy/XuE8WKd+qsW58WuXOm9fxFipnb/WVFdbJSrSKLFQqin2l1bZ6xSBpN7mEQR5/qRWaYim1imOHmngqtCG/GLeBj+TYr7DIyTWO2+G5qYznNarH9gXN9+WzbtoSsI8zlu2dJ3XL0+XLl71+Sz4vCiR1efF50E+xMW2KXOyePnhg8f87oG8M9rTra9hrNR4mcOjFOLkr99mf9mHPdUElJCVnsf55IQULsETJqVQVdUxKi8/zCU1gEA1h0/QhPjZQaXGo39x5hpO4z+qOI9TNLB65SY+3hHP8ZQ0/qTGP7IAriMudqqX1FMmz+NSeO+eCj4WbtrLnhJ33tyl9s2C7XKy1/Nx8X8FlNT4vFhXf6KFPzPEb2u7SCs8N01Z2SFeh1IdTwlcF24q9VTpqxgrNcj0yDZ6VCI/YrdssYaNA2PHzOTSePMma9gKVXKiTo0SC8voxAf10qys3KBS567ewpIhferUOZ+SEmBfVCtwTqyvqDjiV+rW1rN8E6EkRn3fKTWqM/gc+KcXjoUh4JCPmwCfB+8FWL5z+x5fD242VK2Qh+oPzofzqycY9ps0YQ7fiFiG6NgHdXl17L6K0VK/TPBCljBpLs1PWeqzTni5iNQuce/uA66H9/VSzgREasE4RGrBOERqwThEasE4RGrBOERqwThEasE4wpYa/2HDf6XU3N9/ziJFpBbcJKTUaAGmRFb9UhcXW2MnIg9zfZ+eIlILbhJS6lDi+huWrqeI1IKbhCW1c+QAvdohUocHGifdvNHpky+4T9hSowrirFeroehMlTp+fCLduXPPK2/ihJl07+59n23D4cH9h64PKyL4J2ypVVp/SYTQL/plRVtq3IA9vfFGxqEZ5hSvvIkTkujuHUtqCF954DC1nbnAy2jm2dXZTbt376crl69xXmHBLmpttT4bpD7Z2Epbt+yglhYrEACgDTO2Q5cUWK45VEcHK49QaUklLyOwt6G+yef6hMCEJbUSwim186VR36enRFtqJ+oFV8/XgdTvvD2UmptO8zIkhrBK6qFDxtHkScm8TWVFDR09goCCmbRk8Sr6aGAcLUrPofS0bPrwg1jeHlIPj5nA+7zx+sf2eT54fwQtyVzJTwYs42kwYvhEWrVqA63PK6CYYeNp3NjpQftdEbwJKbWKf/OXH64goXgZUqubUFWl9PU6kLq5+TRBWiyPGT2VBYfUEGx5Th7t33+QNm/cRgNeH8RSq32nTZlLeXlWnF+bpyRGFwrO6geO8/DBIyou2sPHAPHjZ/A6SK2OMyVhDssejS4YTCak1CCQBHpVJFKiLTVk6mkVCVJjjlIScr/37jBqbGhhqTs91YwZifM9f5csG11qlLJIo3qiS3392i26fOkq5Sxb63UMrHNKjQibXTtL6e23hnBav0bBP2FJDZzVEFXauVH1ANGSGtfolFm95KonTDDRldR4MXxjwGA61XrWlhr5I4ZP4Lpu/YkmysxYHpbUs5LS6MK5y54S2IoGv3mjg1Z7qhnd3Xcoe2ku5zmlRjVl374Kz01wk8+tX6Pgn7ClBkoGt2RWRFNq5y81zmU3bspIOpuBwD55Xb55QuT0SOpoES2phf6JSC0Yh0gtGIdILRiHSC0Yh0gtGIdILRiHSC0YB0utOiJH54SVFUd8NkKfzOjzGN3I6ut2bi/1yespIrXgJl5SIz1qZCJ3g9t+5To3lUSekhrdwGIZ//ZFj/VIYzvM0YQSzSTVgfEvaL1L20CI1IKbeEmNPosBWqGhP2OsQ+mspFbd17Y0W+2BITH6RobYSGMO4dF5N/4djEFF9RP6Q6QW3MRL6qM19ZyJkhotyZBOnZ/tJTXWIa0OAKkbG1q5o26AAX56OvKtSC24iU/1Q4GOvdEBNyTWS+p5c7O4o29Ea0Bq5KFDcHTqjTzUs1Fa560r9DmhP0RqwU3k1w/BOERqwThEasE4RGrBOERqwThEasE4RGrBOERqwThEasE4RGrBOLykRscr1VV1L0zdsSYeAVY/WSBEasFNWOpTLefo3NnL5PaEY+on9IdILbgJSx0NodV0/tzzNtaBEKkFN3kNVY5oTlfDGIBepBbc5DXUgaM96SfV6a1SFxeX2AERrxI87dCpu56PwIyKAzU++f0do6UeFTedmTZ1Aa1dY/UX3RPQxrywcK9PfiAgWTT6kkbcqAqfUyCqCNdXVLTPZ3t/oCtgZ7idyRgtNQIdVHrjhu10vNb6VQaxlocPHed8xGHu2lHm1YNpaclB2l9aZUsNoQ5WHuV1FR7BLl+yhr/AwEQoKe/cvsfHxPbLc9bbxykvO0RHjzT4XBfYs/sA1dWetJdxPdi+quqYnYd3nd07y6m8/LCP1JMmoEP2ZI5QQpBHU+Mpqj120mvEAZzj4QNr2I2Crbv5+hrqrbjTxnorXO/i+Xa+fv3vgnPv9ezv/BWr41Z3wM/Tm+iR1DU1R216Mukn1XkZUkOYSo+YV9tveGSYTRnpK7n0whc9fuwsmpWUwVE+N653cl78uGRb6qysXIodbo3/grzSfQdZMgQpI2xthGdddVWttd94q+/p7cWllDQznY/jlBfkrt7CkUIj46bZXfvGxU7lfXEMFbA8PGYyxQzD2DMzfKSOHTGVrwmSLpi3jPcDmYtWe50D14hzTE5I4fXIx3p8fsx37SxjsdXfRUVAWZ8lmffD/vg8MUMT/H6e3kaPpP761/+E0tIyeN4TsfWT6kRLavVFgzGjreEn8OVte/bInp2caW8LOZOTFnndCMGkdgqCEkyFxO0vqeI8yLU+ryhgx+6oUhQ9OzaWIS/mbW0XqGRfJT16+MRT6ufb2+pS4yacPi2V0wijww2LUl1JqfbDjYFzINrfuc6f1OrvgioN8nFM/F3wN8Hnwd8g0OfpTYSUGhIDSKxkxnzAgLc5jXmoST+pTrSkTpqZwXXPc22X7OElnF8eSmjntiiV4h15oaRG6eU8n1NqPPYRp4k8CKW2QQwnYjyXLV3nqRLs8SP1RSrZW0lXLl+368uhpI6LnUYzE9NsnOfAcXsqNW6mGYkL7eMtzVrLnwc3of55eiMhpXaWzphUCa2ExrpQYusn1YmW1M5SV+H88g5V19GSxWu4ro1HK+YQCjKoFzFIXXP4BKfRbYSSOid7PVcZao820pSEeXw8HGNx5hpPqf2Unwz48pubznCUvTo/6sAQrdkjKV5e09MsuXSpkUa1BnXhqVPmB5Ua15SRvopLVtyYznNgHc6B0QpwfYj2xz4owfG50IGRLjX2T5yeStXVtfw0w/sEPg+eZPrn6Y2EJbUSWpXQah5uVUQ/qU60pA4HvFjdvu39iwVKdfWC5QSy6nl6cwDnMtKBOvTR9wsEXuL0vEDow9L5OweqSYG21/F37kCfpzcRUmpntQMSY1JiO0vwYJN+Up1XKbVgHiGlVgJjcorsrF/35ZJaMI+QUiuRVVpVPZTI4ZTW+kl1RGrBTcKSWqFXPxShJv2kOiK14CYhpXb+uuGscqgXRSV6sEk/qY5ILbhJSKmdk7N0DlWPdk76SXVEasFNeiR1pJN+Uh2RWnATkVowDpFaMI7XECQbzenx4+f/wQqESC24yWv4V2o0J7Tx1U+qI1ILbiKBt4Jx2P1+QD4EyboxocqBEjococHLkrq4uMQnLxRoxqnnBUONVhaMUA2JXoSeXq+J9IsemtD80kk4csePt5qOdnV205tvDPbcpNYgT6EIth2qeulp2XTpYjvlrtlEnwwe67NNpKxetYFOHD9Jd+7coyGfjKN1a60Ahv6ILfVdzx/D2SwxGFfbrfEU3SJaUiNKI3VBjo/UocSGGANeH2Qvz52TQTk566jmUB01N52mwoLng6Q2NZ2y0xiVzCn1vr0H7FHOwMYNRV5NN2clpfH85o0O6rjVSdu37aVrji4lcFPhXCh9nzz+lI9XXXWUthXttrdRjBs73U4XefYZPy6R0/Ue0bdu2cH7Y7ml5Qwdr2u0r6/jVhd/rvPnLlFpidWOG5/jUHUtR9+oY1YeOMzH1c/bG2Gpv/GNb1HawgwaOnSEvaK87AAHo06ckEB//Md/6ikFGmjUyLGex2u75499ljo7u+j+vQdUWWlFeuCLOXz4CFVWHOTl2mPHqarqkM8J/REtqSGuLnM4UoNTrWfpvXdjKGfZWjtv4oSZdtVh1EgrEgbyX7rQTps3buNlSI0SedLEWV7BvAAlqHMZJSvEOXa0nmV++OCR5wlhyXj61Dk+LtIDP4ylB/cfet1ozusCiCN8Y8BgvgHVNULme3fvc3rwoNG8vGJ5Hm+DPByvsb6ZP9ecZ3loS15aasmdmbGc57OTrZsPDB3i/Rl6Iyz1d77z3+kXv/iVnZm1ZBn98Ic/ou9//4f0t3/7Y5Z+9uwU+uEP/o5K9pXRrFlzWOAf/eh/03e/+wP+w/35n3+bvve9H9Bf/7fv8zF+/OO/p5/97BdhNSqPptT+xEbpjfxQ8XaVFTX8hUICCIcvX62DEJAWEm7asI0mxFvrIDVK4FEjJ/sc72OPWM7l+hNNttQqLz/fGqavuGgP7d9/kEFVSJd6SoIV4OuksaGFlmSupJFxCRzJop4EYPGiFTQjcX5AqQs8wiMPT56urtucxs2JG+SD90fY1+K8ht4KSw1B8Yj75S//ia5fv8ltO376039kluespG9+88944/SFi3iupG5uauXtd2zfTdOmWYGtSuo333yP/uiP/jSsKk20pAZKbKQhM0SG2MGEPl7bQCOGT7CXF6YupaSZC32kxmfr7OjiOnfiNCukC1Kj+rJ27WYOoXIeF8I6XxLnpViBv06pMxdZoVJ41Dv/drrUkycl22mcL2bYeHt5z+4yeuftoXbpC3B9EH59XoF9rf6kPu15Ql04Z/WBeLX9Ol/v++8Nt4/TF2CpuVmpp/oxZEgMZ/7mnwbQ2bbztDQrm3Jz87ikRv6kSVO5yuFP6p/85KfUdLKFpUZV5HhdPR0or/DI87zOGYhoSa2qGape7RQ6WBUEJdSggaO4nomSFF8q6sP+pEY6aWYq7d1bzmlVp0YdNtlTyjslRkc3S7NWcz0WEuEcyIfUJSUVVOuZf/yRlYe/IV7+UK3IXpobVGrrGhZSY2MLPz3w1IC4uBZUJVClePedYfxkQEkM4dEdhD+pcb24iVHHnzghifNWrFhPDfVNvE5VSXozAX/9gLwqrb4YVDMC/Ry1bl0+3whokoplxPOFU0qDaEmtcAqsqh76Nv5A1QmloJ6vgxc8PS8Y+t9FldT+Ygr10j4U+vb4vlTfIk5QndLznDhfEgFulmj0PhUNAkodCShN9LxwiLbUimBVjkjBy9+L/iqAElbPEyLHVakj5WVJLfQPRGrBOERqwThEasE4RGrBOERqwThEasE4jJD60q3PaVfdp0IfB9+j/t1GghFS638coe+if7eRIFILvQr9u40EkVroVejfbSSI1EKvQv9uI8Foqf/lT6uC8r0hjT77KNaWPaBvvlVLv/ezapq65obP+kAkre/wyXPyk9Et9B9+VUN/8f5xmrely2e9P3Ctep6p6N9tJPQrqSGxvqzvAzZXP/YS6e/imujX09po+tqblFrQRYMXXrLXLdj6XMzle+95ST1q6VVas/++vfzO7PO0s9ZKbz/6lP7zb4/Y6yavvuEj+Sdpl2jkknava5m48rrX+U1D/24joV9I/UHKBVtgzJXcgaQG3/2kgeV25n174An6zkf19NPxrSwo8v7s3TqeZ+28Qyv3PZd6U9Uj+j/jWm2Jwf+IOel1vJw993ie63gq/HPiWc6b7xH8W2/X0j/Et9pSryt/QH81qJ5+7CntJ3nkdh7LFPTvNhKMl1oJrcRw5gWTGkCc/xnbxCV1Uc0Tltp5bJS2//WD43y8v/zQWgepfzj8JAupH+9rv67xydtx7Cn9u18cspe/PuAYbffkQXDnuXBz/MH/O0zjsq8xyNtQ+cjneH0d/buNBOOlhriQTsmM+bzNXSFLaid/+MvDXDLrUhd7pB6afplLayUhpEap+69//lxKhXN/kHfgIeVXPPSqXuCaUMo785BW2/1kTIsNSm79HH0d/buNBOOlVvI669Ohqh9bDz3mUhVVim1HntK/95SkuCH8SY00qhWjsto5raofKG3/ZkSTV/UDL5/vzjlPBYcf03ue+X/6jVWnfjPpHM3d1Em/TWyz83499QxXQXAtSvDfTG/j7XDMn0845XPdJqB/t5HQL6QORCCpQe7+B1wtQIkLoSFpIKnjl1+jTQetqoDzRRE3hv5Sh189UKqjejLHIyjyth15Qv/Gcx4cP3P7bc7bgpfVf6ii3//HQ7bUhTXWdv/2/x5iufVrNgH9u42Efi01ZNX36SnJGzroa7/yrSsLkaF/t5FgtNRC30P/biNBpBZ6Ffp3GwkitdCr0L/bSBCphV6F/t1GghFSS5CAGUiQgCAEQKQWjEOkFoxDpBaMQ6QWjEOkFoxDpBaMw2ipMWpAIIqLQw9kBHo62GY4g4MK0cVoqfVRuXQgt76PIhqDgwKMWfjeu8N8hsiIlEEfjfTJw5gu16/dZDB2C/Lu3rGGnusP9Cup9YFCA0kdrcFB1bEwQhYG+XTmY4gNnBf7qDzngJytrW08EBHGl6k5XMd5GIcRYz3euN7hdSxI7VwGGKcRgyupkbdwPH0bU+gXUiOtBFbLwaQG0RgcFCAfc5T+t25apSjOgePW1TbYN5M+IOeaNZvsYeUwahiGukPaX0n91puf8GhbQA3EpG6iuNhJtK1wt30dJmK81Kr+jLSaqyHngkntBCPO5uVt9TvkHErOMaOnsqTIh9RxsQksln4cnBcDdM6ft5jlih0x0R76DetR4iLd6anyYJ66IMsGUmNYOXUsNRSzP6n9ldRKaozKhcGXwhm0ta9ivNTOklpJrdYFkjpag4NiDMU9e8qZXbv22+LjpsFcSe1vQE63pMbYjCilnVUo0+gXUgcikNQAgqH6AfEwTDPqo/6kRrq8vNoeY9BZp8bgn87h6DAcsvMcEA1VFdwEb7z+MS1Kz7FLbQzo+fZbQ3hQTwzMGUhqDBJaVXnE67iBpEYpvWplPi9npGcbW1qL1H72U0RrcFAddR6IB7lVfrgDcgYasLW/YrTUqG7ov087Ced36lC4MTgoRpfF0MsrV+TzqML6eqFnGC210D8RqQXjEKkF4xCpBeMQqQXjEKkF4xCpBeMQqQXjEKkF4xCpBeMQqQXj6JdSh2rI5ERiFPse/VJqtNDT83Ru3ujkhvxoK32o6pjP+kAEi1HcumWHT56T7cV7OTYSTVRXrFjvs14Ij34jNVrkhdsqL1oxihs3FNnp5ubT3LoP7aaxjDmkVusRRGBqe+do02+kVm2owxV7+tQUn7bUCBJImDSLG9gjeBZ5COXCHHGDqHooqbFv2sKlXm2dnVIP/ngMLc9ey1EvaG4KyS+cv2KvR4N+JbzQM/ql1OHWqSsrajgAFiU1JNMjX9CIP358IkfGoD008iH1rKQ0GjVyss/xnFJ3d9/hoIDRo6ZQ9rJc2rWz1Gd7ITKMlrq4+HmQANIqP1SdOloxikrqSxfb6WzbRU4jCBdSo3+OvXvL7W1LSipc6xukv2G01Hr4lr4+EIgbRHwhqhSISkEQLIT0JzXSSTNTbSFV9QMxjcmeUt5f9QMdy6BkfnD/ISGeELGJyMeN1HbmAp1sbOWIdP26hPDod1Kj1A5X8GjGKEJ2f8dGvsQcvhgi9QuCqG5/3RQIrw6jpRb6JyK1YBwitWAcIrVgHCK1YBwitWAcIrVgHCK1YBwitWAcIrVgHCK1YBwitWAc/UrqcKNeQDRiFMGC+Uvoo4FxNG7sdGpsbOG8lJRFPtuFS8yweJ+8/k6/kLq42BrAqCftqqMxOCiCBrKX5vJQcxh7BSFdyBep3cV4qSE0cOaFI3Y0YhRnzkj1Oh4iYDBXUufnF/LAScNjJtAng8dy3qHqWnv7aVPm8ryr6zaX9pmLVvBAR85jCoZLHSge0V+eTjQGB/140Gif8wAlNY51+tQ5O2oGef6kXrd2C58D6Q8/sIarE55jtNR6Ce3MR2kdaL2OW4ODOvcHHbesUWuV1AjYVetQ30bYlz+pUR9XeVL98MVYqcPp5yNQNSRaMYp4+cxfX8ij3KKqodep0YnNmtUbecxxVEGQhx6iSksr6UjNcVLjI1YdPEplZVW8zjlEnWBhrNRAjyJ3okprPV8RjcFBwfhxiXxMdKFQf6KJ85TUJ0+e4qGdER62atUGex8Ma4fqjCqhcaPgGAC/0DiPLxguNVAlto6+XaRIjGLvw3ipo40bg4MK7iJSC8YhUgvGIVILxiFSC8YhUgvGIVILxvH/ASXI0SCO55vmAAAAAElFTkSuQmCC>

[image2]: <data:image/png;base64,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>