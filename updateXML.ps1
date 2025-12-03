param(
    [string]$BaseDir = "C:\OpCon\Config",
    [string]$NewLevel = "4"
)

if (Test-Path $BaseDir) {
    Get-ChildItem -Path $BaseDir -Recurse -Filter 'OpCon.Diagnostics.Config.xml' | ForEach-Object {
        try {
            [xml]$xmlDoc = Get-Content $_.FullName
            $nodes = $xmlDoc.configuration.'opcon.diagnostics'.eventTracing.add
            if ($nodes) {
                foreach ($n in $nodes) {
                    $old = $n.level
                    $n.level = $NewLevel
                    Write-Host "Updated $($_.FullName) level $old -> $($n.level)"
                }
                $xmlDoc.Save($_.FullName)
                Write-Host "✅ Saved: $($_.FullName)"
            } else {
                Write-Host "⚠️ No <add> nodes found in $($_.FullName)"
            }
        } catch {
            Write-Host "❌ Error parsing $($_.FullName)"
        }
    }
} else {
    Write-Host "❌ Base directory not found: $BaseDir"
}
