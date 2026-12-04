# ==============================================================================
# Habit-Lock Suite - Master Multi-App APK Compiler & Packager
# ==============================================================================
# Builds, packages, and signs all 10 Habit-Lock Android applications into release_apks/
#
# Usage:
#   .\build_all_apks.ps1                 # Builds all 10 apps in Debug mode
#   .\build_all_apks.ps1 -Mode release   # Builds all 10 apps in Release mode
#   .\build_all_apks.ps1 -Sign           # Signs APKs with release keystore
#   .\build_all_apks.ps1 -App 01_unlock  # Builds a specific single app
# ==============================================================================

param(
    [ValidateSet('debug', 'release')]
    [string]$Mode = 'debug',

    [string]$App = 'all',

    [switch]$Sign = $false
)

$ErrorActionPreference = "Stop"

$RootDir = $PSScriptRoot
$ToolsDir = Join-Path $RootDir ".tools"
$JdkDir = Join-Path $ToolsDir "jdk17\jdk-17.0.20.1+1"
$AndroidSdkDir = Join-Path $ToolsDir "android-sdk"
$GradleBat = Join-Path $ToolsDir "gradle\gradle-8.9\bin\gradle.bat"
$OutputDir = Join-Path $RootDir "release_apks"
$KeystorePath = Join-Path $ToolsDir "habitlock-release.jks"
$KeystorePass = "habitlock123"
$KeyAlias = "habitlock"

# Ensure environment variables
$env:JAVA_HOME = $JdkDir
$env:ANDROID_HOME = $AndroidSdkDir
$env:Path = "$($JdkDir)\bin;$($AndroidSdkDir)\cmdline-tools\latest\bin;$($AndroidSdkDir)\platform-tools;$($AndroidSdkDir)\build-tools\35.0.0;$($env:Path)"

if (-not (Test-Path $OutputDir)) {
    New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null
}

$AppDefinitions = @(
    @{ Folder = "01_unlock";           Name = "01_Unlock";          Display = "Unlock (Earn Your Screen Time)" },
    @{ Folder = "02_hydrolock";        Name = "02_HydroLock";       Display = "HydroLock (Hydration Proof Lock)" },
    @{ Folder = "03_verse_gate";       Name = "03_VerseGate";       Display = "Verse Gate (Morning Scripture Lock)" },
    @{ Folder = "04_sunlight";         Name = "04_Sunlight";        Display = "Sunlight (Circadian Sunlight Lock)" },
    @{ Folder = "05_studylock";        Name = "05_StudyLock";       Display = "StudyLock (Study & Quiz Unlock)" },
    @{ Folder = "06_bedtime_bouncer";  Name = "06_BedtimeBouncer";  Display = "Bedtime Bouncer (Strict Night Curfew)" },
    @{ Folder = "07_pay_to_quit";      Name = "07_PayToQuit";       Display = "Pay-to-Quit (Financial Stake Barrier)" },
    @{ Folder = "08_gratitude_lock";   Name = "08_GratitudeLock";   Display = "Gratitude Lock (Mindful Gratitude Lock)" },
    @{ Folder = "09_buddy_alarm";      Name = "09_BuddyAlarm";      Display = "Buddy Alarm (Social Accountability Alarm)" },
    @{ Folder = "10_spend_shield";     Name = "10_SpendShield";     Display = "Spend Shield (Impulse Shopping Interceptor)" }
)

Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "    HABIT-LOCK 10-APP NATIVE ANDROID BUILD & RELEASE PIPELINE" -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "Mode:        $Mode"
Write-Host "Target:      $App"
Write-Host "Sign:        $Sign"
Write-Host "Java Home:   $env:JAVA_HOME"
Write-Host "Android SDK: $env:ANDROID_HOME"
Write-Host "Output:      $OutputDir"
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host ""

$BuildTask = if ($Mode -eq "release") { "assembleRelease" } else { "assembleDebug" }
$ApkSubFolder = if ($Mode -eq "release") { "release" } else { "debug" }

