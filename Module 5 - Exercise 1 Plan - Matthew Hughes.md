# Module 5 - Exercise 1 Plan - Matthew Hughes

## Jeopardy Game: Structured Program Plan

### Purpose and rules

The program is the **Moderator**; the user is the **Contestant**. The Moderator presents five questions, one at a time. Each question is worth **$200**, and the Contestant has **15 seconds** to respond. To receive credit, the response must arrive within the time limit, be phrased as a question (for example, **“What is …?”** or **“Who is …?”**), and match the stored correct answer. Award $200 only when all three conditions are met. The maximum score is $1,000.

For consistent checking, the program trims surrounding whitespace and compares without regard to letter case. The question-form check requires an accepted interrogative opening (such as “what is,” “who is,” “where is,” “when is,” “why is,” “how is,” or the corresponding plural forms). The answer itself is checked against the answer key for the current question. Each question is counted once, including a late or incorrect response.

### Program data

- `questionCounter`: number of the current question; starts at 1.
- `score`: dollars earned; starts at $0.
- `questionBank`: five prompts with their corresponding correct answers.
- `currentQuestion`, `correctAnswer`, `contestantResponse`: current round data.
- `elapsedSeconds`: time taken to submit the current response.
- Constants: `QUESTION_COUNT = 5`, `POINT_VALUE = 200`, `TIME_LIMIT = 15`.

### Mainline sequence

1. Call `housekeeping()` once to initialize the game and its data, including setting `questionCounter` to 1.
2. Test the loop condition `questionCounter <= QUESTION_COUNT`.
3. While the condition is true, call `askQuestion()` and then `checkAnswer()` exactly once for the current question. Increment `questionCounter` once after checking the response, then return to the loop condition.
4. When the loop condition is false, call `endOfGame()` once.

This uses sequence for the ordered module calls, selection for the loop condition and answer checks, and iteration for the five rounds. There are no jumps, repeated tests of the same condition, or duplicated round logic.

### Module breakdown

#### `housekeeping()`

**Purpose:** Prepare shared game data before play begins.

1. Set `questionCounter` to 1 and `score` to $0.
2. Set the game constants: five questions, $200 per question, and 15 seconds per response.
3. Load the five question-and-answer pairs into `questionBank`.
4. Return to the mainline.

#### `askQuestion()`

**Purpose:** Run one response round and collect its data.

1. Select the prompt and answer key at `questionCounter` from `questionBank`.
2. Display the prompt and the 15-second limit.
3. Start timing as the prompt is presented; collect one contestant response using a timed input operation.
4. Store the response and its elapsed time. If the time expires without a complete response, store the timeout outcome and elapsed time so `checkAnswer()` can reject it.
5. Return to the mainline. This module does not score the response.

#### `checkAnswer()`

**Purpose:** Apply the rules in a single, nested decision sequence and award credit at most once.

1. **Time selection:** Is `elapsedSeconds <= TIME_LIMIT`? If no, give no credit and finish checking this round. If yes, continue.
2. **Question-phrasing selection (nested inside the timely branch):** Does the normalized response begin with an accepted interrogative phrase? If no, give no credit and finish. If yes, continue.
3. **Accuracy selection (nested inside the correctly phrased branch):** Does the normalized response match the current answer key? If yes, add `POINT_VALUE` to `score` and confirm the award. If no, give no credit.
4. Return to the mainline. Each failed condition ends this round's evaluation; later checks are not performed after an earlier failure.

#### `endOfGame()`

**Purpose:** Present the final result after all rounds are complete.

1. Display that all `QUESTION_COUNT` questions are complete and show the final `score` out of $1,000.
2. Display a closing message.
3. Return/end the program.

### Structured-logic safeguards

- Every module has one entry and one exit; modules return to their caller rather than jumping into another module.
- The round loop is controlled only by `questionCounter <= QUESTION_COUNT`; the current-question counter starts at 1 and advances exactly once per round.
- Answer validation is nested in the required order: time, question phrasing, then accuracy.
- All failed validation paths converge on the no-credit outcome; only the fully valid path adds $200.
- Initialization and final reporting occur once, outside the question loop.
