[CmdletBinding()]
param(
    [string]$Root = (Split-Path -Parent $PSScriptRoot)
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$markdownFiles = Get-ChildItem -LiteralPath $Root -Recurse -File -Filter '*.md' |
    Where-Object { $_.FullName -notmatch '[\\/]\.git[\\/]' }

$errors = [System.Collections.Generic.List[string]]::new()

foreach ($file in $markdownFiles) {
    $lines = Get-Content -LiteralPath $file.FullName
    $insideFence = $false
    $fenceStart = 0
    $headingOneCount = 0

    for ($index = 0; $index -lt $lines.Count; $index++) {
        $lineNumber = $index + 1
        $line = $lines[$index]

        if ($line -match '^\s*(```|~~~)') {
            if ($insideFence) {
                $insideFence = $false
            } else {
                $insideFence = $true
                $fenceStart = $lineNumber
            }
            continue
        }

        if ($insideFence) { continue }

        if ($line -match '^#\s+') { $headingOneCount++ }

        foreach ($match in [regex]::Matches($line, '\]\((?<target>[^)#]+)(?:#[^)]*)?\)')) {
            $target = $match.Groups['target'].Value.Trim()
            if ([string]::IsNullOrWhiteSpace($target) -or $target -match '^(https?:|mailto:|#)') { continue }

            $decodedTarget = [uri]::UnescapeDataString($target)
            $resolvedTarget = Join-Path $file.DirectoryName $decodedTarget
            if (-not (Test-Path -LiteralPath $resolvedTarget)) {
                $errors.Add("$($file.FullName):$lineNumber -> missing local link '$target'")
            }
        }
    }

    if ($insideFence) {
        $errors.Add("$($file.FullName):$fenceStart -> unclosed code fence")
    }

    if ($headingOneCount -ne 1) {
        $errors.Add("$($file.FullName) -> expected exactly one level-one heading; found $headingOneCount")
    }
}

if ($errors.Count -gt 0) {
    $errors | ForEach-Object { Write-Host "ERROR: $_" -ForegroundColor Red }
    throw "Documentation validation failed with $($errors.Count) error(s)."
}

Write-Host "Documentation validation passed for $($markdownFiles.Count) Markdown files."
