$ProjectRoot = "C:\Users\waelg\Desktop\S-Quality"
$OutputFile = "$ProjectRoot\structure.txt"

# Nettoyer le fichier précédent
if (Test-Path $OutputFile) {
    Remove-Item $OutputFile
}

function Export-Structure {
    param(
        [string]$Title,
        [string]$Path,
        [bool]$ExcludeRaw = $false
    )

    Add-Content $OutputFile ""
    Add-Content $OutputFile "=================================================="
    Add-Content $OutputFile $Title
    Add-Content $OutputFile "=================================================="
    Add-Content $OutputFile ""

    if ($ExcludeRaw) {
        Get-ChildItem $Path -Recurse -Force |
        Where-Object { $_.FullName -notmatch '\\raw(\\|$)' } |
        Sort-Object FullName |
        ForEach-Object {
            $_.FullName.Replace("$ProjectRoot\", "")
        } | Add-Content $OutputFile
    }
    else {
        Get-ChildItem $Path -Recurse -Force |
        Sort-Object FullName |
        ForEach-Object {
            $_.FullName.Replace("$ProjectRoot\", "")
        } | Add-Content $OutputFile
    }
}

# DATA (sans raw)
Export-Structure `
    -Title "DATA (raw exclu)" `
    -Path "$ProjectRoot\data" `
    -ExcludeRaw $true

# MODELS
Export-Structure `
    -Title "MODELS" `
    -Path "$ProjectRoot\models"

# NOTEBOOKS
Export-Structure `
    -Title "NOTEBOOKS" `
    -Path "$ProjectRoot\notebooks"

# REPORTS
Export-Structure `
    -Title "REPORTS" `
    -Path "$ProjectRoot\reports"

Write-Host ""
Write-Host "Structure exportée avec succès :"
Write-Host $OutputFile