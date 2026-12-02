# Purchase checkpoint

Use this branch for any reservation, hold, or ticket purchase. Monitoring and checkout preparation may be unattended; the final external mutation requires fresh user approval.

## Approval payload

Immediately before submission, present one compact checkpoint containing:

- traveler count and confirmation that passenger names/documents are loaded from an approved secure source;
- every flight date, local time, airport, flight number, operating carrier, stop, and airport change;
- cabin, fare brand, baggage, seat inclusion, and material refund/change/no-show rules;
- seller and operating/marketing carriers;
- exact total charge and currency, including taxes, fees, add-ons, and disclosed conversion assumptions;
- duplicate-check result and the action about to occur (`hold`, `reserve`, or `purchase`);
- anomaly/error-fare risk and any fare-expiry countdown.

Ask for approval only after this payload matches the fare brief. Approval for a different price, itinerary, seller, traveler set, or earlier run does not carry forward.

## Submission

1. Acquire a purchase lock keyed by travelers, itinerary, and travel dates.
2. Check local state, email/booking records when authorized, and the seller account for an existing reservation. Ambiguity is a stop condition.
3. Re-read the final checkout screen after approval. Stop if any material field or total changed.
4. Submit exactly once. Treat timeouts or unclear responses as `unknown`, not failed; reconcile before retrying.
5. Capture the seller confirmation, booking reference, charged total, ticket numbers or pending-ticket status, and the fare rules available after purchase.
6. Release the lock only after durable state records `confirmed`, `failed`, or `unknown` with reconciliation instructions.

The purchase is complete only when the seller confirms the booking and ticketing status is recorded. A card authorization, spinner, email draft, or prepared checkout is insufficient evidence.

## Boundaries

- Keep payment credentials, passport data, loyalty numbers, and authentication tokens out of skill files, logs, fixtures, and alerts.
- Pause for CAPTCHA, multi-factor authentication, identity checks, seller terms, or payment challenges; the user completes them through the supported interface.
- Do not split a party, change airports, add self-transfers, downgrade baggage, or select a restrictive fare merely to cross the price threshold unless those choices are already inside the approved brief.
- Treat apparent error fares as cancellation-prone. Make no dependent non-refundable purchase automatically.
- Never retry a purchase because the price is still visible. Reconcile the first attempt.
