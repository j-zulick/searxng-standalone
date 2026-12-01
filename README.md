# SearXNG Standalone

Run a self-hosted metasearch service with a browser UI and a JSON API. The starter runs one pinned upstream SearXNG container with DuckDuckGo, Wikipedia, and GitHub engines. Use the same API from scripts, agents, or research applications.

## Run locally

Install Docker with Compose and Python 3. From the repository root, create a local secret on first setup and start the service.

```sh
umask 077
python3 -c 'import secrets; print("SEARXNG_SECRET=" + secrets.token_hex(32))' > .env
docker compose up -d --wait --wait-timeout 90
python3 scripts/check_search.py
```

Open [the local search UI](http://127.0.0.1:8888) or query the API directly.

```sh
curl --fail --get http://127.0.0.1:8888/search \
  --data-urlencode 'q=repo:searxng/searxng' \
  --data-urlencode 'engines=github' \
  --data-urlencode 'format=json'
```

The smoke test expects a GitHub-engine result for `https://github.com/searxng/searxng`. A healthy container can still have upstream failures. Check the smoke test's upstream status and run `docker compose logs --tail=50 search` for diagnostics. Set `STARTER_PORT` in `.env` if port 8888 is busy and pass the resulting base URL to the smoke test. Stop the project with `docker compose down`.

The supplied port mapping is loopback-only. The service configuration has no gateway authentication or rate limiting. Use an SSH tunnel for remote operator access. If other services need network access, place the endpoint behind an authenticated gateway with rate limiting. Keep live secrets in the runtime environment and keep `.env` out of version control.

## Deploy with Komodo

Create a separate Stack on an authorized server. Set the stack name and Compose project to `searxng-standalone`, use **Git repo** as the source, and enter this repository as `owner/repo`. Select the repository root and `compose.yaml`. Pin the release commit when the installed Komodo version supports it. Add a fresh `SEARXNG_SECRET` in Komodo and choose a free loopback host port with `STARTER_PORT`. Deploy the stack, confirm `search` is healthy, and run the same JSON smoke test via an SSH tunnel.

For updates, verify the candidate with the clean-install CI job, record the last known good revision, deploy the new verified revision, and rerun the smoke test. If the deployment itself regresses, restore the last verified revision and rerun the checks.

[Upstream SearXNG](https://github.com/searxng/searxng) · [Search API](https://docs.searxng.org/dev/search_api.html) · [Komodo Compose](https://komo.do/docs/deploy/compose)

## Publication and release

- Check the default branch, relevant PRs, tags, releases, assets, and workflow
  triggers before publishing. Continue matching work. If the requested result
  already exists, verify it and report the existing URL.
- Keep documentation-only changes on the default branch through the normal
  review process. Create a release when requested or when this repository's
  distribution process requires one. Preserve published tags. If a write times
  out, inspect the remote state before retrying.
- Run this repository's required checks on the candidate being delivered.
  Verify the actual user path. Open the rendered docs or demo, or download
  and run the published asset when the task includes a release.
- Lead public examples with the user, their decision, and a working result.
  Label fixtures, recorded observations, and measured outcomes. Link evidence
  for claims, preserve upstream credit, and review public files and assets
  for confidential material and credentials.
