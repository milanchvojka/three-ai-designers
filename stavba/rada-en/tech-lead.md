# Tech lead: comparing A, B, C

## Verdict
I would take A: it is the only one that walked all four scenarios with frames that can be built on today’s model (statements as the truth, decisions in small JSON files). Its numbers do not contradict § 11, and it draws the handover in full, including the check “nothing has changed on my side in the meantime”. From B I would carry over the announced learning with the option “Just this payment” (instead of the exception for Alza that A invents), the “was” rows on changed numbers and the “read-only” banner across the whole window. From C I would take the bulk move preview by payee, creating a category in the row straight with its area and for whom, the loading result by file and the emergency “take the data back without a file”.

## Scores (1 = does not work, 5 = excellent)
| Criterion | A | B | C |
|---|---|---|---|
| Scenario 6 (month) | 5 | 4 | 4 |
| Scenario 2 (year, who covers what) | 5 | 4 | 4 |
| Scenario 1 (cleanup after a year) | 5 | 3 | 4 |
| Scenario 4 (Anna sorts her own) | 4 | 4 | 3 |
| Gaps from § 8 closed | 5 | 4 | 4 |
| Numbers match § 11 | 5 | 3 | 4 |
| Readable for Anna without an explanation | 4 | 4 | 4 |
| The map has room for scenarios 3 and 5 and Petr’s features | 5 | 4 | 4 |
| One person (F14) | 5 | 2 | 3 |
| **Overall for your role** | **4.8** | **3.6** | **3.8** |

## By scenario

### Scenario 6 (once a month)
- **A.** (1) Starts on Month, the default page, and right at the top is the bar “6 payments added since last time … Sort 6 payments”. It is obvious. (2) Sorting 1, fixing Alza 2 (expand Cars, Change category), entering values 1. Around five clicks in all. (3) Gap 3: yes, Left over is broken down into 30,000 + 10,000 + 15,000 + 0, and XTB is among saved. Gap 1: yes (F2: “cannot be added up yet”, a grid of statements, three steps to fix it). (4) Breaks nothing; “What the fix changed” (F4) shows that living costs stayed at 102,000. (5) Yes, the equation “in − out = left” reads itself.
- **B.** (1) Overview, the bar “6 payments added since last time … Anna 4, Ben 2”. Obvious. (2) Just as short; Alza is fixed in a panel next to the Overview (F4), so you see both numbers recalculate at once. (3) Gap 3: yes. Gap 1: yes, plus “Show Ben only”. (4) Money out in F1 is not split by person, only by type; for a month that is enough. (5) Yes, the cards are the cleanest of the three.
- **C.** (1) Month, a bar at the top with Sorting and “Enter as of 30 November” side by side. Obvious. (2) The fix goes through the Cars page with a panel (F4), one step more than B. (3) Gap 3: yes; one bar “where the whole income went” (102 + 14 + 40 + 15 = 171). Gap 1: yes. (4) Nothing. (5) Yes.

### Scenario 2 (the year, who covers what)
- **A.** (1) Year in the menu (F5), then Who covers what (F6). (2) Year → Who covers what → Transfers → mark the gift → back: 4 to 5 steps. (3) Gap 2: yes (the full calculation, transfers with the option “Not for the household”, three states of the calculation in F7). Gap 4: yes (VAT in income, income without VAT, taxes by type). Gap 5: yes (F8, each child, the September column with the school fees). (4) The label “Unexplained: cash withdrawals” claims a cause that § 11 does not give (A admits this in question 17). Only A has the development over time (“Left over by month”) that the scenario’s table asks for. (5) Yes.
- **B.** (1) The Overview switched to 2025, then Who covers what. (2) Similar. (3) Gap 2: yes; the table in F6 also has the rows “income including VAT − VAT paid = income without VAT”, the most transparent calculation of the three. Gap 4: yes. Gap 5: partly, because there is nowhere to set a category’s area and for whom (question 38), and the new category in F12 gets only a kind. (4) The development of the three numbers over time is missing. (5) Yes.
- **C.** (1) Year (F5), Who covers what (F6). (2) Similar. (3) Gap 2: yes. Gap 4: yes (the by-person table in F5). Gap 5: yes (F12 creates a category with its area and for whom). (4) Development over time is missing (question 27). (5) Yes.

