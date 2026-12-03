# Chapter 2.16: Running a Swarm of Agents in Google Antigravity

*This is an online-only chapter for* Google Gemini Visual Bible.

In *Chapter 2.15*, you used Google Antigravity to hand a piece of knowledge
work to a single AI agent. That works well for most tasks. But some jobs are
too big for one agent to do quickly, such as reviewing a dozen reports,
checking every chapter of a long document, or answering several research
questions at once.

For these jobs, Antigravity has a feature called **Swarm**. You describe one
big task, and Antigravity sets up a small team of agents that split the work,
do their parts at the same time, check each other's results, and report back
to you.

In this chapter, we will cover the following topics:

- What a swarm is and how its team works
- When to use a swarm, and when not to
- Running a swarm to review customer feedback
- Watching and steering a swarm while it works
- Running a read-only research swarm
- Using a swarm from the Antigravity CLI

> **Swarm is a preview feature.** At the time of writing, Swarm is in
> preview, so its commands, screens, and limits might change. Each agent in a
> swarm uses your quota, so a swarm uses it much faster than a normal
> conversation. Check the **Swarm** page in the Antigravity documentation for
> the latest details, including which Google AI plans include it:
> https://antigravity.google/docs/swarm

## Sample files

You can download the sample files for this chapter from the book's GitHub
repository:

https://github.com/markjprice/google-gemini-vb/tree/main/files/book2/ch2.16-swarm

The folder contains customer survey responses from four shops of a fictional
bike company called Larkspur Bikes, a brief that describes what the swarm must
produce, a checklist for checking the results, and all the prompts in this
chapter, ready to copy and paste.

## What is a swarm?

When you type the `/swarm` command at the start of a prompt, your
conversation becomes the leader of a team. Google calls this leader the
**coordinator**. The coordinator doesn't do the work itself. Instead, it
splits your task into pieces, adds a team member for each piece, and tells
you how things are going.

A swarm has four kinds of members:

| Member | What it does |
|---|---|
| **Coordinator** | Your conversation. It splits the task, names the swarm, adds members, gives each one a brief, and reports to you. |
| **Workers** | Each worker owns one piece of the work, such as one file or one question. The coordinator names them, for example `@north` or `@docs`. |
| **Verifier** | Checks the workers' results and sends problems back to the worker that made them. The coordinator usually adds one verifier for every two to four workers. |
| **Monitor** | Stays asleep while the work is going well. It only speaks up if every member goes quiet before the task is finished. |

Each worker starts with a clean slate. It only knows its brief, which says
what it owns, what it must not touch, and what "done" looks like.

### The message board

The members of a swarm don't send each other private messages. Instead,
everything goes on a shared **message board**, like a team chat. Members
mention each other by name, such as `@verifier`, or address everyone with
`@all`. Because every post is on the board, you can read the whole
conversation and see exactly who did what.

Members that have nothing to do go to sleep and don't use any quota. A member
wakes up when someone mentions it on the board.

*[Figure 2.16.1: A swarm's coordinator, workers, and verifier talking on the
message board]*

## When to use a swarm

Antigravity has several ways to put more than one agent on a task. Swarm is
best for big tasks that split cleanly into separate pieces:

| Feature | Best for | Typical length |
|---|---|---|
| Subagents | Small side tasks that report back to your main conversation | Seconds to minutes |
| Boost (`/boost`) | Hard problems that need deeper thinking | Seconds to hours |
| **Swarm (`/swarm`)** | **Big tasks that split into separate pieces, which you watch and steer** | **Minutes to hours** |
| Teamwork (`/teamwork`) | Long projects with several milestones | Hours to days |

A swarm is a good choice when:

- The work splits naturally, such as one worker per file, per chapter, or per
  research question.
- The pieces don't depend on each other, so workers can do them at the same
  time.
- You can describe how to check the results, so the verifier knows what
  "correct" means.

A swarm is a poor choice when the task is small, or when each step depends on
the one before. For a single change, a normal conversation uses much less
quota.

> **Tip:** The verifier is only as good as the instructions you give it. A
> verifier told "check the work" will skim. A verifier told "recount every
> number with a script and compare it with the summary" will catch mistakes.
> That's why the sample files include a checklist.

## Running a swarm to review customer feedback

Imagine you manage four bike shops. Each shop has collected 30 customer
survey responses in a spreadsheet, and your director wants a short report by
the end of the day. A single agent would read the four files one after
another. A swarm can give each file to its own worker, check every number,
and then combine the results.

