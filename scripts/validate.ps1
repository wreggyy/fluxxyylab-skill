$root = Split-Path -Parent $MyInvocation.MyCommand.Path | Split-Path -Parent
$required = @(
  'README.md','SKILL.md','skill.json',
  'prompts\system.md','prompts\task.md',
  'adapters\codex\AGENTS.md',
  'adapters\claude\CLAUDE.md',
  'adapters\claude\.claude\commands\fluxxyylab.md',
  'adapters\gemini\GEMINI.md',
  'templates\report.md',
  'scripts\generate_personas.py',
  'data\persona_catalog.json'
)
$missing = $required | Where-Object { -not (Test-Path -LiteralPath (Join-Path $root $_)) }
if ($missing.Count -gt 0) {
  Write-Host 'Missing files:'
  $missing | ForEach-Object { Write-Host " - $_" }
  exit 1
}

$jsonPath = Join-Path $root 'data\persona_catalog.json'
$data = Get-Content -LiteralPath $jsonPath -Raw | ConvertFrom-Json
if ($data.total_personas -lt 300) {
  Write-Host "Persona count too low: $($data.total_personas)"
  exit 1
}
Write-Host "Skill package is valid. Personas: $($data.total_personas)"
