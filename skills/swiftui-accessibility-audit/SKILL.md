---
name: swiftui-accessibility-audit
description: Flag SwiftUI controls for manual accessibility testing. Use for SwiftUI Accessibility Audit tasks.
---

Read a source excerpt and flag suspicious patterns with line numbers. Inspect multiline modifiers and parent labels before classifying a defect. Include a VoiceOver traversal and large text test plan. A clean scan does not prove accessibility.

Inspect the supplied evidence and preserve the original files. Read references/sample.json for the input format. Prepare a separate working copy. Run the helper from this folder with Python 3.9+.

    python3 scripts/run.py references/sample.json

Compare the output structure with references/result.json. State what was checked and what remains unverified. Include concrete next steps for any flags.
