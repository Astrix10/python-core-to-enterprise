# Modules, Packages and Imports — Complete Question Bank

## Beginner
1. What is a module?
2. Compare import and from-import.
3. What does the main guard do?
4. What is a package?
5. What is sys.path?

## Intermediate
1. Explain sys.modules caching.
2. Diagnose a circular import.
3. Compare absolute and relative imports.
4. Explain namespace packages.
5. Why should imports avoid side effects?

## Advanced
1. Describe finder and loader responsibilities.
2. Design an acyclic package dependency graph.
3. Explain reload and stale-reference caveats.
4. Design a CLI and library API in one package.
5. Explain why sys.path mutation is a fragile fix.

## Output prediction
A module-level print normally executes once per interpreter session for repeated ordinary imports due to module caching.

## Scenario
Tests pass when a file is run directly but fail under python -m. Diagnose package context and import assumptions.

See [worked answers](answers-and-explanations.md).