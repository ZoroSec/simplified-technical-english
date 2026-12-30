<#
.SYNOPSIS
    Install or uninstall Simplified Technical English (STE) skills.
.DESCRIPTION
    Zero-dependency PowerShell 5.1+ installer that copies ste, ste-help,
    ste-rewrite, and ste-review from this repository into supported agent
    skill directories.
.PARAMETER Target
    One or more target names, comma-separated names, or "all".
    Supported: agents, claude, codex, opencode, cursor, windsurf, cline, gemini, antigravity.
.PARAMETER DryRun
    Show planned actions without changing files.
.PARAMETER Uninstall
    Remove only ste, ste-help, ste-rewrite, and ste-review from target directories.
.PARAMETER Help
    Show this help message.
#>
[CmdletBinding()]
param(
    [string[]]$Target,
    [switch]$DryRun,
    [switch]$Uninstall,
    [switch]$Help
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$Skills = @('ste', 'ste-help', 'ste-rewrite', 'ste-review')
$AllTargets = @('agents', 'claude', 'codex', 'opencode', 'cursor', 'windsurf', 'cline', 'gemini', 'antigravity')

function Show-Usage {
    @'
Usage: install.ps1 [options]

Install or uninstall the Simplified Technical English (STE) skills from this repository.

Options:
  -Target <name|all>  Target client name, comma-separated list, or "all".
  -DryRun             Show planned actions without changing files.
  -Uninstall          Remove only ste, ste-help, ste-rewrite, and ste-review.
  -Help               Show this help message.

Supported targets:
  agents       ~/.agents/skills
  claude       $env:CLAUDE_CONFIG_DIR/skills (default: ~/.claude/skills)
  codex        $env:CODEX_HOME/skills (default: ~/.codex/skills)
  opencode     ~/.config/opencode/skills
  cursor       ~/.cursor/skills
  windsurf     ~/.codeium/windsurf/skills
  cline        ~/.cline/skills
  gemini       ~/.gemini/skills
  antigravity  ~/.gemini/antigravity/skills

If you do not specify -Target, the script selects every target whose parent
directory exists. If none exist, it selects "agents" (~/.agents/skills).
'@ | Write-Host
}

if ($Help) {
    Show-Usage
    exit 0
}

$UserHome = $HOME
if ([string]::IsNullOrWhiteSpace($UserHome)) {
    $UserHome = [System.Environment]::GetFolderPath('UserProfile')
}
if ([string]::IsNullOrWhiteSpace($UserHome)) {
    throw 'Could not determine user home directory.'
}

function Get-TargetParentDir {
    param([Parameter(Mandatory = $true)][string]$Name)

    switch ($Name) {
        'agents' {
            return (Join-Path $UserHome '.agents')
        }
        'claude' {
            if (-not [string]::IsNullOrWhiteSpace($env:CLAUDE_CONFIG_DIR)) {
                return $env:CLAUDE_CONFIG_DIR
            }
            return (Join-Path $UserHome '.claude')
        }
        'codex' {
            if (-not [string]::IsNullOrWhiteSpace($env:CODEX_HOME)) {
                return $env:CODEX_HOME
            }
            return (Join-Path $UserHome '.codex')
        }
        'opencode' {
            $cfg = Join-Path $UserHome '.config'
            return (Join-Path $cfg 'opencode')
        }
        'cursor' {
            return (Join-Path $UserHome '.cursor')
        }
        'windsurf' {
            $codeium = Join-Path $UserHome '.codeium'
            return (Join-Path $codeium 'windsurf')
        }
        'cline' {
            return (Join-Path $UserHome '.cline')
        }
        'gemini' {
            return (Join-Path $UserHome '.gemini')
        }
        'antigravity' {
            $gem = Join-Path $UserHome '.gemini'
            return (Join-Path $gem 'antigravity')
        }
        default {
            throw "Unknown target '$Name'. Supported targets: $($AllTargets -join ', '), all"
        }
    }
}

$SelectedTargets = New-Object System.Collections.Generic.List[string]

function Add-SelectedTarget {
    param([Parameter(Mandatory = $true)][string]$Name)

    $normalized = $Name.Trim().ToLowerInvariant()
    if ([string]::IsNullOrEmpty($normalized)) {
        return
    }
    if ($normalized -eq 'all') {
        foreach ($item in $AllTargets) {
            if (-not $SelectedTargets.Contains($item)) {
                [void]$SelectedTargets.Add($item)
            }
        }
        return
    }
    if ($AllTargets -notcontains $normalized) {
        throw "Unknown target '$Name'. Supported targets: $($AllTargets -join ', '), all"
    }
    if (-not $SelectedTargets.Contains($normalized)) {
        [void]$SelectedTargets.Add($normalized)
    }
}

if ($null -ne $Target -and $Target.Count -gt 0) {
    foreach ($entry in $Target) {
        foreach ($part in ($entry -split ',')) {
            Add-SelectedTarget -Name $part
        }
    }
}

if ($SelectedTargets.Count -eq 0) {
    foreach ($name in $AllTargets) {
        $parent = Get-TargetParentDir -Name $name
        if (Test-Path -LiteralPath $parent -PathType Container) {
            Add-SelectedTarget -Name $name
        }
    }
    if ($SelectedTargets.Count -eq 0) {
        Add-SelectedTarget -Name 'agents'
    }
}

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SrcSkillsDir = Join-Path $ScriptDir 'skills'

if (-not $Uninstall) {
    if (-not (Test-Path -LiteralPath $SrcSkillsDir -PathType Container)) {
        throw "Source directory not found: $SrcSkillsDir"
    }
    foreach ($skill in $Skills) {
        $skillSrc = Join-Path $SrcSkillsDir $skill
        if (-not (Test-Path -LiteralPath $skillSrc -PathType Container)) {
            throw "Missing skill directory: $skillSrc"
        }
    }
}

foreach ($name in $SelectedTargets) {
    $parent = Get-TargetParentDir -Name $name
    $destRoot = Join-Path $parent 'skills'

    if ($Uninstall) {
        Write-Host "Target: $name ($destRoot) [uninstall]"
        foreach ($skill in $Skills) {
            $destDir = Join-Path $destRoot $skill
            if (Test-Path -LiteralPath $destDir) {
                if ($DryRun) {
                    Write-Host "  [dry-run] remove $destDir"
                } else {
                    Remove-Item -LiteralPath $destDir -Recurse -Force
                    Write-Host "  removed $destDir"
                }
            } else {
                Write-Host "  skip $destDir (not installed)"
            }
        }
    } else {
        Write-Host "Target: $name ($destRoot)"
        if (-not (Test-Path -LiteralPath $destRoot -PathType Container)) {
            if ($DryRun) {
                Write-Host "  [dry-run] mkdir $destRoot"
            } else {
                New-Item -ItemType Directory -Path $destRoot -Force | Out-Null
            }
        }
        foreach ($skill in $Skills) {
            $skillSrc = Join-Path $SrcSkillsDir $skill
            $destDir = Join-Path $destRoot $skill
            if ($DryRun) {
                if (Test-Path -LiteralPath $destDir) {
                    Write-Host "  [dry-run] replace $destDir"
                }
                Write-Host "  [dry-run] copy $skillSrc -> $destDir"
            } else {
                if (Test-Path -LiteralPath $destDir) {
                    Remove-Item -LiteralPath $destDir -Recurse -Force
                }
                Copy-Item -LiteralPath $skillSrc -Destination $destDir -Recurse -Force
                Write-Host "  installed $destDir"
            }
        }
    }
}
