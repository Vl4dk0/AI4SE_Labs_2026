# dragon-rider-herald-hall/src/test/java/org/dragonrider/heraldhall

JUnit tests driving the processor with command strings.

## Files

- `AbstractCommandLineTest.java`: base class; builds the processor and captures stdout/stderr.
- `TestConnected.java`: exercises all connected commands, valid and invalid.
- `TestNotConnected.java`: help, list, invalid command and connect cases.
- `ParserTest.java`: commons-cli parsing of `connect` options.
- `AnsiTerminalTest.java`: ANSI enums, `AnsiTerminal.print`, `OSUtil`, and a smoke run of `main` in a thread.

## Notes

- The processor is built from `dragonrider-heraldhall-config.xml`, which does not match the resource file name.
