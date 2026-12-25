# Visual designer: comparing A, B, C

## Verdict
I would take A: it has the clearest hierarchy (three large numbers with “−” and “=”, the breakdown below them), keeps one frame and one language of cards across all twenty screens, and is the only one whose charts really answer the question (Cars by month with a marker for the usual and a dashed “before the fix”, school fees as a single column that stands out, statement coverage by month). From B I would carry over the calm and the airiness (less text in cards, larger rows when sorting together), the calculation table with a column of operators, and the “was …” labels on numbers that have just changed. From C, direct labels inside the share bars instead of a legend, the coverage bar by month in the “missing statements” state, and the relay stepper for the handover.

## Scores (1 = does not work, 5 = excellent)
| Criterion | A | B | C |
|---|---|---|---|
| Visual hierarchy (what comes first) | 5 | 4 | 3 |
| Typography and numbers | 4 | 4 | 3 |
| Spacing, grid, grouping | 4 | 4 | 4 |
| Colour with meaning, contrast | 4 | 3 | 3 |
| Charts and data visualisation | 5 | 3 | 4 |
| Consistency across screens | 5 | 3 | 3 |
| Keeping to the starting kit (tokens, components) | 4 | 4 | 4 |
| Density and calm of the screen | 3 | 5 | 4 |
| **Overall for your role** | **34 / 40** | **30 / 40** | **28 / 40** |

## By screen

**F0 Map.** A: three columns of cards, coloured scenario badges and paths as rows of chips with arrows; clear, except that the scenario colours (orange, pink) clash with the colours of people and data elsewhere in the app. B: the most readable paths (each scenario its own card with a number in a circle), a legend of shapes at the top. C: four columns plus paths at the bottom, and each card also carries the page’s question; the densest, and the paths in a single row push against the edge.

**F1 Month.** A: the strongest hierarchy: “CZK 171,000 − CZK 116,000 = CZK 55,000” in large type, below it the bar “Where the remaining CZK 55,000 went” with the total on the right, and below that two cards. But the screen is full to the edge (Cars expanded with its payments, and a five-column table); at first glance it asks three questions, not one. B: three cards of equal size with circles “−” and “=”, the breakdown as aligned rows inside the card; the calmest, and the numbers read best, though “What is different” is only one row with a bar and the rest is text. C: one card with three numbers and one bar across the full width (out + left = in); a good idea, but the bar has four colours and needs a legend, the bold subheadings (“as usual”, “CZK 40,000 of it saved”) compete with the large number, and in the Who covered card the number “20 / 000” broke across two lines.

**F2 Missing statements.** A: a warm warning (`warning`) with three numbered steps, numbers replaced with a grey “cannot be added up yet”, coverage from September to November with hatching; clear and not frightening. B: the warning is in neutral grey, not the warning colour, so it does not shout, but it does not stand out from the “Added since last time” row right below it either; “Anna missing” in place of a number is good. C: a yellow warning, with coverage and a dashed empty bar in place of numbers below it; the empty dashed rectangle looks like an unfinished spot, not a message.

**F3 Sorting.** A: a list on the left, payment detail in a panel on the right, a progress indicator at the top; denser, every row is a card on a surface. B: one list with a maximum width, a “no payee name” label in the row, an explanation right under the row; the cleanest. C: tabs with counts and progress at the top right, a row with person and account in the same column; well aligned.

**F4 Fixing on the spot.** A: a column chart of Cars by month with a dashed marker for the usual and a dashed outline “before the fix”, next to the table “What the fix changed” (old in grey → new in bold); the best screen of the whole set. B: a panel over the Overview, changed numbers carry “was CZK 87,160” labels; effective, but the page header shrinks when the panel is open (smaller heading, shifted controls), so the frame changes. C: a large “CZK 10,810” with a grey “CZK 14,300” next to it, a bar with a marker, a confirmation with “CZK 87,160 → 83,670”; clear, but without the context of the months.

**F5 Year.** A: the same template as F1 (the repetition is a strength), with three cards below: a breakdown of spending, income without VAT, Left over by month with September highlighted in orange. But on the same screen orange also means XTB in the bar above. B: three cards as in F1, a breakdown by person in the cards, a table of taxes by type; clear, with no chart over time. C: three numbers, a bar, a By person table without “CZK” (on F1 with it), so two conventions for writing amounts.

