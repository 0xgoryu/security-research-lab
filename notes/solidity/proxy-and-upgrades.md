# Proxy and upgrade pitfalls

## Summary
Proxies separate storage (proxy) from logic (implementation). The classic failures are an uninitialised implementation, storage-layout collisions after an upgrade, and upgrade authority held by the wrong account.

## Vulnerable pattern
Implementation contract left initialisable; new variables inserted in the middle of the layout; `upgradeTo` guarded by a role that was never set, or set to a deployer EOA forever.

## Safe pattern
Lock the implementation's initialiser at deploy time, append-only storage layouts (or storage gaps), and upgrade authority behind a multisig/timelock with the role verified on-chain.

## Review checks
- Read the proxy's current implementation address from chain, not from docs — docs and scope pages can point at stale deployments.
- Diff the storage layout between versions.
- Verify who actually holds the upgrade role on the live contract.

## My examples
<!-- Add one sanitised example from this week's own review before committing.
     No unpublished findings, no target secrets. -->
