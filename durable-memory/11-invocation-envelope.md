# Invocation envelope (0.1.4)

SDK lmcode-cpp origin/main 93bddf1; lmscript 0.2.460.
Based on the lmnum/physics port, retaining lmparticle's CLI dry-flag positions.
One InvocationResults collector validates metadata, loads all inputs, then
selects/runs/completes each part. First failure stops execution; one terminal
frame reports exit 0 success, 2 CLI/metadata, 3 load/run, 4 app/output failure.
Memory failure releases a serialization reserve before reporting. Dry mode loads
but never executes; a dry flag contradicting real metadata is refused.

rad.print goes to stderr. Two examples that displayed captured stdout now write
explicit files and read them after r.ok. All renderer install fallbacks are gone;
CI and render-all require compatible renderers on PATH. ffmpeg remains a system
command with its exit-code check. Version, CMake and notices agree on 0.1.4.

Tests capture private inputs for v6/schema-hash checks, standalone memory/dry
controls and determinism. The harness explicitly discovers the built host's
schema before passive checks. All original physics assertions, 37 error cases,
memory limits, image checks and linkage policy remain. Added one-frame/builder/
load-before-effects/dry-metadata controls plus 19 offline visual calculations
and two explicit file handoffs. No renderer or network is needed for these.
