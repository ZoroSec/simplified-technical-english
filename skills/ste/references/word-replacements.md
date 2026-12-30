# Plain-Language Word Replacements

> **Disclaimer:** This document is an independent, open-source reference inspired by the widely known principles of ASD-STE100 (Simplified Technical English). It is not affiliated with, endorsed by, or certified by ASD or STEMG. It does not reproduce the official ASD-STE100 controlled dictionary. For the official standard (free on request), visit [https://www.asd-ste100.org/](https://www.asd-ste100.org/).

## How to Use This Table

- Treat these entries as **guidance for clear technical prose**, not as a copyrighted dictionary or rigid find-and-replace script.
- **Restructure first** when a direct swap sounds stiff or unnatural.
- **Keep exact technical terms** (domain nouns and verbs) when a plain substitute loses precision.
- **Pick one term per concept** and use it consistently throughout the document.

---

## 1. Common Bureaucratic & Vague Verbs

*Guidance for clear technical prose (not the official ASD-STE100 dictionary list).*

| Avoid | Prefer | Example (STE) |
| --- | --- | --- |
| acquire | get, buy | Get a new API key from the console. |
| assist | help | This guide helps you configure the proxy. |
| attempt | try | The worker tries to connect again after 5 s. |
| commence | start, begin | Start the backup job at 02:00 UTC. |
| confirm | make sure, check | Make sure that the port is open. |
| demonstrate | show | The test shows that caching reduces latency. |
| determine | find, calculate | Find the root cause in the error log. |
| discard | delete, throw away | Delete the stale session file. |
| eliminate | remove, stop | This patch removes the duplicate check. |
| ensure | make sure | Make sure that the backup completes. |
| evaluate | examine, test | Test the rule on staging traffic first. |
| execute | run | Run the migration script. |
| facilitate | help, make easier | This flag makes local debugging easier. |
| finalize | finish, complete | Complete the review before you merge. |
| implement | build, add, apply | Apply the new rate limit to public routes. |
| indicate | show | A red LED shows a power fault. |
| initiate | start | Start a rolling restart of the cluster. |
| inspect | inspect, examine | Inspect the seal for cracks. *(Pick one term per doc.)* |
| leverage | use | Use the built-in validator instead of a custom script. |
| locate | find | Find the certificate in `/etc/ssl/certs`. |
| mitigate | reduce | Add a timeout to reduce the risk of hung workers. |
| modify | change | Change the timeout from 10 s to 30 s. |
| notify | tell, send a message to | The monitor tells the on-call engineer about failures. |
| obtain | get | Get the client secret from the vault. |
| perform | do, run | Run a full scan after each release. |
| permit | allow, let | The policy allows read access to logs. |
| proceed | continue, go to | Continue to step 4 after the reboot. |
| provide | give, supply | Supply the region code as the second argument. |
| rectify | fix, correct | Fix the syntax error in line 14. |
| request *(verb)* | ask for | Ask for write access in the team portal. *(Technical noun "HTTP request" is allowed.)* |
| require | need, must | The script needs Python 3.11 or newer. |
| retain | keep | Keep audit logs for 90 days. |
| terminate | stop, end | Stop the process if it exceeds memory limits. |
| utilize | use | Use TLS 1.3 for all external connections. |
| verify | make sure, test, check | Check that the checksum matches the release file. |

---

## 2. Phrasal Verbs & Idioms

*Guidance for clear technical prose (not the official ASD-STE100 dictionary list). Idioms confuse non-native readers and translation tools.*

| Avoid | Prefer | Example (STE) |
| --- | --- | --- |
| back out | cancel, undo | Undo the last schema change. |
| break down | fail, stop working / divide | The pump stopped working. / Divide the task into steps. |
| bring up | start / mention | Start the database container. |
| carry out | do, run | Run the calibration test. |
| clean up | delete, remove | Delete unused temporary files. |
| come up with | write, create, design | Create a test plan for the new endpoint. |
| cut down | reduce | Reduce the retry interval to 2 s. |
| fall back | switch to, use instead | If the primary host fails, switch to the replica. |
| figure out | find | Find why the build failed. |
| find out | find, learn | Find which service sent the request. |
| follow up | check again, send a reminder | Check the ticket status tomorrow. |
| kick off | start | Start the nightly build. |
| look into | examine, investigate | Examine the warning in the worker log. |
| pass on | send, give | Send the request ID to support. |
| point out | show, note | The review shows a missing null check. |
| put off | delay | Delay the release until tests pass. |
| roll out | deploy, release | Deploy the fix to 10% of users first. |
| run out of | have no more | If the queue has no more space, drop old logs. |
| set up | configure, install | Configure the webhook secret in your dashboard. |
| shut down | stop, turn off | Stop the server before you replace the disk. |
| spin up | start, create | Create a temporary test cluster. |
| swap out | replace | Replace the faulty drive. |
| take place | occur, happen | The failover occurs within 5 seconds. |
| tear down | delete, remove | Delete the staging stack after testing. |
| turn off / switch off | turn off / stop *(pick one)* | Turn off the power switch. Stop the background agent. |
| wrap up | finish | Finish the smoke test before sign-off. |

---

## 3. Wordy Prepositions, Conjunctions & Transitions

*Guidance for clear technical prose (not the official ASD-STE100 dictionary list).*

| Avoid | Prefer | Example (STE) |
| --- | --- | --- |
| as well as | and | Install the CLI and its shell completions. |
| at this point in time | now | The endpoint accepts JSON payloads now. |
| despite the fact that | although | The job passed, although two warnings appeared. |
| due to the fact that | because | The request failed because the token expired. |
| for the purpose of | to, for | Add an index to make queries faster. |
| furthermore | also | Also, update the lockfile before you commit. |
| hence | so | The disk was full, so the write failed. |
| in addition to | besides, and | Check the logs and the metric dashboard. |
| in accordance with | as shown in, following | Install the bracket as shown in Figure 2. |
| in order to | to | Restart the agent to apply the setting. |
| in the event that | if | If the checksum fails, download the file again. |
| moreover | also | Also, make sure that the replica stays in sync. |
| nevertheless | however, still | The test failed. However, no data changed. |
| on a daily basis | daily, every day | Back up the database every day. |
| prior to | before | Run the linter before you open a pull request. |
| regarding / with regard to | about | Read the section about token limits. |
| subsequent to | after | Reboot the host after the kernel update. |
| subsequently | then, later | The worker paused. Then it restarted cleanly. |
| therefore | so | The key expired, so the client received HTTP 401. |
| thus | so | No port matched, so the proxy closed the socket. |
| via | by, through, with | Connect to the server with SSH. |
| whereas | while, but | Batch jobs run hourly, but alerts run continuously. |
| whilst | while | Hold the button while the indicator flashes. |
| with the exception of | except | Copy all files except `secrets.env`. |

---

## 4. Ambiguous / Inflated Nouns & Adjectives

*Guidance for clear technical prose (not the official ASD-STE100 dictionary list).*

| Avoid | Prefer | Example (STE) |
| --- | --- | --- |
| approximately | about *(or exact value)* | The export takes about 4 minutes. |
| commencement | start | Record the start time of the test. |
| component | exact part name (`valve`, `module`, `service`) | Restart the billing service. |
| configuration | settings, setup *(or keep as technical noun)* | Export the current network settings. |
| critical | required, severe, important *(be specific)* | This migration fixes a severe memory leak. |
| defective | damaged, faulty | Replace the faulty power supply. |
| functionality | feature, function, capability | This release adds the export feature. |
| hazard | danger, risk | Electric shock is a serious danger here. |
| identical | same | Make sure that both files have the same hash. |
| insufficient | not enough | There is not enough free space on `/var`. |
| malfunction | failure, fault | The log records a sensor fault. |
| mandatory | required | Multi-factor login is required for admins. |
| methodology | method | Follow the rollback method in section 4. |
| modification | change | Review every change in the diff. |
| numerous | many | Many clients sent retries at the same time. |
| optimal | best *(or state measurable target)* | Keep CPU use below 70% for best throughput. |
| primary | main | The main database handles all write traffic. |
| redundant | unnecessary / backup *(disambiguate!)* | Remove the unnecessary loop. / Use a backup power supply. |
| reliable | dependable, stable | The queue stays stable under peak load. |
| sufficient | enough | Allocate enough memory for the batch job. |
| termination | end, stop | Wait until the job reaches its normal end. |
| utilization | use | Monitor disk use during the import. |
| viable | workable, usable | Rollback is the only usable option now. |
| visible | can be seen, shown | The new flag is shown in `--help` output. |

---

## 5. Consistent Technical Pairs

*Guidance for clear technical prose (not the official ASD-STE100 dictionary list). Pick one term per meaning and do not mix synonyms.*

| Concept Group | How to Pick and Stick to One Term |
| --- | --- |
| `remove` vs `delete` vs `uninstall` | Use `remove` for physical parts or list items, `delete` for data/files/records, and `uninstall` for software packages. |
| `start` vs `run` vs `open` vs `enable` | Use `start` for services/jobs, `run` for commands/scripts, `open` for files/panels/windows, and `enable` for feature flags/settings. |
| `stop` vs `close` vs `cancel` vs `disable` | Use `stop` for running processes, `close` for files/dialogs/valves, `cancel` for pending operations, and `disable` for flags/settings. |
| `check` vs `inspect` vs `test` vs `measure` vs `make sure` | Use `inspect` for visual examination, `test` for functional checks, `measure` for numeric values, `make sure` for verifying a condition, and avoid vague `check` for all four. |
| `change` vs `update` vs `replace` vs `edit` | Use `change` for altering a value, `update` for upgrading versions/records, `replace` for swapping one item for another, and `edit` for text inside a file. |
| `show` vs `display` vs `print` vs `log` | Use `show` for general UI output, `display` consistently if your UI guide mandates it, `print` for stdout/paper, and `log` for writing event records. |
| `send` vs `upload` vs `publish` vs `submit` | Use `send` for messages/requests, `upload` for moving files to a server, `publish` for releases/events, and `submit` for forms. |
| `get` vs `download` vs `read` vs `query` | Use `get` for general retrieval, `download` for saving remote files locally, `read` for local contents, and `query` for database lookups. |
| `set` vs `enter` vs `select` vs `assign` | Use `set` for config/flags, `enter` for typing text, `select` for choosing from a list, and `assign` for roles/owners. |
| `error` vs `failure` vs `warning` vs `defect` | Use `error` for invalid input or code exceptions, `failure` for an operation that did not finish, `warning` for non-fatal risk messages, and `defect` for a hardware/software bug. |
| `connect` vs `attach` vs `install` vs `mount` | Use `connect` for cables/networks, `attach` for files/volumes, `install` for hardware parts/software packages, and `mount` for filesystems. |
| `disconnect` vs `detach` vs `unmount` vs `eject` | Pair each removal verb with its exact opposite (`connect`/`disconnect`, `attach`/`detach`, `mount`/`unmount`, `install`/`uninstall`). |