$Results = @()

foreach ($item in $AppDefinitions) {
    if ($App -ne 'all' -and $item.Folder -ne $App) {
        continue
    }

    $appFolder = Join-Path $RootDir $item.Folder
    $androidFolder = Join-Path $appFolder "android"

    if (-not (Test-Path $androidFolder)) {
        Write-Host "[SKIP] $($item.Name): android directory not found at $androidFolder" -ForegroundColor Yellow
        continue
    }

    Write-Host "[BUILDING] $($item.Display)..." -ForegroundColor White

    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    $status = "FAILED"
    $outApkPath = ""
    $fileSizeMB = 0

    try {
        Push-Location $androidFolder

        # Ensure local.properties
        $localProp = Join-Path $androidFolder "local.properties"
        Set-Content -Path $localProp -Value "sdk.dir=D:/claude_project/habit apps/.tools/android-sdk" -Encoding UTF8

        # Run gradle assemble
        $gradleArgs = @($BuildTask)
        $process = Start-Process -FilePath $GradleBat -ArgumentList $gradleArgs -NoNewWindow -Wait -PassThru

        if ($process.ExitCode -eq 0) {
            $apkDir = Join-Path $androidFolder "app\build\outputs\apk\$ApkSubFolder"
            $foundApks = Get-ChildItem -Path $apkDir -Filter "*.apk" -ErrorAction SilentlyContinue

            if ($foundApks) {
                $sourceApk = $foundApks[0].FullName
                $targetName = "$($item.Name)_v1.0.0_$($Mode).apk"
                $destApk = Join-Path $OutputDir $targetName

                Copy-Item -Path $sourceApk -Destination $destApk -Force

                if ($Sign -and (Test-Path $KeystorePath)) {
                    $apksigner = Join-Path $AndroidSdkDir "build-tools\35.0.0\apksigner.bat"
                    if (Test-Path $apksigner) {
                        & $apksigner sign --ks $KeystorePath --ks-pass "pass:$KeystorePass" --ks-key-alias $KeyAlias --key-pass "pass:$KeystorePass" $destApk
                    }
                }

                $fileSizeMB = [math]::Round((Get-Item $destApk).Length / 1MB, 2)
                $outApkPath = $destApk
                $status = "SUCCESS"
                Write-Host "  -> SUCCESS: $targetName ($fileSizeMB MB)" -ForegroundColor Green
            } else {
                Write-Host "  -> FAILED: No APK found in $apkDir" -ForegroundColor Red
            }
        } else {
            Write-Host "  -> FAILED: Gradle exited with code $($process.ExitCode)" -ForegroundColor Red
        }
    }
    catch {
        Write-Host "  -> ERROR: $($_.Exception.Message)" -ForegroundColor Red
    }
    finally {
        Pop-Location
        $sw.Stop()
    }

    $Results += [PSCustomObject]@{
        App       = $item.Name
        Name      = $item.Display
        Status    = $status
        Duration  = "$([math]::Round($sw.Elapsed.TotalSeconds, 1))s"
        Size      = if ($fileSizeMB -gt 0) { "$fileSizeMB MB" } else { "N/A" }
        Output    = $outApkPath
    }
}

Write-Host ""
Write-Host "==================================================================" -ForegroundColor Cyan
Write-Host "                       BUILD SUMMARY" -ForegroundColor Cyan
Write-Host "==================================================================" -ForegroundColor Cyan
$Results | Format-Table -Property App, Status, Duration, Size -AutoSize

$SuccessCount = ($Results | Where-Object { $_.Status -eq "SUCCESS" }).Count
$TotalCount = $Results.Count
Write-Host "Completed: $SuccessCount / $TotalCount apps successfully compiled." -ForegroundColor $(if ($SuccessCount -eq $TotalCount) { "Green" } else { "Yellow" })
Write-Host "Artifacts location: $OutputDir" -ForegroundColor Cyan
