# Maintainer checklist
## Each release
- Verify tests and end-to-end browser CI; investigate failures, do not disable assertions just to obtain a passing badge.
- Build the standalone HTML deterministically; review diffs and the public package allowlist.
- Publish accurate release notes, test results and known limitations; keep prerelease labels until sufficient validation.
- Run dependency review and address reproducible security issues; no claim of independent audit.
- Use only synthetic fixtures or openly licensed, independently verified examples. Never commit research data, backups, prompts, keys, or personal documents.

## Community
Invite researchers to try the published-article exercise, submit voluntary anonymous feedback without research material, and report real reproducible bugs. Respond to actual issues and credit contributions after consent. Do not buy, manufacture, or promise stars, downloads, endorsements or participation.

## Research software archiving
The repository includes CITATION.cff and a software-description draft. Once the tagged version and contributors are confirmed, connect the repository to an appropriate repository archive such as Zenodo, review metadata and accessibility, then deposit a release and record the actual DOI. No DOI or journal acceptance is claimed until issued.

## Open-source support
A future application update should demonstrate true maintainer responsibilities: release testing, code review, regression prevention, accessibility, issue triage, dependency maintenance and contributor documentation. Include only observed adoption and actual test results. No paid subscription acceptance is guaranteed.
