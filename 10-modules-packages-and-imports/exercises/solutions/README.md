# Modules, Packages and Imports — Worked Solution Guide

Use a package root with a deliberate public API, separate domain modules and a thin CLI entry point. Keep main() under the main guard. Run package code with python -m so package context is established.

Break circular imports by moving shared interfaces/constants into a lower-level module. Test import safety in a subprocess to avoid polluted sys.modules state from earlier tests. Verify the built distribution in a clean virtual environment.