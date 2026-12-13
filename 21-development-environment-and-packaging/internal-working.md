# Packaging Internals and Build Lifecycle

Build frontends such as pip invoke a backend specified by pyproject.toml. The backend creates distribution artifacts; installers then place package files and metadata into the environment. Import package names do not always match distribution names.

Editable installs expose source code during development through backend-specific mechanisms; they are not identical to a regular wheel installation. Wheels contain built files and metadata; sdists require a build step.

References: [Packaging user guide](https://packaging.python.org/en/latest/), [venv](https://docs.python.org/3.12/library/venv.html), [PEP 517](https://peps.python.org/pep-0517/), [PEP 621](https://peps.python.org/pep-0621/).