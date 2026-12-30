# STE Side-by-Side Examples

> **Disclaimer:** This document is an independent, open-source reference inspired by the widely known principles of ASD-STE100 (Simplified Technical English). It is not affiliated with, endorsed by, or certified by ASD or STEMG. It does not reproduce the official ASD-STE100 specification text or its controlled dictionary. For the official standard (free on request), visit [https://www.asd-ste100.org/](https://www.asd-ste100.org/).

Each scenario compares four styles:
- **Before (Normal AI Prose):** Typical conversational or corporate AI output.
- **Caveman:** Ultra-compressed telegraphic fragments (saves tokens, drops articles).
- **STE Standard:** Clear, complete grammar, active voice, ≤ 25 words descriptive / ≤ 20 words procedural, consistent terms.
- **STE Strict:** Tightest single-idea STE sentences with explicit steps and minimal ambiguity.

Word counts in brackets (`[12w]`) count prose tokens inside the sentence and exclude step numbers and labels (`WARNING:`, `CAUTION:`, `NOTE:`). Inline code tokens count as 1 word, matching Section 8 of `rules-reference.md`.

---

## 1. React Re-Render Debugging Explanation

### Before (Normal AI Prose)
> The reason your child component is experiencing unnecessary re-renders is due to the fact that you're currently defining an inline arrow function inside the parent's JSX render path. Consequently, every single time the parent component re-renders, JavaScript allocates a brand-new function reference in memory, which subsequently causes React's shallow equality check to evaluate the prop as having changed—even though the underlying behavior is completely identical. In order to mitigate this issue, you should consider wrapping the callback in `useCallback` or alternatively hoisting it outside of the component if it doesn't rely on local state or props.

### Caveman
> Inline fn in parent JSX = new ref each render. Shallow prop check fails, child re-renders. Wrap in `useCallback` or hoist outside component if no state/props needed.

### STE Standard
> The child component renders again because the parent creates a new inline function on each render. `[16w]` JavaScript gives each new function a different reference in memory. `[10w]` React compares the old prop reference with the new reference and sees a change. `[14w]` As a result, React renders the child component again even when its logic stays the same. `[16w]`
>
> Wrap the handler in `useCallback` to keep the same reference. `[10w]` If the handler does not use state or props, move it outside the component. `[14w]`

### STE Strict
> The parent creates a new inline function on each render. `[10w]` The new function has a new reference in memory. `[9w]` React sees a different prop reference and renders the child again. `[11w]`
>
> 1. If the handler does not use state or props, move it outside the component. `[14w]`
> 2. If the handler uses state or props, wrap it in `useCallback`. `[11w]`

**Rules Applied:** Removed `due to the fact that`, `consequently`, `subsequently`, `in order to`, `mitigate`, and `identical`. Kept complete articles (`the`, `a`). Split one 50-word sentence into crisp active statements (≤ 16w) and condition-first steps (≤ 14w).

---

## 2. Database Migration with Irreversible Data-Loss Warning (`CAUTION:`)

### Before (Normal AI Prose)
> To proceed with upgrading the user service schema, go ahead and run the migration script using the CLI. You'll also want to ensure you've confirmed the final row count matches expectations afterwards. Just as a heads-up, this migration permanently drops the `legacy_profiles` table, so it's definitely a good idea to make sure you have a fresh backup of production before kicking anything off.

### Caveman
> Back up prod DB first. Migration drops `legacy_profiles` forever. Run CLI migrate script, check row count matches.

### STE Standard
> **CAUTION:** Back up the production database before you run this migration. `[10w]` The migration deletes the `legacy_profiles` table and cannot restore its data. `[11w]`
>
> 1. Create a backup of the production database. `[7w]`
> 2. Run the migration script with the CLI. `[7w]`
> 3. Make sure that the final row count matches the expected value. `[11w]`

### STE Strict
> **CAUTION:** Back up the production database before you start step 2. `[10w]` Step 2 permanently deletes the `legacy_profiles` table. `[7w]`
>
> 1. Back up the production database. `[5w]`
> 2. Run `db-cli migrate`. `[2w]`
> 3. Compare the final row count with the expected value. `[9w]`

**Rules Applied:** Moved the buried "heads-up" to a `CAUTION:` *before* the destructive step (command/condition + consequence). Replaced `proceed with`, `ensure`, `confirm`, and `kicking anything off`. Every step has one clear imperative action.

---

## 3. Security / Credential Handling Warning (`WARNING:` + Procedural Steps)

*Context: A field telemetry gateway controls motorized valves in a test bay. A leaked credential allows unauthorized remote commands that could injure technicians near the hardware.*

### Before (Normal AI Prose)
> Unfortunately, an API credential for the test-bay gateway appears to have been accidentally committed to the repository. Since unauthorized actors could potentially actuate the motorized valves while personnel are standing inside the bay, you should urgently rotate the credential, purge it from git history, and notify the site safety lead once everything has been verified to be locked down.

### Caveman
> Gateway API key leaked in git. Attackers can move bay valves = injury risk. Rotate key now, scrub git history, ping safety lead, verify lockdown.

### STE Standard
> **WARNING:** Revoke the leaked API key immediately. `[6w]` Unauthorized users can send commands to the motorized valves and injure staff in the bay. `[15w]`
>
> 1. Revoke the leaked API key in the gateway console. `[9w]`
> 2. Create a new API key and store it in the secret manager. `[12w]`
> 3. Remove the leaked key from the git history. `[8w]`
> 4. Make sure that the gateway rejects requests with the old key. `[11w]`
> 5. Tell the site safety lead that the key rotation is complete. `[11w]`

### STE Strict
> **WARNING:** Revoke the leaked API key before you resume bay tests. `[10w]` An exposed key allows remote valve movement and can cause serious injury. `[12w]`
>
> 1. Revoke the leaked key in the gateway console. `[8w]`
> 2. Create a new key in the secret manager. `[8w]`
> 3. Update the gateway with the new key. `[7w]`
> 4. Delete the leaked key from git history. `[7w]`
> 5. Test the old key and make sure that the gateway rejects it. `[12w]`
> 6. Tell the site safety lead that step 5 passed. `[9w]`

**Rules Applied:** Used `WARNING:` correctly for real personal-injury risk, placed *before* the procedural steps. Eliminated passive voice (`appears to have been accidentally committed`), hedging (`potentially`), and vague verbs (`notify`, `verify`). Notice how STE Strict splits key creation and gateway update into separate numbered steps.

---

## 4. API Troubleshooting / Error Diagnosis (`NOTE:` + Descriptive + Procedural)

### Before (Normal AI Prose)
> If you're noticing HTTP 429 responses coming back from the search endpoint, this typically indicates that your client is exceeding the per-minute request quota. Don't forget to check the `Retry-After` header! Also, note that the free tier caps usage at 60 requests per minute, whereas enterprise plans have substantially higher limits. In order to resolve this, you'll want to implement exponential backoff and verify whether any tight loops are accidentally hammering the endpoint.

### Caveman
> HTTP 429 = rate limit hit (free tier: 60 req/min). Check `Retry-After` header. Add exponential backoff. Kill tight retry loops.

### STE Standard
> An HTTP 429 response shows that your client exceeded the request limit. `[12w]` The server rejects extra requests until the rate-limit window resets. `[10w]`
>
> **NOTE:** The free plan allows 60 requests per minute. `[8w]` Enterprise plans allow higher limits. `[5w]`
>
> 1. Read the `Retry-After` header in the HTTP 429 response. `[9w]`
> 2. Wait for the number of seconds shown in that header. `[10w]`
> 3. Add exponential backoff to your retry logic. `[7w]`
> 4. Inspect your code for loops that send repeated requests. `[9w]`

### STE Strict
> An HTTP 429 response shows a rate-limit error. `[8w]` Your client sent too many requests in one minute. `[9w]`
>
> **NOTE:** The free plan allows 60 requests each minute. `[8w]`
>
> 1. Read the `Retry-After` header in the error response. `[8w]`
> 2. Wait for the time shown in that header. `[8w]`
> 3. Add exponential backoff to the client. `[6w]`
> 4. Remove any loop that sends duplicate requests. `[7w]`

**Rules Applied:** Kept the `NOTE:` purely factual with **zero instructions** (the instruction to read `Retry-After` moved to step 1). Replaced `indicates`, `whereas`, `in order to`, `implement`, `verify`, and the idiom `hammering the endpoint`.

---

## 5. Cloud / Docker Deployment Runbook

### Before (Normal AI Prose)
> Prior to rolling out the updated payments container to production, make sure you've built and tagged the image with the current commit SHA and pushed it to the container registry. Next, update the Kubernetes deployment manifest and kick off the rollout. Keep an eye on the readiness probe; if it fails to turn green within two minutes, you'll need to roll back right away so that customer traffic isn't adversely impacted.

### Caveman
> Build + tag image with commit SHA, push to registry. Update k8s manifest, deploy. Watch readiness probe; fail > 2 min = rollback immediately.

### STE Standard
> Complete these steps to deploy the updated payments container to production. `[11w]`
>
> 1. Build the container image and tag it with the commit SHA. `[11w]`
> 2. Push the tagged image to the container registry. `[8w]`
> 3. Update the image tag in the Kubernetes deployment manifest. `[9w]`
> 4. Apply the manifest to start the rollout. `[7w]`
> 5. Monitor the readiness probe for 2 minutes. `[7w]`
> 6. If the readiness probe fails after 2 minutes, run the rollback command. `[12w]`

### STE Strict
> 1. Build the container image. `[4w]`
> 2. Tag the image with the commit SHA. `[7w]`
> 3. Push the image to the container registry. `[7w]`
> 4. Change the image tag in the Kubernetes manifest. `[8w]`
> 5. Apply the manifest to start the rollout. `[7w]`
> 6. Wait up to 2 minutes for the readiness probe to pass. `[11w]`
> 7. If the readiness probe fails, run `kubectl rollout undo`. `[7w]`

**Rules Applied:** Replaced `prior to`, `rolling out`, `kick off`, `keep an eye on`, `turn green`, and `adversely impacted`. Removed the semicolon (`;`). Placed the condition first in step 6/7 with a comma.

---

## 6. Code Review Finding & PR Explanation

### Before (Normal AI Prose)
> Thanks for putting this PR together! One small thing I noticed while looking through `cache.go` is that `Map` writes aren't being synchronized by a mutex, which means that under high concurrency two goroutines could potentially write simultaneously and trigger a fatal runtime panic. I'd recommend wrapping both the read and write paths with a `sync.RWMutex` and running the test suite with `-race` enabled just to be completely confident everything is thread-safe.

### Caveman
> `cache.go`: unsynced map writes -> race condition / panic under load. Guard reads+writes with `sync.RWMutex`. Run `go test -race`.

### STE Standard
> In `cache.go`, two goroutines can write to the map at the same time. `[13w]` Go does not allow concurrent map writes and will crash with a panic. `[13w]`
>
> 1. Add a `sync.RWMutex` field to the cache struct. `[8w]`
> 2. Lock the mutex for writes and use a read lock for reads. `[12w]`
> 3. Run `go test -race` to make sure that the race condition is gone. `[11w]`

### STE Strict
> In `cache.go`, map writes have no mutex lock. `[8w]` Concurrent writes can cause a runtime panic in Go. `[9w]`
>
> 1. Add a `sync.RWMutex` field to the cache struct. `[8w]`
> 2. Lock all write paths with `Lock`. `[6w]`
> 3. Lock all read paths with `RLock`. `[6w]`
> 4. Run `go test -race` to test for data races. `[7w]`

**Rules Applied:** Dropped fluff (`Thanks for putting this PR together!`, `One small thing I noticed`), passive voice (`aren't being synchronized`), and hedging (`I'd recommend`, `potentially`, `just to be completely confident`). Polite, objective, and immediately actionable.

---

## 7. Hardware / Hydraulic Maintenance Procedure (Generic Educational Example)

*Note: This is a fictional, generic educational example illustrating ASD-STE100's aerospace maintenance roots. Do not use it on real aircraft or pressurized equipment.*

### Before (Normal AI Prose)
> Before commencing hydraulic filter replacement, personnel are to ensure system pressure has been completely bled off and the reservoir access panel has been secured in the open position; failure to depressurize could result in high-pressure fluid injection injuries. Proceed to unscrew the four mounting fasteners, discard the contaminated filter cartridge into an approved container, clean the housing mating surface, and install the replacement element prior to performing a leak check.

### Caveman
> Bleed hydraulic pressure first (injection injury!). Lock access panel open. Unscrew 4 bolts, bin old filter, wipe housing, fit new filter, leak check.

### STE Standard
> **WARNING:** Release all hydraulic system pressure before you remove the filter. `[10w]` Pressurized fluid can penetrate the skin and cause severe injury. `[10w]`
>
> **CAUTION:** Put a clean tray under the filter housing before you open it. `[12w]` Spilled hydraulic fluid can damage nearby seals and wiring. `[9w]`
>
> 1. Release all hydraulic system pressure. `[5w]`
> 2. Open the access panel and lock it open. `[8w]`
> 3. Remove the 4 mounting fasteners from the filter housing. `[9w]`
> 4. Remove the used filter element and put it in the waste container. `[12w]`
> 5. Clean the sealing surface of the housing. `[7w]`
> 6. Install the new filter element. `[5w]`
> 7. Close the access panel and test the system for leaks. `[10w]`

### STE Strict
> **WARNING:** Release all hydraulic pressure before you start step 4. `[9w]` High-pressure fluid can cause severe injury. `[6w]`
>
> **CAUTION:** Place a catch tray under the housing before you start step 4. `[12w]` Spilled fluid can damage nearby wiring. `[6w]`
>
> 1. Release all hydraulic pressure. `[4w]`
> 2. Open the access panel. `[4w]`
> 3. Lock the access panel in the open position. `[8w]`
> 4. Remove the 4 fasteners from the filter housing. `[8w]`
> 5. Remove the used filter element. `[5w]`
> 6. Put the used element in the approved waste container. `[9w]`
> 7. Clean the sealing surface of the housing. `[7w]`
> 8. Install the new filter element. `[5w]`
> 9. Install the 4 fasteners. `[4w]`
> 10. Test the system for leaks. `[5w]`

**Rules Applied:** Replaced `commencing`, `personnel are to ensure`, `proceed to`, `discard`, `prior to`, and `performing`. Broke the 4-noun cluster `housing mating surface` into `the sealing surface of the housing`. Separated `WARNING:` (human injury) and `CAUTION:` (equipment damage) *before* the dangerous step. Kept every step to one simple action (≤ 12w in Strict).
