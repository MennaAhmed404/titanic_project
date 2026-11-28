# Titanic: Rescue Rules and Dataset Summary

A short and simple summary of how people were rescued when the Titanic sank in 1912, and a guide to the columns in the Titanic dataset.

---

## Table of Contents

1. [Rescue Rules in 1912](#rescue-rules-in-1912)
2. [Women and Children First](#1-women-and-children-first)
3. [First Class Priority](#2-first-class-priority)
4. [Lifeboats Launched Half Empty](#3-lifeboats-launched-half-empty)
5. [The Old British Lifeboat Law](#4-the-old-british-lifeboat-law)
6. [Dataset Columns](#dataset-columns)

---

## Rescue Rules in 1912

The rescue and evacuation rules on the Titanic were based on:

- Old sea laws
- The customs of the time
- Decisions made by the captain and crew

---

## 1. Women and Children First

- **Not a written law.** It was an "honor protocol", a custom used in emergencies.
- **Two sides, two ways of applying it.** This explains why survival rates were different on each side of the ship.

| Side | Officer | How the rule was used |
|------|---------|-----------------------|
| Port (left) | Lightoller | Strict: **"women and children only"**. No men were allowed on, even if seats were empty. |
| Starboard (right) | Murdoch | Flexible: **"women and children first"**. Men could board if no women or children were nearby and seats were empty. |

---

## 2. First Class Priority

- **Class difference:** There was no official order to save the rich first, but the ship's layout made it happen.
- **Geographic barriers:**
  - Gates and corridors kept third class passengers (lower decks) apart from other passengers.
  - These gates opened late, and reaching the top deck was hard.
  - So first class passengers had a much better chance to survive.

---

## 3. Lifeboats Launched Half Empty

- **Fear of breaking:** The crew did not fully trust the davits (the cranes that lower lifeboats into the water).
- They thought a boat carrying **65 people** (full capacity) could break while hanging in the air.
- **Result:** The first lifeboats left almost empty. One boat left with only **12 people** out of **40** seats.

---

## 4. The Old British Lifeboat Law

- **Not enough boats:** White Star Line followed the British Trade Law of **1894**.
- This law set the number of lifeboats by the **ship's weight (tonnage)**, not by the number of passengers.
- **Result:** The Titanic had only **20 lifeboats**. That was enough for about **half** of the people on board.
- Even so, the ship fully followed the British law of that time.

---

## Dataset Columns

Columns in the Titanic dataset:

| Column | Meaning |
|--------|---------|
| `Survived` | The **target** variable (0 = No, 1 = Yes) |
| `Pclass` | Ticket class (1st = Upper, 2nd = Middle, 3rd = Lower) |
| `Sex` | Male or Female |
| `Age` | Fractional values for infants, whole numbers otherwise |
| `SibSp` | Number of siblings/spouses aboard |
| `Parch` | Number of parents/children aboard |
| `Fare` | The price paid for the ticket |
| `Embarked` | Port of embarkation (C, Q, S) |

---

## Key Takeaways

- Women and children had a higher chance of survival (see `Sex` and `Age`).
- First class passengers had a higher chance of survival (see `Pclass` and `Fare`).
- There were too few lifeboats, and many left half empty.
- These historical facts explain the patterns we see in the dataset.