### Scenario 1 (cleanup after a year)
- **A.** (1) Statements (F9): “34 of 35 files”, “412 payments”, “82% of the money”, the broken `fio-2026-03.pdf` with a specific way to fix it, a grid of months by account. Exactly what the scenario asks for. (2) Statements → Sort from the largest → Bulk move (a panel with criteria and a preview) → Move → Undo move. (3) Gap 1: yes. Gap 6: yes. (4) Nothing. The preview’s “0 sorted by hand” does not really test the protection, because the selection takes only unsorted payments. (5) Yes.
- **B.** (1) F9 is a monthly load of two more files, not a cleanup after a year: both the state “something did not load” and a large amount of work are missing. (2) The bulk move lives in Payments, and the group is chosen with conditions as chips; it is the only one that clearly carries the scenario’s second example too (sorted groceries over CZK 500). (3) Gap 1: yes. Gap 6: yes. (4) The numbers in F11 contradict § 11 (see findings). (5) Yes.
- **C.** (1) F9 is also a monthly load, but it shows a result for every file, including “already loaded earlier, skipped; nothing was duplicated”. (2) Sorting → Bulk move tab → three numbered steps → confirmation with Undo. (3) Gap 1: yes. Gap 6: yes; the preview by payee is the best of the three. (4) Nothing. (5) Yes.

### Scenario 4 (Anna sorts her own)
- **A.** (1) Sorting with the switch on Anna (F12), or Hand over data in the footer. (2) The handover: Save data for Anna → with Anna → Load data from Anna → Load and continue. It draws all three states. (3) Gap 7: yes; locked buttons with a padlock, the menu item “Anna has the data” and a summary of changes before loading. (4) “Larger type for two” is a new switch without support in the scenario. The promise “it would show both versions side by side, payment by payment” is expensive and unnecessary with a relay. (5) Yes.
- **B.** (1) Sorting with Anna as the person, or Hand over data. (2) Three handover states drawn; the banner across the whole window is the strongest “read-only” signal. (3) Gap 7: yes. (4) Nothing. (5) Yes.
- **C.** (1) Sorting with Anna as the person, or Household. (2) Only the “with Anna” state on Ben’s computer is drawn; neither handing over nor taking back with a summary of changes is drawn, only described in three cards. (3) Gap 7: partly. (4) According to question 26, the “read-only” state is only on Household. (5) Yes.

## Findings by severity

1. [A, B, C, F13] “one password-protected file” → The handover is the most expensive and riskiest part of version 1, and no design says what the package consists of and what it locks. The USB stick will hold all of the household’s raw statements. “Nobody can open it without the password” is a security promise that rests on real encryption (deriving a key from the password, and authenticated encryption), and then a forgotten password cannot be recovered. The “read-only” lock has to apply in the layer that writes the state files, not just in greyed-out buttons. Anna uses Windows, where the app has not run yet. → Proposal: package = state files + statements the other person does not have. Only writing the state is locked; adding statements still works (statements are the truth and do not conflict). On handing over, a fingerprint of the state is saved, and on taking back the app checks that nothing has changed on the giver’s side (A shows this in F13-3). There must be an emergency “take back without a file” with a warning, as C has. Drop A’s “payment by payment” comparison.

2. [C, F14] “Sent to other people CZK 20,000” is in Money out → For one person, C quietly changes the definition of Spending in § 7 (living costs + taxes) and counts a transfer to the other person as spending. This is exactly the kind of change that shifts what counts as spending, and a design should not make it (§ 15). → For one person, either sort the transfer to another person with a category like any other payment, or show it in Left over as an unexplained remainder, but do not redefine Money out.

3. [B, F11-1 and F11-2] “84 payments · CZK 7,950 … January 2025 to November 2026”, “46 payments over CZK 200 left, CZK 21,300 in total” → So the unsorted total is CZK 29,250 for a period that, according to § 11, contains CZK 30,000 without a category for 2025 alone, plus CZK 2,840 for November 2026. An invented number that contradicts the supplied data. → Derive it from § 11 (at least CZK 32,840) or choose a period outside 2025.

4. [B, F14-1] “Statements from all accounts for all of November … Money in CZK 171,000” → A one-person household shows both people’s numbers (question 37 admits it). So the frame does not prove that the calculations work without the other person: what happens to the CZK 20,000 transfer to Anna, to Anna’s income, to “Unexplained”. → Recalculate for Ben’s accounts as A does (121,000 − 49,500 = 71,500).

