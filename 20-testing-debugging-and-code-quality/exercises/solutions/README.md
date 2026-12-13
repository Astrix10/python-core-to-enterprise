# Testing and Quality — Worked Solution Guide

Use unittest or pytest consistently. Arrange inputs, act once and assert observable outcomes. Test invalid inputs with assertRaises and verify state remains correct after failure. Use temporary directories for filesystem integration tests and inject clocks/random sources instead of patching global time.

Patch the name looked up by the system under test. Prefer fakes for simple dependencies and reserve mocks for interaction contracts at true boundaries. Review coverage gaps and assertion strength rather than targeting a percentage alone.