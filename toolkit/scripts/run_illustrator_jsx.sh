#!/bin/zsh
set -euo pipefail
if [[ $# -ne 2 ]]; then
  print -u2 'Usage: run_illustrator_jsx.sh script.jsx chart-job.json'
  exit 64
fi
jsx_path="${1:A}"
job_path="${2:A}"
illustrator_app="${ILLUSTRATOR_APP:-/Applications/Adobe Illustrator 2022/Adobe Illustrator.app}"
if [[ ! -f "$jsx_path" || "${jsx_path:e:l}" != jsx || ! -f "$job_path" ]]; then
  print -u2 'Explicit JSX and existing JSON job are required'
  exit 66
fi
if [[ ! -d "$illustrator_app" ]]; then
  print -u2 "Illustrator app not found: $illustrator_app"
  exit 69
fi
helper_path="${0:A:h}/job_helpers.jsxinc"
osascript - "$illustrator_app" "$jsx_path" "$job_path" "$helper_path" <<'APPLESCRIPT'
on replaceText(sourceText, findText, replacementText)
  set savedDelimiters to AppleScript's text item delimiters
  set AppleScript's text item delimiters to findText
  set parts to text items of sourceText
  set AppleScript's text item delimiters to replacementText
  set sourceText to parts as text
  set AppleScript's text item delimiters to savedDelimiters
  return sourceText
end replaceText
on run argv
  set appPath to item 1 of argv
  set jsxFile to POSIX file (item 2 of argv)
  set jobPath to item 3 of argv
  set jobPath to my replaceText(jobPath, "\\", "\\\\")
  set jobPath to my replaceText(jobPath, "\"", "\\\"")
  set helperFile to POSIX file (item 4 of argv)
  set jsxSource to "var NUCLEAR_RECORD_JOB_FILE = \"" & jobPath & "\";" & return & (read helperFile as «class utf8») & return & (read jsxFile as «class utf8»)
  using terms from application "Adobe Illustrator"
    tell application appPath
      activate
      do javascript jsxSource
    end tell
  end using terms from
end run
APPLESCRIPT
