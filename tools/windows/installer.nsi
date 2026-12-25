; Installs for the current user only, so Windows doesn't ask for an administrator.
; The folder is fixed on purpose: uninstalling removes all of it. Saves are elsewhere (%APPDATA%\Simples) and are kept.
Unicode true
SetCompressor /SOLID lzma
!include MUI2.nsh
Name "Simples"
OutFile "${OUT}"
RequestExecutionLevel user
InstallDir "$LOCALAPPDATA\Programs\Simples"
VIProductVersion "${VERSION}.0"
VIAddVersionKey ProductName "Simples"
VIAddVersionKey FileDescription "Simples installer"
VIAddVersionKey FileVersion "${VERSION}"
VIAddVersionKey LegalCopyright ""
!define MUI_ICON "${ICON}"
!define MUI_UNICON "${ICON}"
!define MUI_FINISHPAGE_RUN "$INSTDIR\Simples.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Play Simples"
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"
!define KEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\Simples"

Section
  RMDir /r "$INSTDIR"
  IfFileExists "$INSTDIR\Simples.exe" 0 +3
    MessageBox MB_OK "Simples is still running. Close it, then run this again." /SD IDOK
    Abort
  SetOutPath "$INSTDIR"
  File /r "${SRC}/*"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  CreateShortcut "$SMPROGRAMS\Simples.lnk" "$INSTDIR\Simples.exe"
  CreateShortcut "$DESKTOP\Simples.lnk" "$INSTDIR\Simples.exe"
  WriteRegStr HKCU "${KEY}" DisplayName "Simples"
  WriteRegStr HKCU "${KEY}" DisplayVersion "${VERSION}"
  WriteRegStr HKCU "${KEY}" Publisher "Karoteno"
  WriteRegStr HKCU "${KEY}" DisplayIcon "$INSTDIR\Simples.exe"
  WriteRegStr HKCU "${KEY}" UninstallString '"$INSTDIR\Uninstall.exe"'
SectionEnd

Section Uninstall
  RMDir /r "$LOCALAPPDATA\Programs\Simples"
  Delete "$SMPROGRAMS\Simples.lnk"
  Delete "$DESKTOP\Simples.lnk"
  DeleteRegKey HKCU "${KEY}"
SectionEnd
