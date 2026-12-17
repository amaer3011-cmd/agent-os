# AgentOS installer wrapper (Windows PowerShell).
# Usage: .\install.ps1 <target-dir> [-Force]
param(
    [Parameter(Mandatory = $true)][string]$Target,
    [switch]$Force
)
Set-Location $PSScriptRoot
$argsList = @("tools/install.py", "--target", $Target)
if ($Force) { $argsList += "--force" }
python @argsList
