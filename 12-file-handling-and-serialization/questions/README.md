# File Handling and Serialization — Complete Question Bank

## Beginner
1. Text vs binary mode?
2. Why use with?
3. What does pathlib provide?
4. What does encoding control?
5. What does JSON serialize?

## Intermediate
1. Why use newline="" with csv?
2. Compare JSON and pickle.
3. What is buffering?
4. Why does parsing not equal domain validation?
5. Describe temporary-file replacement.

## Advanced
1. Design a crash-aware export strategy.
2. Explain flush vs fsync.
3. Prevent path traversal.
4. Handle malformed UTF-8 and partial records.
5. Define a safe schema migration strategy.

## Output prediction
Text-mode read returns str; binary-mode read returns bytes.

## Scenario
A process crashes halfway through overwriting a configuration file. Design a safer write/replace workflow and explain platform limitations.

See [worked answers](answers-and-explanations.md).