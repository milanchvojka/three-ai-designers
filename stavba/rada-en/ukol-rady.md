# The task for a panel member: a blind comparison of three designs

You are a member of a panel comparing three designs for the screens of the Finance Inspector app (version 1, household money). The designs are labelled **A**, **B** and **C**. You do not know who drew them or with what, and you are not to find out.

## What you read (and nothing else)

1. Your role: the file with the role description named in your assignment.
2. The design brief (the Czech part). The key sections are § 4 (scenarios and step tables), § 7 (numbers), § 8 (gaps 1 to 7), § 9 (principles), § 10 (constraints), § 11 (sample data), § 12 (frames F0 to F14 and each one’s question) and § 14 (how we compare).
3. The designs: folders A, B and C. Each folder has images of the screens (PNG 1280 × 800) and `texty.md` with the designer’s descriptions and questions. Look at **every image** (the Read tool can display PNG), not just the texts.

**Do not read anything else:** no source files of the designs, nothing outside the design folders, no version history, nothing from the tools’ repositories or from handovers, no screenshots of today’s app, no scenarios. If you found out somewhere what a design was made with, the comparison would lose its point.

## How you judge

You look through the eyes of your role. Do not get held up by small things (a pixel, a shade); look for what has the biggest impact on the person and on the decision. The number of findings is up to you. If something is missing or cropped in a design, say so, but do not treat it as the main thing unless it changes whether the screen works.

Walk through the scenarios in the order **6, 2, 1, 4**, step by step (the tables in § 4), and answer for each design:
1. Where does the person start, and is it obvious?
2. How many steps to the goal?
3. Is the gap from § 8 closed? yes / partly / no
4. Does anything break § 7, § 9 or § 10?
5. Can Anna read it without an explanation?

Then, overall for the design:
- does the map (F0) have room for scenarios 3 and 5 and Petr’s features without a rework?
- does it make sense for one person (F14)?
- do the numbers add up and match § 11? (recalculate at least the main numbers in F1, F5, F6)
- how many questions did the design leave open, and how sensibly did it decide the rest? Invented numbers that the brief does not give are not an error if they are admitted; if they are not admitted or contradict § 11, they are.

## Output

Write the whole output to a file named after your role in this form, in Czech, without em dashes, without meta-comments:

```
# <Role>: comparing A, B, C

## Verdict
Three sentences: which design you would take, why, and what to carry over from the others.

## Scores (1 = does not work, 5 = excellent)
| Criterion | A | B | C |
|---|---|---|---|
| Scenario 6 (month) | | | |
| Scenario 2 (year, who covers what) | | | |
| Scenario 1 (cleanup after a year) | | | |
| Scenario 4 (Anna sorts her own) | | | |
| Gaps from § 8 closed | | | |
| Numbers match § 11 | | | |
| Readable for Anna without an explanation | | | |
| The map has room for scenarios 3 and 5 and Petr’s features | | | |
| One person (F14) | | | |
| **Overall for your role** | | | |

## By scenario
Briefly, scenario by scenario, answers to questions 1 to 5 for A, B, C.

## Findings by severity
Numbered, the most serious first. Each one: [design, image file] “quote from the screen or text” → problem → proposal.

## What to carry over
Specific solutions from the designs that the winner should take (design, file, what exactly).
```

In your reply (outside the file), write only the verdict and the line “Overall for your role”.
