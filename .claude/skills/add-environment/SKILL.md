---
name: add-environment
description: Add a new target environment to maykr (a new `maykr <env>` option with its own countries, company types, statuses, users, etc). Use when the user mentions a new QA/regression/AWS environment.
---

# Add a new environment

An environment is just a module of value lists in `src/maykr/environments/` that `Body` reads through `self.variables.X`.

## Steps

1. Copy the closest existing file, e.g. `variables_deqa21.py` -> `variables_<new>.py`. Keep **every** list name, otherwise `body.py` crashes for this env.

2. Replace the values the user gives you (country, users, groups, statuses, appointment types, ...). For lists the user did not mention, keep the copied values and tell the user which ones are still copied, since IDs/names usually differ per environment.

3. **`src/maykr/main.py`**
   - import the module: `from maykr.environments import ..., variables_<new>`
   - add a member to `Env`: `<short> = "<value>"` (the value is what the user types after `maykr`, e.g. `maykr deqa021`)
   - add `Env.<short>: variables_<new>` to `VARIABLES`

4. Add a usage line to `README.md` if the user wants it.

5. Run the `check-maykr` skill - it runs every environment in `VARIABLES`, so the new one is tested automatically.
