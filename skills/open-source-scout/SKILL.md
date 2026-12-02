---
name: open-source-scout
description: Before building an unfamiliar feature, search GitHub for open-source projects that solve it and compare their approaches. Use for "search GitHub first", "how do others build this", or any feature this codebase has no precedent for.
---

# Open-source scout

Prior art first. Someone has usually built the unfamiliar feature already, and their tradeoffs are visible in their code and issues.

## Steps

1. **State the feature.** Write what it must do and the constraints that matter here: language, framework, license, and size. Done when you can name what would rule a project out.
2. **Search.** Use `gh search repos`, `gh search code`, and web search. Look at maintained projects and at the libraries this codebase already depends on. Done when you have three to six serious candidates, or you can show the search found none.
3. **Read the approaches.** For each candidate, read the code that does the feature, not only its README. Note the data model, the main tradeoff, its license, its activity, and the open issues that reveal its weak points. Done when each candidate has those five notes with links to the files.
4. **Compare and choose.** Put the candidates side by side. Recommend one: use a library, copy an approach, or build from scratch because nothing fits. Give the reason. Done when the recommendation names the approach this codebase will take and what it borrows from whom.
5. **Start.** Begin the implementation along the chosen approach, crediting borrowed code as its license requires.