### Preparing the folder

1. Download the `ch2.16-swarm` folder from the book's GitHub repository, and
   save it on your computer, for example in your `Documents` folder.
2. Open the folder and look at `brief.md`. It describes what each shop summary
   and the final report must contain. Writing a brief like this before you
   start is the single best way to get good results from a swarm.
3. Look at `verifier-checklist.md`. It tells the verifier exactly what to
   check.

### Starting the swarm

1. Start the Antigravity App, and start a new conversation in the
   `ch2.16-swarm` folder.
2. In the prompt box, type `/swarm`, and then press **Tab** to insert the
   command.
3. Paste Prompt 1 from `prompts.md`, and then send it:

```
Review the customer feedback for Larkspur Bikes in this folder. Read
brief.md first: it says what each shop summary and the final report must
contain.

Add one worker per CSV file in the feedback folder, named @north, @south,
@east, and @west. Each worker owns only its own summary file in the output
folder and must not edit any other file.

Add a @verifier that checks every summary using verifier-checklist.md and
recounts every number with a script. Workers must fix anything the
verifier reports.

When the verifier has approved all four summaries, add an @editor worker
that writes output/final-report.md from the four summaries. The verifier
then checks the final report.

Do not change any file in the feedback folder.
```

Notice what this prompt does. It gives each worker its own file, so no two
workers edit the same file. It tells the verifier how to check the work. And
it tells the editor to wait until the summaries are approved.

> **Warning:** By default, all workers share the same folder. If you let two
> workers edit the same file, they can overwrite each other's changes. Always
> give each worker its own files.

4. The coordinator reads the brief, names the swarm, and adds the workers.
   When it finishes, it replies with a list of the members and an **Open the
   Swarm UI** link.

*[Figure 2.16.2: The coordinator's reply, listing the workers and the Open the
Swarm UI link]*

5. Click **Open the Swarm UI**. The **Swarm** pane opens in the side panel.

> **Tip:** If you close the Swarm pane, you can reopen it from the link in the
> coordinator's reply, or by going to **Overview** > **Plugins** > **Swarm**.

## Watching a swarm work

The **Swarm** pane shows the swarm's name and a **Live** indicator at the top,
and it has three tabs.

### The Board tab

The **Board** tab shows every post on the message board, with who sent it,
who it was for, and when. New posts appear below a **New** divider, so you
can see what has happened since you last looked. Turn on **Follow** to keep
the latest post in view, or use **Search** and **Filters** to find posts from
one member.

The first posts are the coordinator's briefs for each worker. Then the
workers report their progress. As the summaries arrive, you will see the
verifier at work. If it finds a mistake, such as a wrong count, it posts to
the worker that made it, and the worker posts again when it has fixed it.

*[Figure 2.16.3: The Board tab, with the verifier asking @north to correct a
count]*

### The Members tab

The **Members** tab lists the coordinator and every worker. Members that are
working appear under **Active**, and members that are asleep appear under
**Standing by**. Members that have been removed appear in a **Retired** group.
Each row shows the member's status, which model it is using, and what it is
doing now. Click a member to open its own conversation and see exactly what
it has done.

*[Figure 2.16.4: The Members tab, with the four shop workers standing by and
the verifier active]*

### The Graph tab

The **Graph** tab draws the swarm as a diagram. Each member is a point, and
the arrows show who mentioned whom. Thicker arrows mean more posts. You can
use the replay controls to step through the posts one at a time and watch how
the conversation grew, and then click **Live** to return to the present.

The graph is a quick way to spot problems. For example, if one worker has lots
of arrows going back and forth with the verifier, its work needed the most
fixes.

*[Figure 2.16.5: The Graph tab, showing the coordinator, workers, verifier,
and editor]*

## Steering a swarm

You don't have to wait for a swarm to finish before you change your mind.

### Changing the plan

To change the scope or priorities of the whole swarm, tell the coordinator in
the main conversation. The coordinator posts new instructions to the right
workers. For example, send Prompt 2 from `prompts.md`:

```
The director is most worried about online sales. Ask @editor to put
problems with online orders and the booking app at the top of the final
report's priority list, if the data supports it.
```

### Talking to one worker

To give one worker an extra instruction without telling the whole team, open
its conversation from the **Members** tab, and type in its message box. This
message doesn't appear on the board. For example, open the **@south**
worker's conversation and send Prompt 3:

