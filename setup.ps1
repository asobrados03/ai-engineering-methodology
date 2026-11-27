<#
.SYNOPSIS
Instala los adaptadores OpenCode en un repositorio consumidor y resuelve la
ruta al repositorio canónico de metodología.

.EXAMPLE
.\setup.ps1 -Target "C:\ruta\al\proyecto-consumidor"

.EXAMPLE
.\setup.ps1 -Target ..\mi-proyecto -Force
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Target,

    [string]$CanonicalRepoPath = $PSScriptRoot,

    [switch]$Force
)

$ErrorActionPreference = 'Stop'

$canonical = (Resolve-Path -LiteralPath $CanonicalRepoPath).Path
$targetRoot = (Resolve-Path -LiteralPath $Target).Path

if (-not (Test-Path -LiteralPath (Join-Path $canonical 'skills'))) {
    throw "No se encontró la carpeta skills/ en $canonical"
}

# Barras forward para que la ruta se lea igual en Markdown con cualquier herramienta.
$canonicalForMarkdown = $canonical.Replace('\', '/')

$configPlaceholder = 'canonical_repo_path: <ruta al repositorio ai-engineering-methodology>'
$pathPlaceholder = '<canonical_repo_path>'
$adapters = Join-Path $canonical 'adapters/opencode'
$destination = Join-Path $targetRoot '.opencode/skills'

New-Item -ItemType Directory -Path $destination -Force | Out-Null

Get-ChildItem -LiteralPath $adapters -Directory | ForEach-Object {
    $skill = $_.Name
    $source = Join-Path $_.FullName 'SKILL.md'

    if (-not (Test-Path -LiteralPath $source)) {
        Write-Warning "Sin SKILL.md en $($_.FullName)"
        return
    }

    $destinationFile = Join-Path (Join-Path $destination $skill) 'SKILL.md'
    New-Item -ItemType Directory -Path (Split-Path -Path $destinationFile) -Force | Out-Null

    if ((Test-Path -LiteralPath $destinationFile) -and -not $Force) {
        Write-Warning "Omitido (usa -Force para sobrescribir): $destinationFile"
        return
    }

    $content = Get-Content -LiteralPath $source -Raw -Encoding UTF8
    $content = $content.Replace($configPlaceholder, "canonical_repo_path: $canonicalForMarkdown")
    $content = $content.Replace($pathPlaceholder, $canonicalForMarkdown)
    [System.IO.File]::WriteAllText($destinationFile, $content, [System.Text.UTF8Encoding]::new($false))

    Write-Host "Instalado: $destinationFile"
}
