# Quiz

The quiz proves the reader can use the mechanism, not recognise the words. Every answer is typed in the reader's own words: open text, no option buttons, no true/false. Where a question asks them to choose, the choice is worthless without the reason, so the _why_ is required.

## Question kinds

Write a mix of these four. Each question names the section it tests.

- **Decide.** A new scenario and two or more named options: "You're building a log shipper that runs inside the customer's Postgres. Go or Rust?" The reader types their pick, then a required **because** clause. At least half the quiz is decide questions, each set in a scenario the article did not use, so the reader has to transfer.
- **Predict.** Before a figure's next run, ask what will happen: "After 2 minutes with a big cache, what does the Go latency line do?" The reveal is the figure itself.
- **Explain back.** "In two or three sentences, explain to a teammate why `user.age + 1` costs more in Python." Tests the step-by-step walk.
- **Spot it.** Show a short snippet or log and ask what happens when it runs or builds, and why.

## The required why

On a decide question, the submit button stays disabled until the **because** field holds at least 8 words. The placeholder reads "because…". Prompt for the mechanism: "Name what happens under the hood that makes this the right pick."

## Reveal

After the reader submits a question, show its **key points**: two to four short bullets a strong answer names (mechanisms, numbers, the trade). The reader compares their own words against them and may edit and resubmit. Key points never include a bare "correct option": they name the reasons, and a decide question with a defensible other pick says so ("Go also works if… because…").

## Copy answers

The page ends with a "Copy answers" button that copies every question, the reader's pick and because, and their answer, as plain text, so they can paste it back to the agent for grading.

## Grading pasted answers

Grade each answer on the mechanism it names, not the pick:

- **Strong**: names the mechanism and connects it to the scenario's constraint (latency budget, memory limit, who owns the process).
- **Partial**: right mechanism, no link to the scenario; or right link, mechanism named only as a label ("because of the GC") without saying what it does.
- **Missing**: restates the pick, or names a mechanism that does not apply.

A different pick with a strong why is strong. For each partial or missing answer, reply with one follow-up question that points at the gap, rather than the answer. Finish with which sections to reread, by heading.
