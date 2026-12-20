# Copies the skills in this repo into every local agent's skills folder (Windows; no symlinks needed).
#   ~/.claude/skills  -> Claude Code
#   ~/.agents/skills  -> Codex CLI, Gemini CLI, Cursor, GitHub Copilot, Windsurf, OpenCode (open Agent Skills folder)
# Run after every skill edit:  powershell -File tools\sync-skills.ps1
$repo = Split-Path $PSScriptRoot -Parent
$dests = @((Join-Path $env:USERPROFILE '.claude\skills'), (Join-Path $env:USERPROFILE '.agents\skills'))

$skills = @('content-studio','reel-maker','shorts-from-long','video-studio','motion-broll') |
  ForEach-Object { Get-Item (Join-Path $repo $_) }
$skills += Get-ChildItem -Directory (Join-Path $repo 'hyperframes') | Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') }
$skills += Get-ChildItem -Directory (Join-Path $repo 'social-media-skills\skills')

foreach ($dest in $dests) {
  New-Item -ItemType Directory -Force $dest | Out-Null
  foreach ($s in $skills) {
    robocopy $s.FullName (Join-Path $dest $s.Name) /MIR /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { Write-Error "sync failed: $($s.Name) -> $dest"; exit 1 }
  }
}
"synced $($skills.Count) skills -> $($dests -join ' + ')"