**F6 Who covers what.** A: the answer as a sentence in large type, two share bars side by side, the calculation table “paid + sent − received = covered”, transfers and saving at the bottom; clear, but three levels of cards on top of each other are long. B: the same sentence, bars without a card, a calculation table with a column of operators and two blocks (covered from own money, income without VAT) and a grey Total column; the most readable calculation. C: a sentence, bars with labels right inside them (the least legend), a table with “+ 220,000”; clean. White text on `person-1` (magenta) is on the edge of the 4.5 : 1 contrast.
The “missing statements” state: A repeats “waiting for Anna’s statement” and “November missing” in italics eight times, and the table turns into noise. B gives Ben a horizontal dash in place of numbers, which reads as zero or “nothing” (principle 6). C replaces the table with coverage by month, with hatching at Anna and the link “Who covers what for January to October”; visually the best solution for this state.

**F7, F8.** A F7: a list of transfers on the left, “How it will change” with three columns (nothing marked, now, both gifts) on the right; good, only the numbers and percentages on two lines per cell are small. B F7: a radio in a panel, a table with “was” labels; C F7: a switch For the household | Not in a panel, and the row “590,000 · 66% → 570,000 · 63%”. A F8: a table of areas with two-colour bars and next to it a card for the kids with a mini chart of the year where September stands out; you can see the school fees by eye. B F8 and C F8: the kids expanded in a table row; C adds grey mini bars for each child, B a card “Older daughter’s school fees CZK 36,000” next to it.

**F9 Statements.** A: three tiles (Loaded, Waiting, Sorted), a red row for the file error, a coverage grid of 13 months × 3 accounts with hatching and words on the right; the best coverage. B: a coverage bar as a continuous line, with a legend of three states (“statements end” in light blue) and brown-black hatching instead of the yellow used elsewhere; the legend is unnecessary. C: a list of files with their status, two cards, coverage for three months the same as on F2; consistent with F2.

**F10, F11.** A F10: a table with right-aligned fields, “entered by hand” and “from file” labels, a history of entries; clean. B F10: the same, with the “from file” label in purple (`info`) and “by hand” outlined. C F10: numbers in the fields are left-aligned, in the other columns right-aligned; that breaks the axis in the amount columns. F11: A a panel with filters and the summary “Affects 148 payments for CZK 14,860” in a grey block; B a panel with an impact table and the switch “Also overwrite manually sorted”; C three numbered steps on the page (choose, what it affects, move to), the clearest procedure.

**F12 Sorting together.** A: larger type in the rows, a new category panel on the right; readable from a distance too. B: very airy, two rows and an open picker with “Create category”; the most readable for two. C: an expanded row with the new category form inside the list; denser, but everything is in place.

**F13 Handover.** A: the “Anna has the data” state as a blue-violet banner in the page content, locked controls (grey, with a padlock), and “Anna has the data” with a padlock in the menu; the most carefully thought-out read-only display. B: a yellow banner across the whole window above the header, a new element outside the kit, but impossible to miss. C: the Household page with a banner and a stepper Hand over → With Anna → Take back; a clear state, but on one page only.

**F14 One person.** A: the same as F1 without the person control, with an Accounts without statements card in place of Who covered; nothing empty. B: the same as F1; with the people removed, the Money in card has an empty lower half. C: the same; the bar has five segments, and the number “+11 / 500” is broken across two lines.

## Findings by severity

