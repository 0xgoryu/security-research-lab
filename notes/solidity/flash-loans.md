# Flash loans as an attack amplifier

## Summary
A flash loan is rarely the bug. It is free, atomic capital that makes a real bug — price manipulation, governance capture, share inflation — executable by anyone with no funds.

## Vulnerable pattern
Any invariant that assumes 'nobody can hold that much, even briefly': spot-price checks, balance-based voting snapshots taken in the same block, donation-sensitive share math.

## Safe pattern
Design invariants that hold for arbitrary balances inside a single transaction: TWAPs, snapshot blocks in the past, and share math immune to direct donations.

## Review checks
- For every balance-based check ask: does this still hold if the balance exists for exactly one transaction?
- Check governance: can voting power be borrowed and spent in the same block?
- Check vault share price against direct-donation inflation.

## My examples
<!-- Add one sanitised example from this week's own review before committing.
     No unpublished findings, no target secrets. -->