5. [A, F04-1; B, F04-1; C, F04-1] “This does not sort further payments from Alza; Alza sells all sorts of things” / “Further payments from Alza will go to Gifts too” / “Applies to this payment only” → Three different learning rules. A quietly leaves out one shop, which is a hidden rule nobody will see or be able to switch. C learns only on the Sorting page, not in the panel, so the same category choice behaves differently in two places. B always learns and says so, with the option “Just this payment”. → Take B: one behaviour everywhere, announced, with one way back. Do not introduce a list of “shops that sell everything”.

6. [A, B, C, F1, F5, F10] “XTB (no statements) CZK 10,000” among saved → For a payment from Fio to XTB to count as saving and not spending, an account without statements must carry the other account’s number (or a rule) by which the transfer is recognised. That is a new piece of data in the model that no design draws. Without it, the breakdown of Left over falls apart. → In F10, add “payments to this account” (an account number or payee) to an account without statements, and in F1 say in one sentence how the transfer was recognised.

7. [A, F05-1] “Unexplained: cash withdrawals CZK 8,000” → The unexplained remainder is a balancing figure (left over − saved − change on current accounts), not an established cause. It also absorbs any account whose balance we do not know. → Write “unexplained” with a hint of what may be in it, as B does (“cash withdrawals and the like”). If the balance of a current account is missing, do not calculate the change on current accounts, and say so in words (§ 7).

8. [B, F11-1] “Also overwrite manually sorted” (switch) → Bulk overwriting of manual fixes is the riskiest bulk change. Off by default and Undo are right. But Undo has to be the reverse step on the latest file, not a snapshot, and must refuse if any of the fixes has changed in the meantime. A and C do not draw this protection at all, because they select only unsorted payments. → Keep the switch off. In the preview, show the number of manually sorted payments separately, even when it is not zero.

9. [A, C, F11] selecting only “No category” → Scenario 1’s second example (“groceries over CZK 500 into a new category Food”) needs to select sorted payments too and create the target on the go. Not one frame shows it. C rules it out directly in question 24. → The category criterion must take any category, and the field “Move to” must be able to “Create a category…”.

10. [C, F13-1] “The ‘read-only’ state … is drawn only on Household” → In a relay this is the most important protection against silent overwriting. In C it is missing on the working pages (Sorting, the payment panel). → Take the banner across the whole window from B or the locks on controls from A.

11. [A, F03-1] “You used to put the car park in Cars. Put in Cars” → A suggestion based on similar payments is a new heuristic beyond learning from the payee (A asks about it in question 12). → Do not build it in version 1; learning from the same payee is enough.

12. [C, F09-1] “already loaded earlier, skipped; nothing was duplicated” → The app does not “skip” files: on every scan it reads all of them and merges overlaps by payment id. The text promises a model that does not exist, and for a statement with the same name and different content it would be a lie. → “Overlaps with earlier statements; nothing was duplicated.”

13. [C, F00-1] “To be reimbursed … appears only when the household turns it on” → A new switch in Settings that the brief does not want; Petr’s features only need to be given a place. → Leave the item visible, as today.

14. [A, F07-1] “Counted for the household: 240,000 − 20,000 gifts = CZK 220,000” in the state “now (1 gift)” → The sentence describes the final state, not the current one (230,000). A detail, but in a frame meant to explain the calculation. → Write it from the current state, as B does.

## What to carry over
- **B, F04-1 and F03-1:** announced learning from the payee, “Further payments from Alza will go to Gifts too”, with the button “Just this payment”, the same in Sorting and in the panel. It replaces A’s exception for Alza.
- **B, F04-1 and F07-1:** “was CZK 87,160” labels right on the numbers that moved, and a line on the changed rows of the calculation.
- **B, F13-2:** the banner “Anna has the data … Read-only here” across the whole window with “Load returned data”; it complements A’s locks.
- **B, F06-1:** the rows “income including VAT − VAT paid = income without VAT” in the same table as the covered from own money calculation.
- **B, F02-1:** the button “Show Ben only” in an incomplete month.
- **C, F11-1:** the bulk move preview broken down by payee (Kavárna Místo 38 payments…), so that you can see exactly what will move.
- **C, F12-1:** creating a category in the row straight with Area, For whom and Shared | Personal, so that the new category counts correctly in F8 at once.
- **C, F09-1:** a list of files with a result and a period for each (with the text about overlaps corrected, finding 12).
- **C, F13-1:** the warning “If Ben took the data back without Anna’s file…” as an emergency route when the USB stick is lost.
- **C, F04-1:** the sentence about the origin, “previously Cars (from the bank’s category)”, in the payment panel.
