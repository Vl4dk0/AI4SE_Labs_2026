# dragon-rider-core/src/main/java/org/dragonrider/strategy/el

Strategy that evaluates a boolean expression over other features' states.

## Files
- `ExpressionFlipStrategy.java` - parameter `expression`; evaluates it against all features of the store.
- `ExpressionParser.java` - parses feature ids combined with `|`, `&`, `!` and parentheses (spaces removed).
- `ExpressionNode.java` - expression tree; `evalue(Map<String,Boolean>)`.
- `ExpressionOperator.java` - enum `OR`, `AND`, `NOT`.
- `package-info.java` - package Javadoc.

## Notes
- An `expression` entry in the `ToggleContext` overrides the configured one.
- Expressions are cached in static maps keyed by feature name, shared by all instances in the JVM.
- Each evaluation reads all features and evaluates the strategy of every enabled non-expression feature; features using this strategy count only by their enable flag.
- Unknown feature ids evaluate to `false`.
