---
name: monitor-flight-fares
description: Find, compare, and monitor airfare against a travel brief, including deal and error-fare alerts. Use for cheap-flight research, fare-watch jobs, flexible-route searches, or purchase-ready flight checkout; require fresh approval before booking.
---

# Flight Fare Watch

Find flights that are cheap for the trip, not merely cheap on the first screen.

## Route the request

- **Scout:** compare current options once and return an evidence-backed shortlist.
- **Watch:** build or operate a recurring fare monitor. Read [references/monitor-job.md](references/monitor-job.md) before choosing sources or writing the job.
- **Checkout:** take a qualifying itinerary through verification and prepare the final purchase. Read [references/purchase-checkpoint.md](references/purchase-checkpoint.md) before entering a booking flow.

For the airfare tactics extracted from the source interview, including which claims are dated or anecdotal, read [references/video-notes.md](references/video-notes.md). Treat its heuristics as search branches to test, not timeless pricing rules.

## Fare brief

Resolve the brief before ranking results:

- travelers and whether everyone must share one booking;
- acceptable origin and destination airports or regions;
- outbound and return windows, trip-length range, and timezone;
- cabin, stop count, overnight or airport-change limits, and excluded carriers;
- baggage, seat, refund/change, and booking-source requirements;
- target and maximum **all-in trip total**, currency, and alert expiry;
- tradeoff between money, travel time, airport access, and aircraft comfort.

For scouting, label reasonable assumptions and search broadly. For monitoring, persist every field that changes qualification. For checkout, an unresolved traveler, itinerary, price-cap, or fare-rule field is a blocker.

## Compare equivalent trips

1. Search the allowed date and airport combinations, including nearby or secondary airports when their ground-transfer cost and time remain acceptable.
2. Compare the same party, cabin, baggage, payment fees, currency conversion, and itinerary rules. Rank by all-in trip total; show the headline fare separately when useful.
3. For groups, compare the full party with smaller party sizes. A cheaper fare bucket may contain fewer seats. Keep split bookings explicit because disruption handling and change rights may differ even when seats can later be selected together.
4. Compare official airline storefronts and permitted local currency/language variants when they sell the same itinerary. Preserve the displayed currency, exchange-rate assumption, point of sale, and eligibility conditions. Use only seller-supported access; do not bypass geographic, identity, anti-bot, or payment restrictions.
5. Prefer the airline or an authorized seller for final verification. Record provider, flight numbers, airports, operating carrier, aircraft when available, timestamps, and a retraceable URL or query.
6. Avoid holding inventory merely to compare. If a booking flow may have reserved a fare, wait for its stated expiry or recheck later instead of treating a temporary disappearance as a price increase.

The comparison is complete when every shortlisted fare is normalized, retraceable, and either satisfies the brief or names its exact tradeoff.

## Qualify a deal

Use a declared threshold, not the reaction “too cheap.” A qualifying result must satisfy every hard constraint and at least one price test:

- all-in total is at or below the user's target;
- discount versus a timestamped like-for-like baseline crosses the configured percentage; or
- a price anomaly is independently reproduced at the airline or authorized seller.

Label an apparent error fare as `anomaly`, not `guaranteed`. Airlines or sellers may cancel it. Keep non-refundable follow-on purchases out of the recommendation until the user accepts that risk.

## Act and finish

- **Scout:** report the best qualifying options, baseline, evidence time, and material caveats. If none qualifies, report the nearest miss and the constraint causing it.
- **Watch:** leave a runnable job, persisted state, a dry-run result, and a verified alert path. Continue only for the requested monitoring window; an unchanged price is not a failure.
- **Checkout:** verify the final screen against the checkpoint, show the user the exact itinerary and all-in charge, and obtain fresh approval immediately before submission. Submit once, then capture the booking reference and ticketing status. A prepared checkout is not a completed booking.

Stop on authentication challenges, seller restrictions, material price or itinerary drift, ambiguous duplicate attempts, or any value outside the brief. Report the smallest action the user must take to resume.
