# SGM repository integrity protocol

1. All certification work is performed on dedicated diagnostics branches.
2. Never commit directly to main or research branches; submit a draft PR instead.
3. Never modify Mathlib source, vendored Mathlib, lake-manifest.json, toolchain pins, or existing formal foundation files as part of diagnostics.
4. Each certification change includes a new ledger entry and preserves prior certificate versions.
5. The diagnostics workflow checks changed paths and validates all registries.
6. Before merging, manually inspect the complete PR diff, source revision, workflow result and diagnostic closures.
7. No automatic merge, force push, rebase, or deletion of the research branch is authorised by this protocol.
8. This is not a GitHub server-side branch ruleset. It cannot prevent an administrator or token with write access from overriding repository state.
