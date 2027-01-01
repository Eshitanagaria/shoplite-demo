import json
import subprocess
import sys
import time
from pathlib import Path


def gh(*args):
    result = subprocess.run(["gh", *args], check=True, capture_output=True,
                            text=True, encoding="utf-8")
    return result.stdout.strip()


def main():
    args = [a for a in sys.argv[1:] if a != "--labels"]
    use_labels = "--labels" in sys.argv
    if len(args) != 1:
        sys.exit("Usage: python create_issues.py OWNER/REPO [--labels]")
    repo = args[0]
    path = Path(__file__).with_name("issues.json")
    issues = json.loads(path.read_text(encoding="utf-8"))

    if use_labels:
        for label in sorted({l for i in issues for l in i["labels"]}):
            gh("label", "create", label, "--repo", repo, "--force")

    for issue in issues:
        cmd = ["issue", "create", "--repo", repo,
               "--title", issue["title"], "--body", issue["body"]]
        if use_labels:
            for label in issue["labels"]:
                cmd += ["--label", label]
        url = gh(*cmd)
        print(url)
        for comment in issue["comments"]:
            gh("issue", "comment", url, "--body", comment)
        time.sleep(2)  # avoid GitHub rate limits


if __name__ == "__main__":
    main()
