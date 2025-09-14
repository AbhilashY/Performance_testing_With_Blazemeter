# BlazeMeter + JMeter + Taurus Starter (with Sample API & CI/CD)

A hands-on starter kit to **learn performance testing** end-to-end:
- Minimal **Flask REST API** to test
- **JMeter** script (`.jmx`) for realistic flow
- **Taurus** configs for local & BlazeMeter cloud runs (with **pass/fail** gates)
- **CI/CD** examples: GitHub Actions, GitLab CI, Jenkins

---

## 0) Prereqs

**Local (Windows, macOS, Linux):**
- Python 3.10+
- Java 8+ (for JMeter)
- Docker (optional, but handy)
- JMeter (optional if you use Taurus auto-install)
- Taurus (`pip install bzt`) or use Docker image `blazemeter/taurus`

**Ports**
- API runs on `http://127.0.0.1:8000` by default

---

## 1) Run the Sample API

### Option A: Local Python
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -r app/requirements.txt
python app/app.py
```

### Option B: Docker Compose
```bash
docker compose up --build
```
Check health:
```bash
curl http://127.0.0.1:8000/health
# {"status":"ok"}
```

---

## 2) Run JMeter by CLI (non-GUI)

> GUI is for building scripts; **CLI is for load**.

Generate JTL + HTML report:
```bash
jmeter -n -t tests/performance/basic_test.jmx -JBASE_URL=http://127.0.0.1:8000 -l results.jtl -e -o html-report
```
Open `html-report/index.html`

You can override load via properties:
```bash
jmeter -n -t tests/performance/basic_test.jmx -JBASE_URL=http://127.0.0.1:8000 -Jusers=100 -Jramp=30 -Jloops=2 -l results.jtl
```

---

## 3) Run with Taurus (local)

```bash
bzt tests/performance/taurus-local.yml -o scenarios.basic.properties.BASE_URL=http://127.0.0.1:8000
```
**Pass/Fail gates** are enabled (p95, error%, avg-rt). The process exits non‑zero on failure so pipelines can fail appropriately.

Artifacts land under `./artifacts` (console log, KPIs, JTL, etc.).

---

## 4) BlazeMeter Cloud (optional but recommended)

1. Create a free BlazeMeter account and get **API key + secret**.
2. Put the token in `~/.bzt-rc`:
   ```yaml
   modules:
     blazemeter:
       token: YOUR_API_KEY:YOUR_API_SECRET
   ```
3. Ensure your API is reachable from the cloud (public/LB) or use a **Private Location**.
4. Run:
   ```bash
   bzt tests/performance/taurus-cloud.yml
   ```
   Your run will appear in the BlazeMeter UI with dashboards and trends.

---

## 5) CI/CD Examples

### GitHub Actions
- Workflow file: `.github/workflows/perf-test.yml`
- It:
  - Installs Taurus
  - Boots the sample API
  - Runs `bzt` with pass/fail gates
  - Uploads artifacts
- (Optional) Add secret **BZM_TOKEN** (`apiKey:apiSecret`) to publish to BlazeMeter (stored in `~/.bzt-rc`).

### GitLab CI
- Pipeline: `.gitlab-ci.yml`
- Uses `blazemeter/taurus` image; starts API in a helper container; runs Taurus and keeps artifacts.

### Jenkins
- Pipeline: `Jenkinsfile`
- Stages: checkout → start API → run Taurus → archive artifacts.

---

## 6) Customize Your Learning

- **Data variation**: edit `tests/performance/data/users.csv` and add more rows.
- **Load shape**: tweak `concurrency`, `ramp-up`, `hold-for` in Taurus YAMLs.
- **Assertions**: add more JMeter `Response Assertion` / extractors as needed.
- **SLOs**: change `pass/fail` criteria to match your performance budgets.

---

## 7) Common Commands

**Health check**:
```bash
curl -s http://127.0.0.1:8000/health | jq .
```

**Create a user**:
```bash
curl -s -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d '{"name":"Neo","email":"neo@matrix.io"}' | jq .
```

**List users**:
```bash
curl -s http://127.0.0.1:8000/users | jq .
```

**Get by id**:
```bash
ID=$(curl -s -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d '{"name":"Trinity","email":"t@matrix.io"}' | jq -r .id)
curl -s http://127.0.0.1:8000/users/$ID | jq .
```

---

## 8) Troubleshooting

- **HTML report generation**: ensure you pass `-l results.jtl -e -o html-report` when running JMeter.
- **Token safety**: never commit API keys. Use `~/.bzt-rc` or CI secrets.
- **Behind firewall**: use BlazeMeter **Private Locations** or expose your app via a test LB.
- **Exit codes in CI**: Taurus + pass/fail makes pipelines fail on poor performance.

---

Happy testing! 🚀
