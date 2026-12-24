param([string]$UnityRoot = (Read-Host 'Unity root'))
& {
    $ErrorActionPreference = 'Stop'
    $base = $PSScriptRoot
    $source = Join-Path $base '.agents\skills'
    $templates = Join-Path $base 'Docs\SGL\Templates'
    $skills = @(Get-ChildItem -LiteralPath $source -Directory -Force -Filter 'sgl-game-*')
    if ($skills.Count -ne 13 -or !(Test-Path -LiteralPath $templates -PathType Container)) {
        throw 'Open the extracted SGL-Game-Studio-Base folder first.'
    }
    $target = (Resolve-Path -LiteralPath $UnityRoot -ErrorAction Stop).ProviderPath
    foreach ($name in 'Assets','Packages','ProjectSettings') {
        if (!(Test-Path -LiteralPath (Join-Path $target $name) -PathType Container)) {
            throw "Missing Unity directory: $name"
        }
    }
    foreach ($part in '.agents','.agents\skills','Docs','Docs\SGL','Docs\SGL\Templates') {
        $dir = Join-Path $target $part
        if (Test-Path -LiteralPath $dir) {
            $item = Get-Item -LiteralPath $dir -Force
            if (!$item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
                throw "Check target directory: $part"
            }
        }
    }
    function Add-SglBaseDocument($from,$to) {
        if (Test-Path -LiteralPath $to) { Write-Output "Kept: $to"; return }
        [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($to))
        [IO.File]::Copy($from,$to,$false)
        Write-Output "Added: $to"
    }
    foreach ($item in 'AGENTS.md','AGENTS.override.md') {
        if (Test-Path -LiteralPath (Join-Path $target $item)) {
            Write-Output "Existing instructions preserved. Start explicitly with `$sgl-game-manager."
        }
    }
    foreach ($s in $skills) {
        $dest = Join-Path $target ('.agents\skills\' + $s.Name)
        if (Test-Path -LiteralPath $dest) { Write-Output "Kept: $dest"; continue }
        $documents = @('SKILL.md','agents\openai.yaml')
        if ($s.Name -eq 'sgl-game-ui') { $documents += 'references\ui.md' }
        foreach ($file in $documents) {
            Add-SglBaseDocument (Join-Path $s.FullName $file) (Join-Path $dest $file)
        }
    }
    foreach ($name in 'AGENTS','PROJECT','DECISIONS','NEXT','LEARNING','PLAN','WORK','LEO','GAME-DESIGN') {
        $file = "$name.template.md"
        $from = Join-Path $templates $file
        Add-SglBaseDocument $from (Join-Path $target ('Docs\SGL\Templates\' + $file))
        if ($name -eq 'AGENTS') {
            Add-SglBaseDocument $from (Join-Path $target 'AGENTS.md')
        } elseif ($name -notin 'WORK','LEO') {
            Add-SglBaseDocument $from (Join-Path $target ('Docs\SGL\' + $name + '.md'))
        }
    }
}