1. [C, F01-1, F14-1] “paid 54,000 − received from Ben 20 / 000”, “on the current account +11 / 500” → an amount broken across a line; the number cannot be read as a whole. → A non-breaking space between the digit groups (U+00A0 or U+202F) in every amount, and no wrapping in the amount column.
2. [A, F05-1] orange for “Ben’s XTB (no statements)” in the bar and orange for September in the “Left over by month” chart on the same screen; [A, F08-1] orange for September again → one colour, two meanings. → Mark outliers with a shade of the same data colour (`data` against `data-soft`) or with a label; keep orange (`chart-2`) for XTB only.
3. [B, F04-1, F07-1, F11-1] the headings “Overview”, “Who covers what” and “Payments” shrink when a panel is open, and the controls shift to the left → the same page has two frames and the eye loses its bearings. → The same page header with and without the panel; the panel only narrows the content.
4. [A, F06-2] “waiting for Anna’s statement” and “November missing” in italics eight times in the table → noise that drowns out the warning’s main message. → In the “missing” state, replace the table with one line in words and a coverage bar by month (as in C F06-2), or one message across the full width of the row.
5. [B, F06-2] a horizontal dash in Ben’s column in place of numbers → a dash in a number column reads as zero or “nothing” and breaks the principle of putting uncertainty in words. → Write it in words (“not shown while Anna’s is missing”) across the whole row.
6. [C, F05-1, F06-1, F08-1 against F01-1] “1,452,000”, “380,000” without “CZK” in tables, with “CZK” in large numbers and cards → two conventions for writing amounts. → Either always “CZK”, or “CZK” only in the column header, and the same way on every screen.
7. [A, F01-1] Cars expanded with its payments, the breakdown bar and a five-column table on one screen → the main month page is full to the edge and lacks the airiness the brief asks for. → Keep the Cars payments collapsed (one row with a bar and the difference, as in B), and simplify the Who covered table to two rows with a bar, as in B F01-1.
8. [C, F01-1] the bar “Living costs · Taxes · Saved · On current accounts” in two blues and two greens, with the labels “CZK 116,000 out” and “CZK 55,000 left” below the axis → the chart needs both a legend and an explanation of where the four segments belong. → A bar only for the breakdown of Left over (as in A), or two colours at most with the label right in the segment.
9. [B, F02-1] “November is not complete yet …” in a grey box, right below it the grey box “2 payments added since last time” → the warning and the information row look the same, and the warning gets lost. Yet on F13-2 B does use a yellow banner. → A warning about missing data always with the `warning` token (as in A F02-1, C F02-1).
10. [C, F10-1] “CZK 410,000” in a field aligned left, “398,000” to the left of it aligned right → the amount column has no single axis. → Align the amount field right, with tabular figures.
11. [B, F09-1] the legend “covered by statements · statements end · gap” and brown-black hatching → three states where two are enough, and hatching that differs from F02-1 (the bar) and from the kit. → Two states (have, missing), hatching with the `warning` token, words next to the row.
12. [A, F03-1, F07-1, F11-1] every list row is a card with a border inside a surface; the highlighted row is a card with a grey background and another card inside (“Similar ones too …”) → cards inside cards, more frames than content. → Separate rows with a line, like a table (B F03-1), and highlight only with the background.
13. [C, F06-1] “Ben 63% · CZK 570,000” in white type on magenta `person-1` → contrast around the 4.5 : 1 limit in small type. → Check it; if it fails, put the label above or below the bar, or make it bolder and larger.
14. [C, all] the frame label “F1” to “F14” in the top right corner at the window edge, and a thin border around the window → it looks cropped. Cosmetic, does not change the function.
15. [B, F14-1] the “Money in” card without the breakdown by person has an empty lower half, while the cards next to it are full → an unbalanced trio. → Let the content set the height of the cards, or put the comparison with the usual into Money in as a row.

## What to carry over

- **B, F06-1:** the calculation table with a column of operators (+, −, =), a line above the total and a grey Total column; put the derivation of income without VAT in the same table. Into A F06-1 in place of the current table.
- **B, F04-1 and F07-1:** small “was CZK 87,160” labels under a number that has just changed; into A F04-1 and F07-1 to complement the “What the fix changed” table, right on the affected numbers on the page.
- **B, F01-1:** the circles “−” and “=” between cards, and the breakdown as aligned label / amount rows; “What is different” collapsed to one row with a bar and a marker. Into A F01-1 for airiness.
- **B, F12-1:** larger rows and only two columns of information when sorting together.
- **B, F03-1:** the list as rows separated by a line in one card instead of cards inside a card.
- **C, F06-1:** the labels “Ben 63% · CZK 570,000” right in the segment of the share bar (with the contrast checked); the legend goes away.
- **C, F06-2:** in the “missing statements” state, instead of a table of words, a coverage bar by month of the year with hatching, and the link “Who covers what for January to October 2026”.
- **C, F11-1:** the bulk move in three numbered steps (Choose payments, What it affects, Move to) with a large “214 payments · CZK 18,460”.
- **C, F13-1:** the relay stepper Hand over → With Anna (now) → Take back; into A F13-2 in place of the list of four steps.
- **C, F08-1:** grey mini bars for each child in the expanded Kids row; in A F08-1 they would unify the table and the kids card.
- **Keep from A:** the template F1 = F5 = F14 (three large numbers, the bar “Where the remaining … went” with the total on the right), the chart of Cars by month with a marker for the usual and the outline “before the fix” (F04-1), the coverage grid by month (F09-1), and the locked controls with a padlock and the state in the menu for “Anna has the data” (F13-1).
