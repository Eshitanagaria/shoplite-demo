# ShopLite (demo)

A tiny shopping cart app with **intentional bugs**, made for testing issue-triage tools.
Do not use this code in real projects.

## Run
    python main.py

## Create the issues
Needs the [GitHub CLI](https://cli.github.com), logged in with `gh auth login`.

    python create_issues.py YOUR_USERNAME/shoplite-demo

Add `--labels` to also apply labels. Run it once: a second run creates duplicates.
