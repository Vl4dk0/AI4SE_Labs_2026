# dragon-rider-herald-hall/src/main/java/org/dragonrider/heraldhall/ansi

ANSI escape code support used for all console output.

## Files

- `AnsiTerminal.java`: static helpers (`setup`, `foreGroundColor`, `textAttribute`, `print`, color shortcuts, `logInfo`/`logWarn`/`logError`); uses jansi `AnsiConsole` on Windows, `System.out` elsewhere.
- `AnsiConstants.java`: escape prefix, separator, postfix.
- `AnsiForegroundColor.java`, `AnsiBackGroundColor.java`, `AnsiTextAttribute.java`: enums of ANSI codes.
- `package-info.java`: package declaration.
