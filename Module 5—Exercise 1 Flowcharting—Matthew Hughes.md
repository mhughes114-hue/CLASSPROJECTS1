# Module 5—Exercise 1 Flowcharting—Matthew Hughes

Each diagram uses a single entry and exit. The mainline calls each module in sequence; the five-round loop returns to one condition test. In `checkAnswer()`, each decision is evaluated only after the previous condition succeeds, and all no-credit outcomes converge before the module exit.

## Mainline Logic

```mermaid
flowchart TD
    MStart([Start]) --> HCall[Call housekeeping()]
    HCall --> Loop{questionCounter <= 5?}
    Loop -- Yes --> Ask[Call askQuestion()]
    Ask --> Check[Call checkAnswer()]
    Check --> Increment[questionCounter = questionCounter + 1]
    Increment --> Loop
    Loop -- No --> EndCall[Call endOfGame()]
    EndCall --> MExit([End])
```

## `housekeeping()`

```mermaid
flowchart TD
    HStart([Entry]) --> Init[Set score = 0 and questionCounter = 1]
    Init --> Params[Set QUESTION_COUNT = 5, POINT_VALUE = 200, TIME_LIMIT = 15]
    Params --> Load[Load five question and answer pairs into questionBank]
    Load --> HExit([Return])
```

## `askQuestion()`

```mermaid
flowchart TD
    AStart([Entry]) --> Select[Select prompt and answer key for questionCounter]
    Select --> Present[Display prompt and 15-second limit; start timer]
    Present --> Input[Collect one timed response]
    Input --> Store[Store response and elapsedSeconds; record timeout if time expires]
    Store --> AExit([Return])
```

## `checkAnswer()`

```mermaid
flowchart TD
    CStart([Entry]) --> Time{elapsedSeconds <= 15?}
    Time -- No --> NoCredit[Give no credit]
    Time -- Yes --> Phrase{Response phrased as a question?}
    Phrase -- No --> NoCredit
    Phrase -- Yes --> Accurate{Response matches correct answer?}
    Accurate -- No --> NoCredit
    Accurate -- Yes --> Award[Add $200 to score and confirm award]
    NoCredit --> CExit([Return])
    Award --> CExit
```

The phrasing decision accepts an interrogative opening such as “What is,” “Who is,” “Where is,” “When is,” “Why is,” “How is,” or a corresponding plural form. Each `No` branch stops further checking for the current response; only the `Yes` path through all three decisions awards points.

## `endOfGame()`

```mermaid
flowchart TD
    EStart([Entry]) --> Results[Display that all 5 questions are complete and show final score out of $1000]
    Results --> Close[Display closing message]
    Close --> EExit([End / Return])
```