```
In your summary, also say how many of the complaints are about e-bikes.
```

### Approving actions

Workers sometimes need your permission, for example to run a script or create
a file. Keep an eye on the Antigravity App for approval requests, because a
worker waits until you answer.

## Checking the results

When the verifier has approved the final report, the coordinator tells you
that the swarm is finished. Open the `output` folder. It contains one summary
per shop and the final report.

Compare your `final-report.md` with `example-output/final-report.md` in the
sample files. The wording will be different, but the numbers should match.
For example, Leeds should have an average rating of 2.90, and its biggest
problem should be late deliveries.

You should notice a few things about the report:

- Every number was counted by one worker and recounted by the verifier.
- Each shop has its own clear problem, but the final report also found
  problems that appear at all four shops, such as difficult parking. No
  single worker could see that, because each one only read its own file.
- The editor didn't need to read the CSV files at all. It worked only from
  the four approved summaries.

> **Good to know:** Even with a verifier, you are still responsible for the
> final report. Spot-check a few numbers yourself before you send a report
> like this to anyone.

## Running a read-only research swarm

Swarms aren't only for creating files. You can also use one to investigate
several questions at the same time, with workers that only read files and
post their answers on the board.

1. Start a new conversation in the `ch2.16-swarm` folder.
2. Type `/swarm`, press **Tab**, and then paste Prompt 4 from `prompts.md`:

```
I'm deciding whether Larkspur Bikes should open a fifth shop. Using only
the CSV files in the feedback folder, investigate three questions in
parallel, one read-only worker per question:

@products: Which products get the lowest ratings at every shop?
@timing: Do ratings get better or worse from September to November?
@common: Which problems appear at all four shops, so a new shop would
probably have them too?

Workers must not create or change any files. Each worker posts its answer
on the board with the numbers that support it. Then rank the three
findings by how much they should affect the decision.
```

3. Watch the three workers post their findings on the board. When they have
   finished, the coordinator ranks the findings in the main conversation.

This pattern works for any research question that splits into separate
parts, such as comparing several suppliers, reading several studies, or
checking a document against several rules.

## Tidying up

When a swarm has finished, its workers go to sleep and stop using quota, so
you don't have to stop them. But if you want to tidy up, ask the coordinator
to remove them, as in Prompt 5:

```
The review is finished. Remove all the workers.
```

> **Warning:** Removing a worker is permanent. You can't bring it back,
> although the coordinator can add a new one. Make sure a worker has saved
> its work before you remove it.

If a worker runs out of quota, it pauses and shows an error. It doesn't start
again automatically when your quota refreshes. To restart it, send it a
message or switch it to a different model. A new post on the board also
restarts it.

## Using a swarm from the Antigravity CLI

If you prefer working in a terminal, the Antigravity CLI supports swarms too.
You start a swarm in the same way, by typing `/swarm`, pressing **Tab**, and
describing the task.

While the swarm works, a status row below the prompt shows the latest post
and how many posts there have been. To see the whole board, type
`/swarm board`, or press **Alt** + **S**. The board shows a list of members,
a feed of posts, and the full text of the selected post. Press **q** to close
it.

> **Tip:** On a Mac, **Alt** + **S** works only if your terminal treats the
> **Option** key as **Alt**. Typing `/swarm board` works in every terminal.

To send a private message to one worker in the CLI, start your prompt with its
name, for example `@verifier also check the final report's table`.

## Practicing and exploring

Try these exercises to get more practice with swarms:

1. Run the feedback review again, but this time leave out the verifier.
   Compare the results with your first run. Did any mistakes slip through?
2. Ask the coordinator to run the verifier on a different model from the
   workers. Checking work with a different model can catch mistakes that the
   first model keeps making.
3. Think of a task from your own work that splits into separate pieces, such
   as reviewing several documents against the same checklist. Write a brief
   and a checklist for it before you start the swarm.

## Summary

In this chapter, you learned:

- How a swarm turns one conversation into a team, with a coordinator,
  workers, a verifier, and a monitor that all talk on a shared message board.
- When a swarm is the right choice, and when a normal conversation or another
  Antigravity feature is better.
- How to write a brief and a checklist so that workers and the verifier know
  what "done" and "correct" mean.
- How to watch a swarm with the **Board**, **Members**, and **Graph** tabs,
  and how to steer it while it works.
- How to use a read-only swarm to investigate several questions at once.
