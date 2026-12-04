param(
    [string]$App = 'all'
)

$ErrorActionPreference = "Stop"

$RootDir = $PSScriptRoot
$JdkDir = "C:\Program Files\Microsoft\jdk-17.0.20.101-hotspot"
$AndroidSdkDir = "C:\Users\Admin\AppData\Local\Android\Sdk"
$BundleOutDir = Join-Path $RootDir "release_bundles"
$ApkOutDir = Join-Path $RootDir "release_apks"
$JavaBin = Join-Path $JdkDir "bin"
$Jarsigner = Join-Path $JavaBin "jarsigner.exe"

$env:JAVA_HOME = $JdkDir
$env:ANDROID_HOME = $AndroidSdkDir
$env:Path = "$JavaBin;$AndroidSdkDir\platform-tools;$env:Path"

New-Item -ItemType Directory -Force -Path $BundleOutDir | Out-Null
New-Item -ItemType Directory -Force -Path $ApkOutDir | Out-Null

$Apps = @(
    "01_unlock",
    "02_hydrolock",
    "03_verse_gate",
    "04_sunlight",
    "05_studylock",
    "06_bedtime_bouncer",
    "07_pay_to_quit",
    "08_gratitude_lock",
    "09_buddy_alarm",
    "10_spend_shield"
)

$Summary = @()

foreach ($Folder in $Apps) {
    if ($App -ne 'all' -and $Folder -ne $App) { continue }
    $androidDir = Join-Path (Join-Path $RootDir $Folder) "android"
    Write-Host "================ $Folder ================" -ForegroundColor Cyan
    Push-Location $androidDir
    try {
        & ".\gradlew.bat" testReleaseUnitTest bundleRelease assembleRelease --no-daemon
        if ($LASTEXITCODE -ne 0) {
            throw "Gradle build failed for $Folder with exit code $LASTEXITCODE"
        }

        $aabSrc = Get-ChildItem (Join-Path $androidDir "app\build\outputs\bundle\release") -Filter "*.aab" | Select-Object -First 1
        $apkSrc = Get-ChildItem (Join-Path $androidDir "app\build\outputs\apk\release") -Filter "*.apk" | Select-Object -First 1
        if (-not $aabSrc -or -not $apkSrc) {
            throw "Missing release output for $Folder"
        }

        $aabDst = Join-Path $BundleOutDir "$Folder-release.aab"
        $apkDst = Join-Path $ApkOutDir "$Folder-release.apk"
        Copy-Item $aabSrc.FullName $aabDst -Force
        Copy-Item $apkSrc.FullName $apkDst -Force

        & $Jarsigner -verify $aabDst | Out-Null
        if ($LASTEXITCODE -ne 0) { throw "jarsigner verification failed for $aabDst" }
        & $Jarsigner -verify $apkDst | Out-Null
        if ($LASTEXITCODE -ne 0) { throw "jarsigner verification failed for $apkDst" }

        $Summary += [PSCustomObject]@{
            app = $Folder
            status = "PASS"
            aab = $aabDst
            aabBytes = (Get-Item $aabDst).Length
            apk = $apkDst
            apkBytes = (Get-Item $apkDst).Length
        }
        Write-Host "[PASS] $Folder | AAB: $($aabSrc.Length) B | APK: $($apkSrc.Length) B" -ForegroundColor Green
    } finally {
        Pop-Location
    }
}

$Summary | ConvertTo-Json -Depth 3 | Set-Content (Join-Path $RootDir "release_manifest.json") -Encoding UTF8
$Summary | Format-Table app, status, aabBytes, apkBytes -AutoSize
