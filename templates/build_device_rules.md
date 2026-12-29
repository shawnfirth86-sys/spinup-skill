# Optional rules - copy only the parts this project needs

The planner puts the chosen parts into ORIENTATION.md at {{BUILD_SECTION}} and drops this
header. No build: write "None. This project has no build." Build and no device: Part A.
Build and device: Parts A and B.

## Part A - a project with a build

- One release build per batch, only when every item is done, {{OWNER}} has no more items,
  and {{OWNER}} gives the word.
- When the build succeeds, send {{OWNER}} the link to its folder at once, before any other
  step (owner, verbatim: "link the build as soon as its finished before you do anything
  else").
- Currency check before an install or a release: zero source files newer than the build
  start.
- In the same patch that records the build, set ROTATE = True (charter, Housekeeping).
- After each build, do the cleanup of rejected development files (charter, Housekeeping,
  step 5).
- Builds are never deleted without {{OWNER}}'s word.

## Part B - a project that installs on a device

- An install kills {{OWNER}}'s live session (owner, 2026-08-30/31, verbatim: "as a rule
  always disregard my session and kill it." / "Device installs always kill the live
  session, installs take priority over testing."). Warn {{OWNER}}, then install. Never
  wait for a save.
- Back up the device saves (the whole set) to the scratchpad and md5 them FIRST.
- Install proof is read BACK OFF THE DEVICE (install time moved, size and md5 match).
  "Success" from the install tool is not proof.
- Never uninstall the app, clear its data or send input to the device without
  {{OWNER}}'s word for that one action.
