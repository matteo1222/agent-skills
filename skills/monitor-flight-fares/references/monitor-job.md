# Fare monitor job

Use this branch when the deliverable is a scheduled or continuously running fare watch.

## Source selection

Inspect the target environment before choosing an implementation. Prefer, in order:

1. an official or contracted flight-shopping API;
2. a provider's supported price-alert or export surface;
3. permitted browser automation against public search pages.

Check current access terms, quotas, geographic coverage, currency behavior, and whether results include taxes and baggage. Keep credentials in the environment's secret store. Never embed passenger or payment data in the monitor.

If no permitted source can produce a stable, retraceable fare, stop with the source gap instead of building a brittle scraper.

## Pipeline

Keep adapters separate from qualification:

```text
schedule -> fetch -> normalize -> qualify -> deduplicate -> alert -> persist
```

Normalize each itinerary to these decision fields:

- observation time, source, seller, and retraceable URL or query;
- origin/destination airport codes and local departure/arrival timestamps;
- marketing and operating flight numbers, stops, airport changes, and duration;
- cabin and fare brand, party size, baggage, refund/change conditions;
- base fare, taxes, mandatory fees, payment fee, currency, exchange-rate source, and all-in total;
- aircraft when available;
- result fingerprint and raw-source evidence needed to diagnose drift.

The fingerprint must distinguish materially different itineraries while deduplicating repeat observations of the same offer.

## Qualification and alerts

Persist a like-for-like baseline instead of comparing unrelated headline fares. Evaluate hard travel constraints before price thresholds. Support both an absolute all-in target and a relative discount threshold; require the configured one rather than inventing a bargain level.

Alert once when an offer first qualifies, again only for a meaningful price improvement or itinerary change, and once when a previously qualifying offer disappears if the user requested recovery alerts. Include:

- total and per-traveler price in the configured currency;
- baseline and discount;
- exact dates, airports, flight numbers, stops, baggage, seller, and observation time;
- anomaly/error-fare warning when applicable;
- retraceable booking or search link;
- monitor expiry and the next action.

Delivery to email, chat, SMS, or another external channel must be within the user's requested scope. Redact secrets and passenger data from logs and notifications.

## Scheduling and state

Use the project's native scheduler and runtime. Choose a cadence that respects source quotas and the urgency of the brief; promotion release windows may justify a temporary faster cadence. Add jitter only when it does not undermine a known release time.

Persist the last successful observation, last alert fingerprint, baseline version, consecutive failures, and expiry. Use a single-run lock so overlapping jobs cannot duplicate alerts or checkout handoffs. Stop automatically at the configured expiry.

After repeated source, authentication, or parsing failures, emit one degraded-state alert and back off. Never convert source failure into “no fare found.”

## Proof

Before enabling the schedule:

1. run adapter fixtures for parsing and currency normalization;
2. run qualification fixtures at the threshold boundary;
3. prove duplicate suppression and lock behavior;
4. dry-run against the live source without sending an external alert;
5. send one authorized test alert;
6. execute the scheduled entrypoint once in its real runtime and confirm state persistence.

The job is complete when the scheduled entrypoint is installed, the alert path has been observed, failure state is distinguishable from no-result state, and the user has the command or control needed to stop it.
